"""Cover + index pages drawn with the original booklet's measured metrics.

All coordinates below were measured from the original booklet (612 x 866.06 pt
pages, top-based y values) so the regenerated pages match the original layout.
"""
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.utils import simpleSplit

pdfmetrics.registerFont(TTFont("DV", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DVB", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))

W, H = 612.0, 866.0571
NAVY = (0.07451, 0.219608, 0.290196)
GREY = (0.317647, 0.388235, 0.423529)
TEAL = (0.086275, 0.517647, 0.466667)
GREEN = (0.0, 0.529, 0.349)
ORANGE = (0.878, 0.341, 0.035)
ROWALT = (0.945098, 0.964706, 0.968627)
RULE = (0.854902, 0.894118, 0.905882)
STATBG = (0.917647, 0.956863, 0.94902)
WHITE = (1, 1, 1)

X_L, X_R = 37.03, 574.97
TX = 43.2
COLS = [43.2, 87.43, 214.97, 463.89, 519.43]
PAD = 6.17
COLW = [COLS[1] - COLS[0] - 2 * PAD, COLS[2] - COLS[1] - 2 * PAD,
        COLS[3] - COLS[2] - 2 * PAD, COLS[4] - COLS[3] - 2 * PAD, X_R - COLS[4] - 2 * PAD]
FS = 8.74
LEAD = 11.83
ROW_BASE = 15.95          # first baseline below row top
ROW_PAD = 14.4            # row height = ROW_PAD + LEAD * lines
CHAP_H = 26.8
TABLE_BOTTOM = 808.0      # rows must end above this
FOOTER = "CAIE 9709 | Chapters 7-8 | Checked 22 November 2026"


def Y(top):
    return H - top


def text(c, x, base_top, s, font="DV", size=FS, color=NAVY):
    c.setFillColorRGB(*color)
    c.setFont(font, size)
    c.drawString(x, Y(base_top), s)


def rect(c, x0, top, x1, bottom, color):
    c.setFillColorRGB(*color)
    c.rect(x0, Y(bottom), x1 - x0, bottom - top, stroke=0, fill=1)


def footer(c, pageno, footer_text):
    c.setStrokeColorRGB(*RULE)
    c.setLineWidth(0.4)
    c.line(X_L, Y(825.86), X_R, Y(825.86))
    text(c, X_L, 840.26, footer_text, size=8.23, color=GREY)
    c.setFillColorRGB(*GREY)
    c.setFont("DV", 8.23)
    c.drawRightString(X_R, Y(840.26), str(pageno))


def wrap(s, width, font="DV", size=FS):
    return simpleSplit(s, font, size, width)


# ---------------------------------------------------------------- index rows
def row_cells(r, here_page):
    papers = " & ".join(r["papers"])
    src = f"{papers} / Q{r['q']} / {r['target']} target / {r['full']} full"
    A = [r["id"], f"p. {here_page}"]
    B = wrap(r["session"], COLW[1]) + wrap(src, COLW[1])
    C = wrap(r["skill"], COLW[2])
    if r["extra"]:
        C += wrap("EXTRA: " + ", ".join(r["extra"]), COLW[2])
    elif r["note"]:
        C += wrap(r["note"], COLW[2])
    return A, B, C, [r["qp"]], [r["ms"]]


def row_lines(r):
    return max(len(x) for x in row_cells(r, 999))


def paginate(rows):
    """Return list of pages; each page is a list of items ('chap', name) / ('row', r)."""
    pages, cur = [], []
    y = 135.7 + 38.05              # first page: header row under title block
    chap = None
    for r in rows:
        if r["chapter"] != chap:
            chap = r["chapter"]
            if y + CHAP_H + ROW_PAD + LEAD * row_lines(r) > TABLE_BOTTOM:
                pages.append(cur); cur = []; y = 48.26 + 38.05
            cur.append(("chap", chap)); y += CHAP_H
        h = ROW_PAD + LEAD * row_lines(r)
        if y + h > TABLE_BOTTOM:
            pages.append(cur); cur = []; y = 48.26 + 38.05
        cur.append(("row", r)); y += h
    pages.append(cur)
    return pages


def draw_table_header(c, top):
    rect(c, X_L, top, X_R, top + 38.05, NAVY)
    b = top + ROW_BASE
    for x, s in zip(COLS, ["ID /", "Source / question", "Skill focus", "QP pp.", "MS pp."]):
        text(c, x, b, s, font="DVB", color=WHITE)
    text(c, COLS[0], b + LEAD, "here", font="DVB", color=WHITE)
    return top + 38.05


def draw_index(c, pages, here, first_pageno, footer_text, end_note=None):
    """Draws index pages. Returns list of (pageno_offset, top, bottom, tid) link boxes."""
    links = []
    alt = 0
    for i, items in enumerate(pages):
        rect(c, 0, 0, W, H, WHITE)
        if i == 0:
            text(c, TX, 80.14, "Question index", font="DVB", size=31.89, color=NAVY)
            sub = ("Original QP/MS page numbers refer to the page labels in the downloaded PDFs. "
                   "The page under each T-ID refers to this booklet.")
            for k, ln in enumerate(wrap(sub, X_R - TX - 1)):
                text(c, TX, 110.49 + 12.85 * k, ln, color=GREY)
            top = 135.7
        else:
            top = 48.26
        hdr_bottom = draw_table_header(c, top)
        y = hdr_bottom
        for kind, val in items:
            if kind == "chap":
                rect(c, X_L, y, X_R, y + CHAP_H, TEAL)
                text(c, COLS[0], y + ROW_BASE, val, font="DVB", color=WHITE)
                y += CHAP_H
                alt = 0
                continue
            r = val
            cells = row_cells(r, here[r["id"]])
            n = max(len(x) for x in cells)
            h = ROW_PAD + LEAD * n
            rect(c, X_L, y, X_R, y + h, ROWALT if alt % 2 == 0 else WHITE)
            alt += 1
            for ci, (x, lines) in enumerate(zip(COLS, cells)):
                for li, s in enumerate(lines):
                    font = "DVB" if (ci == 0 and li == 0) else "DV"
                    text(c, x, y + ROW_BASE + LEAD * li, s, font=font)
            links.append((i, y, y + h, r["id"]))
            y += h
        c.setStrokeColorRGB(*NAVY); c.setLineWidth(0.5)
        c.line(X_L, Y(hdr_bottom), X_R, Y(hdr_bottom))
        if i == len(pages) - 1 and end_note:
            ny = y + 23.15
            for ln in wrap(end_note, X_R - TX - 1):
                text(c, TX, ny, ln, color=GREY); ny += 12.85
        footer(c, first_pageno + i, footer_text)
        c.showPage()
    return links


# ---------------------------------------------------------------- cover
def draw_cover(c, booklet_label, subtitle2, stats, legend_line, sections, notes, footer_text):
    rect(c, 0, 0, W, H, WHITE)
    text(c, TX, 58.54, "CAMBRIDGE INTERNATIONAL AS & A LEVEL", font="DVB", size=10.29, color=TEAL)
    text(c, TX, 113.06, "Further algebra and", font="DVB", size=31.89, color=NAVY)
    text(c, TX, 150.09, "further calculus", font="DVB", size=31.89, color=NAVY)
    text(c, TX, 189.17, "Mathematics 9709", size=17.49, color=GREY)
    text(c, TX, 212.83, subtitle2, size=17.49, color=GREY)
    text(c, TX, 258.09, booklet_label, font="DVB", size=10.29, color=TEAL)
    rect(c, X_L, 280.71, X_R, 358.89, STATBG)
    for (x, b), (num, rest) in zip([(51.43, 303.86), (320.4, 303.86), (51.43, 342.94), (320.4, 342.94)], stats):
        text(c, x, b, num, font="DVB", size=10.8)
        text(c, x + pdfmetrics.stringWidth(num, "DVB", 10.8), b, " " + rest, size=10.8)
    # legend
    b = 388.2
    x = TX
    for s, f, col in [("GREEN = topic focus", "DVB", GREEN), (" | ", "DV", NAVY), ("ORANGE = EXTRA", "DVB", ORANGE)]:
        text(c, x, b, s, font=f, size=10.8, color=col)
        x += pdfmetrics.stringWidth(s, f, 10.8)
    BODYW = 526.0
    b += 16.46
    for ln in wrap(legend_line, BODYW, size=10.8):
        text(c, TX, b, ln, size=10.8); b += 16.46
    b -= 16.46
    for head, body in sections:
        b += 28.8
        text(c, TX, b, head, font="DVB", size=10.8)
        for ln in wrap(body, BODYW, size=10.8):
            b += 16.46
            text(c, TX, b, ln, size=10.8)
    b += 26.74
    for k, note in enumerate(notes):
        if k:
            b += 21.08
        for j, ln in enumerate(wrap(note, X_R - TX - 1)):
            if j:
                b += 12.86
            text(c, TX, b, ln, color=GREY)
    footer(c, 1, footer_text)
    c.showPage()
