"""The drawing that the guide works with: an invented flange, front view and section, as a CAD program would export it.

A few dimensions are missing on purpose (the guide adds them) and one is there to be revised.
"""
import math

from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

MM = 72 / 25.4
CX, CY = 80, 92  # center of the front view, mm from the top left corner
SX = 178  # left face of the section
TEXTS = {
    "en": ["FLANGE", "Material: C45", "Scale 1:1", "General tolerances ISO 2768-mK", "Drawing DC-0142", "A4"],
    "ro": ["FLANȘĂ", "Material: C45", "Scara 1:1", "Toleranțe generale ISO 2768-mK", "Desen DC-0142", "A4"],
}


def build(path, font, lang="en", length=40):
    """`length`: the total length of the part (another value makes the older revision for the comparison)."""
    pdfmetrics.registerFont(TTFont("osifont", str(font)))
    w, h = landscape(A4)
    c = canvas.Canvas(str(path), pagesize=(w, h), invariant=1)
    c.setTitle(TEXTS[lang][0])

    def pt(x, y):
        return x * MM, h - y * MM

    def line(x1, y1, x2, y2, width=0.25):
        c.setLineWidth(width * MM)
        c.line(*pt(x1, y1), *pt(x2, y2))

    def rect(x1, y1, x2, y2, width):
        c.setLineWidth(width * MM)
        c.rect(x1 * MM, h - y2 * MM, (x2 - x1) * MM, (y2 - y1) * MM)

    def circle(x, y, r, width=0.5):
        c.setLineWidth(width * MM)
        c.circle(*pt(x, y), r * MM)

    def text(x, y, s, size=3.5, center=False):
        c.setFont("osifont", size * MM / 0.74)
        (c.drawCentredString if center else c.drawString)(*pt(x, y), s)

    def arrow(x, y, angle):
        a = math.radians(angle)
        p = c.beginPath()
        p.moveTo(*pt(x, y))
        for side in (0.5, -0.5):
            p.lineTo(*pt(x - 3 * math.cos(a) + side * math.sin(a), y - 3 * math.sin(a) - side * math.cos(a)))
        p.close()
        c.drawPath(p, stroke=0, fill=1)

    def chain(on=True):
        c.setDash([8 * MM, 1.5 * MM, 1 * MM, 1.5 * MM] if on else [])

    rect(20, 10, 287, 200, 0.5)

    # front view
    for r in (50, 30, 22.5, 15):
        circle(CX, CY, r)
    for i in range(6):
        a = math.radians(60 * i + 30)
        circle(CX + 40 * math.cos(a), CY + 40 * math.sin(a), 4.5)
    chain()
    circle(CX, CY, 40, 0.18)
    line(CX - 54, CY, CX + 54, CY, 0.18)
    line(CX, CY - 54, CX, CY + 54, 0.18)
    chain(False)
    for y, d in ((CY - 61, -1), (CY + 61, 1)):
        line(CX, y, CX, y - d * 6, 0.7)
        line(CX, y - d * 1, CX + 8, y - d * 1, 0.25)
        arrow(CX + 8, y - d * 1, 0)
        text(CX + 3, y - d * 1 - 1.5 if d < 0 else y + 4.5, "A", 5)

    # section: upper and lower half
    end = SX + length
    text(SX + 20, CY - 70, "A–A", 5, center=True)
    for s in (-1, 1):
        half = [(SX, 22.5), (SX, 50), (SX + 12, 50), (SX + 12, 30), (end - 1, 30), (end, 29), (end, 15), (SX + 10, 15), (SX + 10, 22.5)]
        p = c.beginPath()
        for i, (x, r) in enumerate(half):
            (p.lineTo if i else p.moveTo)(*pt(x, CY + s * r))
        p.close()
        c.saveState()
        clip = c.beginPath()
        for i, (x, r) in enumerate(half):
            (clip.lineTo if i else clip.moveTo)(*pt(x, CY + s * r))
        clip.close()
        hole = [(SX, 35.5), (SX + 12, 35.5), (SX + 12, 44.5), (SX, 44.5)]
        for i, (x, r) in enumerate(hole):
            (clip.lineTo if i else clip.moveTo)(*pt(x, CY + s * r))
        clip.close()
        c.clipPath(clip, stroke=0, fill=0, fillMode=0)
        for i in range(-60, 60):
            line(SX + i * 3, CY + s * 32.5 + 40, SX + i * 3 + 80, CY + s * 32.5 - 40, 0.18)
        c.restoreState()
        c.setLineWidth(0.5 * MM)
        c.drawPath(p)
        line(SX, CY + s * 35.5, SX + 12, CY + s * 35.5, 0.5)
        line(SX, CY + s * 44.5, SX + 12, CY + s * 44.5, 0.5)
        chain()
        line(SX - 3, CY + s * 40, SX + 15, CY + s * 40, 0.18)
        chain(False)
    line(SX, CY - 22.5, SX, CY + 22.5, 0.5)
    line(SX + 10, CY - 15, SX + 10, CY + 15, 0.5)
    line(end, CY - 15, end, CY + 15, 0.5)
    chain()
    line(SX - 5, CY, end + 5, CY, 0.18)
    chain(False)

    # the dimensions that came with the drawing
    y = CY - 58
    line(SX, CY - 51, SX, y - 2, 0.18)
    line(end, CY - 30, end, y - 2, 0.18)
    line(SX, y, end, y, 0.18)
    arrow(SX, y, 180)
    arrow(end, y, 0)
    text((SX + end) / 2, y - 1, f"{length}", center=True)

    # title block
    name, material, scale, tolerances, number, sheet = TEXTS[lang]
    rect(187, 172, 287, 200, 0.5)
    for ty in (182, 191):
        line(187, ty, 287, ty, 0.25)
    line(247, 182, 247, 200, 0.25)
    text(190, 179.5, name, 5)
    text(190, 188.2, material, 2.5)
    text(250, 188.2, scale, 2.5)
    text(190, 197.2, tolerances, 2.5)
    text(250, 197.2, f"{number}   {sheet}", 2.5)
    c.showPage()
    c.save()
