"""Takes the pictures of the guide from a running DrawCAD, in English and Romanian.

    python site/pictures/take.py http://127.0.0.1:8765 [en] [ro] [demo] [editor] [compare] [scan]

Needs the server's packages, Playwright and Pillow; the server in `personal` mode with an empty data folder.
"""
import io
import sys
import tempfile
from pathlib import Path

import pypdfium2 as pdfium
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright

import sample
from sample import CX, CY, SX

HERE = Path(__file__).parent
SITE = HERE.parent
FONT = HERE.parents[1] / "frontend" / "fonts" / "osifont.ttf"
ASSETS = SITE / "src" / "assets"
DEMO = SITE / "public" / "demo"
SAMPLES = SITE / "public" / "samples"
MM = sample.MM


class Editor:
    def __init__(self, browser, url, lang, size=(1440, 900), scale=2, theme="dark"):
        self.lang = lang
        self.page = browser.new_page(viewport={"width": size[0], "height": size[1]}, device_scale_factor=scale, bypass_csp=True)
        self.page.set_default_timeout(30000)
        self.page.goto(url)
        self.page.evaluate(
            "([lang, theme]) => { localStorage.clear(); localStorage.setItem('drawcad.lang', lang);"
            " localStorage.setItem('drawcad.theme', theme); localStorage.setItem('drawcad.tips', '1'); }",
            [lang, theme],
        )
        self.page.goto(url)

    def js(self, code, arg=None):
        return self.page.evaluate(code, arg)

    def open(self, path, wait=900):
        before = self.js("window.cotare.doc && window.cotare.doc.id")
        self.page.set_input_files("#fileInput", str(path))
        self.page.wait_for_function("id => window.cotare.doc && window.cotare.doc.id !== id", arg=before)
        self.page.wait_for_timeout(wait)
        self.js("() => { document.getElementById('toast').hidden = true; }")

    def snap(self, on):
        if self.page.is_checked("#stSnap") != on:
            self.page.keyboard.press("F3")

    def at(self, x, y):
        return self.js(
            "p => { const s = window.cotare.view.toScreen(p), r = document.getElementById('canvas').getBoundingClientRect();"
            " return [s[0] + r.left, s[1] + r.top]; }",
            [x * MM, y * MM],
        )

    def move(self, x, y):
        self.page.mouse.move(*self.at(x, y))
        self.page.wait_for_timeout(80)

    def tool(self, name, *points):
        self.js("t => window.cotare.setTool(t)", name)
        for p in points:
            self.move(*p)
            self.page.mouse.click(*self.at(*p))
            self.page.wait_for_timeout(60)

    def drag(self, name, x1, y1, x2, y2):
        self.js("t => window.cotare.setTool(t)", name)
        self.page.mouse.move(*self.at(x1, y1))
        self.page.mouse.down()
        self.page.mouse.move(*self.at(x2, y2), steps=5)
        self.page.mouse.up()
        self.page.wait_for_timeout(80)

    def set(self, **values):
        """Changes the annotation just made, as its panel would."""
        self.js("v => window.cotare.updateSel(a => Object.assign(a, v))", values)

    def rest(self):
        """Nothing selected, no tool, the pointer away from the drawing."""
        self.js("() => { const a = window.cotare; a.setTool('select'); a.select(null); }")
        self.page.mouse.move(5, 5)
        self.page.wait_for_timeout(150)

    def focus(self, x, y, width):
        """Shows `width` mm of the sheet around x, y."""
        self.js(
            "([x, y, w]) => { const v = window.cotare.view, r = document.getElementById('canvas').getBoundingClientRect();"
            " v.zoom = r.width / w; v.panX = r.width / 2 - x * v.zoom; v.panY = r.height / 2 - y * v.zoom; v.afterZoom(); }",
            [x * MM, y * MM, width * MM],
        )
        self.page.wait_for_timeout(900)

    def select(self, kind, n=0):
        self.js("([t, n]) => { const a = window.cotare; a.setTool('select'); a.select(a.annots.filter(x => x.type === t)[n].id); }", [kind, n])
        self.page.wait_for_timeout(200)

    def shot(self, selector=None, clip=None):
        if selector:
            return Image.open(io.BytesIO(self.page.locator(selector).screenshot())).convert("RGB")
        return Image.open(io.BytesIO(self.page.screenshot(clip=clip))).convert("RGB")


