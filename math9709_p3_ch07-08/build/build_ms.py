import io, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # own modules only (run with -I)
import pdfplumber
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from reportlab.pdfgen import canvas
import front, ms_layout

DL, OUT = sys.argv[1], sys.argv[2]
rows = json.load(open("index.json"))
qpb = json.load(open("qp_build.json"))
kept = [r for r in rows if r["keep"]]
FOOT = "CAIE 9709 | Chapters 7-8 | Mark schemes | Checked 29 November 2026"
HNAVY, HGREY = (0.07, 0.26, 0.3), (0.25, 0.36, 0.4)


def ms_file(r):
    return f"{DL}/9709_{r['code']}_ms_{r['papers'][0]}.pdf"


def ms_range(r):
    a, *b = r["ms"].split("-")
    return list(range(int(a), int(b[0] if b else a) + 1))


# ------------------------------------------------------------ analyse MS pages
plan = []          # (row, ms page no, analysis)
report = []
for r in kept:
    carry = None
    with pdfplumber.open(ms_file(r)) as pdf:
        for pg in ms_range(r):
            p = pdf.pages[pg - 1]
            t = p.extract_text() or ""
            assert f"Page {pg} of" in t, (r["id"], pg)
            an = ms_layout.analyze(p, r["q"], carry)
            carry = an["last_q"]
            plan.append((r, pg, an))
            report.append((r["id"], pg, [w["text"] for w, _ in an["labels"]],
                           [(round(a), round(b)) for a, b in an["masks"]]))
    if not any(an["labels"] for rr, _, an in plan if rr is r):
        print("WARNING no target label found", r["id"])

idx_pages = front.paginate(kept)
n_front = 1 + len(idx_pages)
here, nxt = {}, n_front + 1
pageno = []
for r, pg, an in plan:
    here.setdefault(r["id"], nxt)
    pageno.append(nxt)
    nxt += 1
total = nxt - 1

marks_full = sum(r["full"] for r in kept)
marks_target = sum(r["target"] for r in kept)
variants = sorted({(r["code"], r["papers"][0]) for r in kept})

buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=(front.W, front.H))
front.draw_cover(
    c, "MARK SCHEME BOOKLET", "Paper 3 | 2024-2026",
    [(str(len(kept)), "unique questions"), (str(marks_full), "full-question marks"),
     (str(len(variants)), "mark schemes used"), (str(len(plan)), "mark scheme pages")],
    f"{qpb['g']} focus parts / {marks_target} marks; {qpb['o']} EXTRA parts / "
    f"{marks_full - marks_target} marks. Colour blocks sit beside each part label in the Question "
    "column, matching the question booklet.",
    [("How to use this booklet",
      "T-IDs and their order match the question booklet. Each page is the original published mark "
      "scheme page listed under MS pp. in the index; rows for other questions on the same page are "
      "blanked out. PDF bookmarks jump directly to each question."),
     ("Mark types",
      "M: method mark. A: accuracy mark, given only when the related M mark is earned. B: mark for "
      "a correct result or statement, independent of method marks. DM or DB: depends on the earlier "
      "M or B mark marked *. FT: follow-through from an earlier error."),
     ("Coverage",
      "Paper 3 only, exactly as in the question booklet: Paper 2 questions and Paper 3 questions "
      "involving a differential equation are not included. February/March, May/June and "
      "October/November 2024 and 2025, plus February/March and May/June 2026.")],
    ["Mark schemes were downloaded from PapaCambridge on 29 November 2026 using the paper, question "
     "and MS page numbers in the original index.",
     "Original questions and marking: Cambridge University Press & Assessment / UCLES. Source PDFs: "
     "PapaCambridge. This is an independent topic compilation."],
    FOOT)
links = front.draw_index(c, idx_pages, here, 2, FOOT)
c.save()
front_reader = PdfReader(io.BytesIO(buf.getvalue()))

