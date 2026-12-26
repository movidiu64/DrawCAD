"""Project rules checked in CI (the `test` job). Fails with a list of violations.

1. Colors: a hex color in app.css only inside `:root` and `:root[data-theme="light"]` (the tokens of
   the two themes); in the JS only inside the `COLORS` and `COLORS_LIGHT` objects of view.js.
2. i18n: every interface text that tools/i18n_extract.py finds has a key in i18n_en.js
   (exact, or a `{}` pattern, or composed of translated pieces, as i18n.js looks it up).
   Messages of the server shown in the interface (_err / Rejected / Response / {"error": …} in
   backend/app) need a key as well. Duplicate keys in i18n_en.js are errors too.
3. Overlays: modals, dialogs, toasts and other overlays are created only in dialogs.js
   (showModal / closeModal / toast). In app.css only `.modal` and `.toast` are position: fixed.
4. Agent skills: every .claude/skills/<name>/SKILL.md has front matter with `name: <name>` and a
   description that says "Use when…"; CLAUDE.md lists every skill.
5. Deploy: unraid/drawcad.xml and compose.yaml only set variables the backend reads; the Unraid
   template maps port 8080 and /data.
6. Release: a plain VERSION (without -dev) has a section in CHANGELOG.md, the text of its release.

Anything that must break a rule goes in EXCEPTIONS below, with the reason on the same line.

Run: python tools/check_rules.py   (from the repo root; exit code 1 on violations)
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FRONT = ROOT / "frontend"
sys.path.insert(0, str(ROOT / "tools"))
import i18n_extract  # noqa: E402
import release_notes  # noqa: E402

HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")

# (rule, file, text that the violation contains) → allowed, with the reason
EXCEPTIONS = [
    # colors
    ("color", "js/annots.js", '"#ffffff"', "default cover color stored in annotations; annots.js stays free of view.js (pure, tested in Node)"),
    # i18n: drawing content, not interface (follows the document's drawing language, Settings → dlang)
    ("i18n", "js/annots.js", "Date", "English table header for drawings in English (dlang = en)"),
    ("i18n", "js/annots.js", "Description", "English table header for drawings in English (dlang = en)"),
    ("i18n", "js/annots.js", "Item", "English table header for drawings in English (dlang = en)"),
    ("i18n", "js/annots.js", "Name", "English table header for drawings in English (dlang = en)"),
    ("i18n", "js/annots.js", "Qty", "English table header for drawings in English (dlang = en)"),
    ("i18n", "js/annots.js", "Remarks", "English table header for drawings in English (dlang = en)"),
    ("i18n", "js/annots.js", "Hole", "English table header for drawings in English (dlang = en)"),
    ("i18n", "js/app/edit.js", "Modified dimensions", "revision table text for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Approved", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Checked", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Date", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Drawing no.", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Drawn", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "General tolerances", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Mass", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Owner", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Scale", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Sheet", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Title", "title block label for drawings in English (dlang = en)"),
    ("i18n", "js/tblock.js", "Proprietar", "title block label on drawings in Romanian (dlang = ro): drawing text, not interface"),
    ("i18n", "*", "ISO 7200", "name of the standard, the same in every language"),
    # the note quick-add lines go onto the drawing, in its language (panel.js html_note, translate="no")
    *[("i18n", "js/panel.js", t, "note line on the drawing, in the drawing language (dlang)") for t in (
        "All dimensions in mm", "Break all sharp edges {}×45°", "Free of burrs and sharp edges", "General tolerances {}",
        "Hardened and tempered 48–52 HRC", "Unspecified radii R{}", "Muchiile nespecificate se teșesc {}×45°",
        "Razele nespecificate R{}")],
    ("i18n", "js/dialogs.js", "PENTRU EXECUȚIE", "stamp word on drawings in Romanian (dlang = ro): drawing text, not interface"),
    ("i18n", "js/dialogs.js", "COPIE NECONTROLATĂ", "stamp word on drawings in Romanian (dlang = ro): drawing text, not interface"),
    ("i18n", "js/dialogs.js", "FOR PRODUCTION", "stamp word on drawings in English (dlang = en)"),
    ("i18n", "js/dialogs.js", "UNCONTROLLED COPY", "stamp word on drawings in English (dlang = en)"),
    ("i18n", "js/annots.js", "Nr. desen: {nr_desen}", "QR code content on drawings in Romanian (dlang = ro): drawing text, not interface"),
    ("i18n", "js/tools.js", "Break all sharp edges", "default note for drawings in English (dlang = en)"),
    ("i18n", "js/tools.js", "Muchiile nespecificate se teșesc", "default note for drawings in Romanian (dlang = ro): drawing text, not interface"),
    # i18n: shown in both languages on purpose (translate="no")
    ("i18n", "index.html", "Limba / Language", "language switcher label, bilingual on purpose"),
    ("i18n", "*", "English", "language name, shown as itself (translate=\"no\")"),
    ("i18n", "*", "Română", "language name, shown as itself (translate=\"no\")"),
    ("i18n", "js/dialogs.js", "DrawCAD {}", "product name + version (translate=\"no\")"),
    # i18n: not interface text
    ("i18n", "*", "Escape", "KeyboardEvent.key value"),
    ("i18n", "js/app/ui.js", "prefers-color-scheme", "CSS media query, not text"),
    ("i18n", "js/iso2768.js", "ISO 2768-", "standard designation (ISO 2768-mK), the same in every language"),
    ("i18n", "js/panel.js", "ISO 2768-mK", "standard designation, the same in every language"),
    ("i18n", "js/tools.js", "ISO 2768-mK", "standard designation, the same in every language"),
    ("i18n", "js/app/keys.js", "Arrow", "KeyboardEvent.key prefix (ArrowUp…)"),
    ("i18n", "js/app/keys.js", "Backspace", "KeyboardEvent.key value"),
    ("i18n", "js/app/input.js", "Backspace", "KeyboardEvent.key value"),
    ("i18n", "js/app/keys.js", "Delete", "KeyboardEvent.key value"),
    ("i18n", "js/app/mouse.js", "Tab", "selection cycling label: name (i/n, Tab), the same in English"),
    ("i18n", "js/dialogs.js", "Home", "KeyboardEvent.key value (settings tab list)"),
    ("i18n", "js/dialogs.js", "End", "KeyboardEvent.key value (settings tab list)"),
    ("i18n", "js/view.js", "no ImageBitmap", "internal error message, caught right away, never shown"),
    # overlays
    ("overlay", "js/app/radial.js", 'createElement("div")', "radial marking menu: absolute inside the viewport, follows the cursor, closes on release; not a modal"),
    ("overlay", "js/app/grips.js", 'createElement("div")', "grip menu: absolute inside the viewport next to the grip, closes on the next click; not a modal"),
    ("overlay", "js/app/ui.js", 'createElement("div")', "tool rail flyout: absolute next to its rail slot, closes when the pointer leaves; not a modal"),
    ("overlay", "css/app.css", ".snapmenu", "snap-mode popover pinned above the status bar on phones; not a modal"),
]


USED = set()


def excepted(rule, file, text):
    for i, (r, f, needle, _why) in enumerate(EXCEPTIONS):
        if r == rule and (f == "*" or f == file) and needle in text:
            USED.add(i)
            return True
    return False


def line_of(src, pos):
    return src.count("\n", 0, pos) + 1


# ---------------------------------------------------------------- 1. colors
def check_colors():
    out = []
    css_path = "css/app.css"
    css = (FRONT / css_path).read_text("utf-8")
    roots = [(m.start(), m.end()) for m in re.finditer(r":root(?:\[data-theme=\"light\"\])?\s*\{[^}]*\}", css)]
    for h in HEX.finditer(css):
        if any(a <= h.start() < b for a, b in roots):
            continue
        ln = line_of(css, h.start())
        text = css.splitlines()[ln - 1].strip()
        if not excepted("color", css_path, text):
            out.append(f"{css_path}:{ln}: color {h.group(0)} outside the :root tokens — add a token in :root and use var(--…): {text[:100]}")
    for f in sorted((FRONT / "js").rglob("*.js")):
        rel = f.relative_to(FRONT).as_posix()
        if f.name in ("i18n_en.js", "iso286_data.js"):
            continue
        src = f.read_text("utf-8")
        allowed = []
        if f.name == "view.js":
            allowed = [(m.start(), m.end()) for m in re.finditer(r"export const COLORS(?:_LIGHT)? = \{[^}]*\};", src)]
        for h in HEX.finditer(src):
            if any(a <= h.start() < b for a, b in allowed):
                continue
            # inside a regex literal / character class: not a color ("/^#[0-9a-f]{6}$/")
            before = src[max(0, h.start() - 2):h.start()]
            if "^" in before or "[" in before:
                continue
            ln = line_of(src, h.start())
            text = src.splitlines()[ln - 1].strip()
            if not excepted("color", rel, text):
                out.append(f"{rel}:{ln}: color {h.group(0)} outside view.js COLORS — add it to COLORS (canvas) or use a CSS token: {text[:100]}")
    return out


# ---------------------------------------------------------------- 2. i18n
def en_keys():
    src = (FRONT / "js/i18n_en.js").read_text("utf-8")
    keys = [json.loads(f'"{k}"') for k in re.findall(r'^\s*"((?:[^"\\]|\\.)*)"\s*:\s*"', src, re.M)]
    return keys


def make_lookup(keys):
    norm = lambda s: re.sub(r"\s+", " ", s).strip()  # noqa: E731
    exact, pats = set(), []
    for k in keys:
        k = norm(k)
        if "{}" in k:
            pats.append(re.compile("^" + "(.*?)".join(map(re.escape, k.split("{}"))) + "$", re.S))
        else:
            exact.add(k)

    def look(t, depth=0):
        # the same order as lookup() in i18n.js
        t = norm(t)
        if not t or t in exact or not re.search(r"[A-Za-zĂÂÎȘȚăâîșț]", t):
            return True
        for p in pats:
            m = p.match(t)
            # a pattern counts when what fills its {} is a value or is translated itself: "Pagina {}"
            # does not translate "Pagina se reîncarcă" (the rest would stay Romanian)
            if m and all(not re.search(r"[a-zăâîșț]{3}", g, re.I) or "{}" in g or (depth < 3 and look(g, depth + 1)) for g in m.groups()):
                return True
        m = re.match(r"^([·•—–]\s+)(.+)$", t)
        if m and depth < 3 and look(m.group(2), depth + 1):
            return True
        if depth < 3 and " · " in t:
            parts = t.split(" · ")
            if all(not re.search(r"[A-Za-zăâîșț]{2}", p) or look(p, depth + 1) for p in parts):
                return True
        return False

    return look


def check_i18n():
    out = []
    keys = en_keys()
    for k, n in Counter(keys).items():
        if n > 1:
            out.append(f"js/i18n_en.js: duplicate key {k!r} ({n}×)")
    look = make_lookup(keys)
    found = {}
    for f in sorted((FRONT / "js").rglob("*.js")):
        if f.name in i18n_extract.SKIP_FILES:
            continue
        for _kind, lit in i18n_extract.literals(f.read_text("utf-8")):
            for seg in i18n_extract.segments(lit):
                if i18n_extract.is_ui(seg):
                    key = re.sub(r"\s+", " ", seg.replace("\x00", "{}")).strip()
                    found.setdefault(key, set()).add(f.relative_to(FRONT).as_posix())
    for seg in i18n_extract.segments((FRONT / "index.html").read_text("utf-8")):
        if i18n_extract.is_ui(seg):
            found.setdefault(re.sub(r"\s+", " ", seg).strip(), set()).add("index.html")
    # messages of the server that the interface shows (error toasts): they need their key too
    back = FRONT.parent / "backend" / "app"
    msg = re.compile(r'(?:_err|Rejected|Response)\(\s*f?"([^"]+)"|\{"error":\s*f?"([^"]+)"')
    for f in sorted(back.glob("*.py")):
        for m in msg.finditer(f.read_text("utf-8")):
            text = re.sub(r"\{[^{}]*\}", "{}", m.group(1) or m.group(2)).strip()
            if i18n_extract.is_ui(text.replace("{}", "\x00")):
                found.setdefault(re.sub(r"\s+", " ", text), set()).add(f"backend/app/{f.name}")
    for text, files in sorted(found.items()):
        if look(text):
            continue
        files = [f for f in sorted(files) if not excepted("i18n", f, text)]
        if files:
            out.append(f"{', '.join(files)}: no English key in i18n_en.js for {text[:120]!r}")
    return out


# ---------------------------------------------------------------- 3. overlays
OVERLAY_JS = re.compile(
    r'createElement\("(?:div|dialog|section|aside)"\)'
    r'|getElementById\("(?:modal|dialog|toast)"\)|\$\("(?:modal|dialog|toast)"\)'
    r'|class(?:Name)?\s*=\s*\\?"(?:modal|dialog|toast|overlay|backdrop)\b'
    r'|classList\.add\("(?:modal|overlay|backdrop)"'
    r'|\.showModal\(|<dialog\b|position:\s*fixed'
)


def check_overlays():
    out = []
    for f in sorted((FRONT / "js").rglob("*.js")):
        if f.name == "dialogs.js":
            continue
        rel = f.relative_to(FRONT).as_posix()
        src = f.read_text("utf-8")
        for m in OVERLAY_JS.finditer(src):
            ln = line_of(src, m.start())
            text = src.splitlines()[ln - 1].strip()
            if not excepted("overlay", rel, text):
                out.append(f"{rel}:{ln}: overlay/modal outside dialogs.js — use showModal / closeModal / toast: {text[:100]}")
    css = (FRONT / "css/app.css").read_text("utf-8")
    for m in re.finditer(r"([^{}]+)\{[^}]*position:\s*fixed", css):
        sel = m.group(1).strip().splitlines()[-1].strip()
        if re.fullmatch(r"\.(modal|toast)", sel) or excepted("overlay", "css/app.css", sel):
            continue
        out.append(f"css/app.css:{line_of(css, m.start(1))}: position: fixed on {sel!r} — only .modal and .toast are fixed overlays")
    return out


# ---------------------------------------------------------------- 4. agent skills
def check_skills():
    out = []
    skills = sorted((ROOT / ".claude" / "skills").glob("*/SKILL.md"))
    claude_md = (ROOT / "CLAUDE.md").read_text("utf-8") if (ROOT / "CLAUDE.md").exists() else ""
    if not claude_md:
        out.append("CLAUDE.md missing")
    for f in skills:
        name = f.parent.name
        rel = f.relative_to(ROOT).as_posix()
        text = f.read_text("utf-8")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            out.append(f"{rel}: no front matter (--- name / description ---)")
            continue
        meta = dict(re.findall(r"^(\w+):\s*(.+)$", m.group(1), re.M))
        if meta.get("name") != name:
            out.append(f"{rel}: name {meta.get('name')!r} differs from the folder {name!r}")
        if "Use when" not in meta.get("description", ""):
            out.append(f"{rel}: the description must say when to use the skill (\"Use when…\")")
        if f"`{name}`" not in claude_md:
            out.append(f"CLAUDE.md: skill {name!r} is not listed")
    return out


def check_deploy():
    """The Unraid template and compose.yaml must only use variables the backend reads."""
    import xml.etree.ElementTree as ET

    out = []
    read = set()
    for f in (ROOT / "backend" / "app").glob("*.py"):
        read |= {"DRAWCAD_" + m for m in re.findall(r'_env\("([A-Z_]+)"', f.read_text("utf-8"))}
    read |= {"PUID", "PGID"}  # used by docker/entrypoint.sh
    tpl = ROOT / "unraid" / "drawcad.xml"
    try:
        root = ET.parse(tpl).getroot()
    except (OSError, ET.ParseError) as e:
        return [f"unraid/drawcad.xml: {e}"]
    targets = {}
    for c in root.iter("Config"):
        targets.setdefault(c.get("Type"), []).append(c.get("Target"))
    for v in targets.get("Variable", []):
        if v not in read:
            out.append(f"unraid/drawcad.xml: variable {v} is not read by the backend")
    if targets.get("Port") != ["8080"]:
        out.append("unraid/drawcad.xml: the container port must be 8080")
    if "/data" not in targets.get("Path", []):
        out.append("unraid/drawcad.xml: /data must be mapped")
    compose = (ROOT / "compose.yaml").read_text("utf-8")
    env = re.search(r"\n    environment:\n((?:      .*\n)+)", compose)
    for v in re.findall(r"^      ([A-Z_]+):", env.group(1) if env else "", re.M):
        if v not in read:
            out.append(f"compose.yaml: variable {v} is not read by the backend")
    return out


def check_release():
    v = (ROOT / "VERSION").read_text("utf-8").strip()
    if not re.fullmatch(r"\d+\.\d+\.\d+(-dev\.\d+)?", v):
        return [f"VERSION: {v!r} is neither 1.2.3 nor 1.2.3-dev.4"]
    if "-" not in v and release_notes.notes((ROOT / "CHANGELOG.md").read_text("utf-8"), v) is None:
        return [f"CHANGELOG.md: no text for {v}, which is published from main once the tests pass"]
    return []


def main():
    checks = [
        ("colors", check_colors),
        ("i18n", check_i18n),
        ("overlays", check_overlays),
        ("skills", check_skills),
        ("deploy", check_deploy),
        ("release", check_release),
    ]
    bad = 0
    for name, fn in checks:
        errs = fn()
        bad += len(errs)
        print(f"{name}: {'OK' if not errs else f'{len(errs)} violation(s)'}")
        for e in errs:
            print(f"  {e}")
    stale = [e for i, e in enumerate(EXCEPTIONS) if i not in USED]
    if stale:
        bad += len(stale)
        print(f"exceptions: {len(stale)} no longer needed — remove them from EXCEPTIONS")
        for r, f, needle, _why in stale:
            print(f"  {r} · {f} · {needle!r}")
    if bad:
        print(f"\n{bad} violation(s). Fix them, or add an entry with its reason to EXCEPTIONS in tools/check_rules.py.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