def texts(lang):
    en = lang == "en"
    return {
        "sep": "." if en else ",",
        "holes": "6× Ø9",
        "ra": "Ra 1.6" if en else "Ra 1,6",
        "tol": "0.05" if en else "0,05",
        "date": "14.12.2026",
        "desc": "Length 40 → 42" if en else "Lungimea 40 → 42",
        "file": "flange.pdf" if en else "flansa.pdf",
    }


def dimension(e, t, after=lambda name: None):
    """Adds to the sample what the guide describes, one command after the other."""
    end = SX + 40
    after("open")
    e.tool("dimDia", (SX + 38, CY - 30), (SX + 38, CY + 30), (SX + 72, CY))
    e.set(tol={"mode": "iso", "fit": "h7"})
    after("hub")
    e.tool("dimDia", (end, CY - 15), (end, CY + 15), (SX + 57, CY))
    e.set(tol={"mode": "iso", "fit": "H7"})
    after("bore")
    e.tool("dimDia", (SX, CY - 22.5), (SX, CY + 22.5), (SX - 13, CY))
    after("recess")
    a = 0.8660254
    e.tool("dimDiaC", (CX + 40 * a, CY - 20), (CX + 40 * a + 4.5 * 0.7071, CY - 20 - 4.5 * 0.7071), (CX + 52, CY - 42))
    e.set(prefix="6× Ø")
    after("holes")
    e.tool("dimDiaC", (CX, CY), (CX + 40 * 0.93969, CY + 40 * 0.34202), (CX + 60, CY + 21))
    after("circle")
    e.tool("dimLin", (SX, CY + 50), (SX + 12, CY + 50), (SX + 6, CY + 60))
    after("flange")
    e.tool("datum", (SX, CY - 33), (SX - 12, CY - 33))
    after("datum")
    e.tool("gdt", (SX + 57, CY + 15), (SX + 63, CY + 42))
    e.set(sym="perp", dia=True, val=t["tol"], datums=["A", "", ""], mods=[])
    after("gdt")
    e.tool("rough", (SX + 18, CY - 30), (SX + 18, CY - 30))
    e.set(val=t["ra"])
    after("rough")
    e.drag("strike", SX + 16.5, CY - 63.5, SX + 23.5, CY - 58.6)
    e.set(newText="42")
    after("strike")
    e.tool("revtab", (287, 172))
    e.js("([d, s]) => window.cotare.updateSel(a => { a.rows = [{ rev: '1', desc: s, date: d, name: 'OV' }]; })", [t["date"], t["desc"]])
    after("table")


def save(img, name, width=None):
    if width and img.width > width:
        img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    ASSETS.mkdir(parents=True, exist_ok=True)
    img.save(ASSETS / f"{name}.webp", quality=88, method=6)
    print(name, img.size)


def settings(e, lang):
    e.js("l => { const a = window.cotare; Object.assign(a.settings, { sep: l === 'en' ? '.' : ',', dlang: l }); a.changed(); a.view.redraw(); }", lang)
    e.page.wait_for_timeout(200)