# ------------------------------------------------------------ overlays
ob = io.BytesIO()
oc = canvas.Canvas(ob)
readers = {}
for (r, pg, an), npg in zip(plan, pageno):
    f = ms_file(r)
    sp = PdfReader(f).pages[pg - 1]
    w, h = float(sp.mediabox.width), float(sp.mediabox.height)
    if sp.get("/Rotate", 0) % 180:
        w, h = h, w
    oc.setPageSize((w, h))
    oc.setFillColorRGB(1, 1, 1)
    for a, b in an["masks"]:
        oc.rect(56, h - b, 787 - 56, b - a, stroke=0, fill=1)
    for word, part in an["labels"]:
        extra = part in r["extra"] or str(r["q"]) in r["extra"]
        col = front.ORANGE if extra else front.GREEN
        x0, x1, t, b = word["x0"], word["x1"], word["top"], word["bottom"]
        bx0, bx1, bt, bb = x0 - 1.4, x1 + 1.4, t - 1.0, b + 0.6
        oc.saveState()
        oc.setFillColorRGB(*col, alpha=0.12)
        oc.setStrokeColorRGB(*col)
        oc.setLineWidth(0.65)
        oc.rect(bx0, h - bb, bx1 - bx0, bb - bt, stroke=1, fill=1)
        oc.setFillColorRGB(*col)
        oc.rect(max(bx0 - 0.9 - 7.0, 63.0), h - bb + 0.6, 7.0, bb - bt - 1.2, stroke=0, fill=1)
        oc.restoreState()
    base = h - 16.0
    hdr = f"{r['id']} | {r['session']} | Paper {' & '.join(r['papers'])} | Q{r['q']} | {r['full']} marks"
    oc.setFillColorRGB(*HNAVY); oc.setFont("DVB", 8.0); oc.drawString(29.0, base, hdr)
    oc.setFillColorRGB(*HGREY); oc.setFont("DV", 8.0); oc.drawString(w - 102.0, base, f"Booklet p. {npg}")
    oc.showPage()
oc.save()
ov = PdfReader(io.BytesIO(ob.getvalue()))

wr = PdfWriter()
for p in front_reader.pages:
    wr.add_page(p).compress_content_streams(level=9)
for i, (r, pg, an) in enumerate(plan):
    page = wr.add_page(PdfReader(ms_file(r)).pages[pg - 1])   # fresh copy: an MS page can serve two T-IDs
    if page.get("/Rotate", 0):
        page.transfer_rotation_to_content()
    mb = page.mediabox
    assert abs(float(mb.left)) < 0.01 and abs(float(mb.bottom)) < 0.01, (r["id"], pg, mb)
    page.merge_page(ov.pages[i])
    page.compress_content_streams(level=9)
assert len(wr.pages) == total

wr.add_outline_item("Cover", 0)
wr.add_outline_item("Question index", 1)
parents = {}
for r in kept:
    if r["chapter"] not in parents:
        parents[r["chapter"]] = wr.add_outline_item(r["chapter"], here[r["id"]] - 1)
    wr.add_outline_item(f"{r['id']} | {r['session']} | Paper {' & '.join(r['papers'])} | Q{r['q']}",
                        here[r["id"]] - 1, parent=parents[r["chapter"]])
for pi, top, bottom, tid in links:
    wr.add_annotation(1 + pi, Link(rect=(front.X_L, front.H - bottom, front.X_R, front.H - top),
                                   target_page_index=here[tid] - 1))
wr.add_metadata({"/Title": "9709 Paper 3 Chapters 7-8 2024-2026 Mark Schemes",
                 "/Subject": "Mark schemes matching the Paper 3 question booklet (T-IDs retained)"})
wr.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
with open(OUT, "wb") as f:
    wr.write(f)
json.dump({"here": here, "total": total, "plan": [(r["id"], pg, n) for (r, pg, an), n in zip(plan, pageno)],
           "report": report}, open("ms_build.json", "w"), indent=1)
print("pages", total, "front", n_front, "ms pages", len(plan))
for x in report:
    print(x)