def demo(browser, url, lang, pdf, t):
    """The first page: the drawing after every command."""
    e = Editor(browser, url, lang, size=(1000, 800), scale=1.5)
    e.open(pdf)
    settings(e, lang)
    e.page.keyboard.press("Control+0")
    e.js("() => { document.getElementById('legend').style.display = 'none'; document.getElementById('vpHint').style.display = 'none'; }")
    e.snap(False)
    e.focus(148.5, 105, 318)
    DEMO.mkdir(parents=True, exist_ok=True)
    box = e.page.locator("#canvas").bounding_box()
    h = box["width"] * 2 / 3
    clip = {"x": box["x"], "y": box["y"] + (box["height"] - h) / 2, "width": box["width"], "height": h}

    def after(name):
        e.rest()
        e.shot(clip=clip).resize((1200, 800), Image.LANCZOS).save(DEMO / f"{name}-{lang}.webp", quality=82, method=6)

    dimension(e, t, after)
    # the exported PDF, on the same place
    e.page.click("#btnExport")
    e.page.wait_for_selector("#eGo")
    with e.page.expect_download() as d:
        e.page.click("#eGo")
    page = pdfium.PdfDocument(d.value.path())[0]
    k = 1200 / 318
    sheet = page.render(scale=4 * k / MM).to_pil().convert("RGB").resize((round(297 * k), round(210 * k)), Image.LANCZOS)
    img = Image.new("RGB", (1200, 800), (0x2B, 0x30, 0x38))
    img.paste(sheet, ((1200 - sheet.width) // 2, (800 - sheet.height) // 2))
    img.save(DEMO / f"export-{lang}.webp", quality=82, method=6)
    print("demo", lang)
    e.page.close()


def around(e, x, y, w, h, dx=0, dy=0):
    """A clip of w × h pixels with the drawing point x, y at dx, dy from its middle."""
    px, py = e.at(x, y)
    return {"x": px - w / 2 - dx, "y": py - h / 2 - dy, "width": w, "height": h}


def editor(browser, url, lang, pdf, t):
    """The window, its panels and dialogs."""
    e = Editor(browser, url, lang)
    page = e.page
    e.open(pdf)
    settings(e, lang)
    e.snap(False)
    e.focus(148.5, 105, 305)
    dimension(e, t)
    e.rest()
    e.select("dim", 1)
    e.snap(True)
    page.wait_for_function("document.getElementById('saveState').textContent.trim().startsWith('✓') || !window.cotare.saving", timeout=8000)
    page.wait_for_timeout(1500)
    save(e.shot(), f"window-{lang}", 1880)
    save(e.shot("#panel"), f"panel-fit-{lang}")
    e.select("gdt")
    save(e.shot("#panel"), f"panel-gdt-{lang}")
    e.rest()

    # the list of a family of tools
    page.click('#tools [data-fam="' + e.js("window.cotare.familyOf('dimLin')") + '"]', button="right")
    page.wait_for_selector("#railFly")
    page.wait_for_timeout(200)
    fly = page.locator("#railFly").bounding_box()
    save(e.shot(clip={"x": 0, "y": 48, "width": fly["x"] + fly["width"] + 14, "height": max(560, fly["y"] + fly["height"] - 34)}), f"rail-{lang}")
    page.keyboard.press("Escape")
    e.rest()

    page.click("#btnExport")
    page.wait_for_selector("#eGo")
    page.wait_for_timeout(200)
    save(e.shot("#dialog"), f"export-{lang}", 1500)
    page.keyboard.press("Escape")

    # snapping and the prompt at the cursor
    e.focus(SX + 25, CY - 10, 110)
    e.js("() => window.cotare.setTool('dimLin')")
    e.move(SX + 12.4, CY - 30.4)
    page.wait_for_timeout(300)
    save(e.shot(clip=around(e, SX + 12, CY - 30, 640, 320, dx=-60)), f"snap-{lang}")
    page.keyboard.press("Escape")
    e.rest()

    page.click("#cmdIn")
    page.keyboard.type("DIM")
    page.wait_for_timeout(300)
    save(e.shot(clip={"x": 0, "y": 560, "width": 760, "height": 340}), f"command-{lang}")
    page.keyboard.press("Escape")
    page.keyboard.press("Escape")

    # the revised length
    e.rest()
    e.focus(SX + 20, CY - 48, 100)
    save(e.shot(clip=around(e, SX + 20, CY - 53.5, 760, 270)), f"revision-{lang}")

    # deleting from the original: on the drawing as it came
    e.open(pdf)
    e.focus(SX + 20, CY - 45, 110)
    e.drag("redact", SX - 2, CY - 65, SX + 42, CY - 55.5)
    page.wait_for_selector("#rOk")
    page.wait_for_timeout(700)
    page.click("[data-mode=objects]")
    page.wait_for_timeout(1000)
    e.js("() => { const on = [...document.querySelectorAll('#dialog input[type=checkbox]:checked')].pop(); if (on) on.scrollIntoView({ block: 'center' }); }")
    save(e.shot("#dialog"), f"delete-{lang}", 1500)
    page.keyboard.press("Escape")
    page.close()


def compare(browser, url, lang, pdf, tmp):
    """Two revisions over each other: the flange is 2 mm longer in the new one."""
    e = Editor(browser, url, lang, size=(1720, 900))
    page = e.page
    newer = tmp / pdf.name.replace(".pdf", "_rev2.pdf")
    sample.build(newer, FONT, lang, length=42)
    e.open(pdf)
    older = e.js("window.cotare.doc.id")
    e.open(newer)
    settings(e, lang)
    e.js("() => window.cotare.runCommand('compare')")
    page.check(f"[name=cmpDoc][value='{older}']")
    page.click("#cmpGo")
    page.wait_for_function("!!window.cotare.compare")
    e.focus(SX + 6, CY - 10, 190)
    page.wait_for_timeout(500)
    e.js("() => { document.getElementById('toast').hidden = true; document.getElementById('legend').style.display = 'none'; }")
    main_box = page.locator("#ctxBar").bounding_box()
    canvas = page.locator("#canvas").bounding_box()
    save(e.shot(clip={"x": canvas["x"], "y": main_box["y"], "width": canvas["width"], "height": 800}), f"compare-{lang}", 1800)
    page.close()


def scan(browser, url, lang, pdf, tmp, t):
    """The same sheet as a scan: grey, noisy, a little turned."""
    img = pdfium.PdfDocument(str(pdf))[0].render(scale=300 / 72).to_pil().convert("L")
    img = img.rotate(0.35, resample=Image.BICUBIC, fillcolor=255).filter(ImageFilter.GaussianBlur(0.9))
    noise = Image.effect_noise(img.size, 26)
    paper = Image.blend(img.point(lambda v: 58 + v * 0.72), noise, 0.1)
    path = tmp / ("scan.png" if lang == "en" else "scanare.png")
    paper.save(path, dpi=(300, 300))
    e = Editor(browser, url, lang)
    page = e.page
    e.page.set_input_files("#fileInput", str(path))
    page.wait_for_timeout(1500)
    page.wait_for_function("!!window.cotare.doc")
    settings(e, lang)
    e.focus(SX + 18, CY - 20, 170)
    e.snap(False)
    e.tool("calib", (SX - 0.6, CY - 58.7), (SX + 39.4, CY - 58.5))
    page.wait_for_timeout(400)
    save(e.shot("#dialog"), f"calibrate-{lang}", 1200)
    page.keyboard.press("Escape")
    e.rest()
    e.tool("dimDia", (SX + 38, CY - 30.4), (SX + 38, CY + 29.6), (SX + 62, CY))
    e.set(nominal=60, tol={"mode": "iso", "fit": "h7"})
    e.tool("dimDia", (SX + 39.5, CY - 15.4), (SX + 39.5, CY + 14.6), (SX + 50, CY))
    e.set(nominal=30, tol={"mode": "iso", "fit": "H7"})
    e.rest()
    canvas = page.locator("#canvas").bounding_box()
    save(e.shot(clip={"x": canvas["x"], "y": canvas["y"] + 10, "width": canvas["width"], "height": 700}), f"scan-{lang}", 1600)
    page.close()


def main(url, only):
    tmp = Path(tempfile.mkdtemp())
    parts = {"demo", "editor", "compare", "scan"} & set(only) or {"demo", "editor", "compare", "scan"}
    SAMPLES.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for lang in [x for x in ("en", "ro") if x in only] or ["en", "ro"]:
            t = texts(lang)
            pdf = SAMPLES / t["file"]
            sample.build(pdf, FONT, lang)
            if "demo" in parts:
                demo(browser, url, lang, pdf, t)
            if "editor" in parts:
                editor(browser, url, lang, pdf, t)
            if "compare" in parts:
                compare(browser, url, lang, pdf, tmp)
            if "scan" in parts:
                scan(browser, url, lang, pdf, tmp, t)
        browser.close()


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
