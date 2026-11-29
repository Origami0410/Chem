import io, json, re, sys
from pypdf import PdfReader, PdfWriter
from pypdf.annotations import Link
from reportlab.pdfgen import canvas
import front

SRC, OUT = sys.argv[1], sys.argv[2]
rows = json.load(open("index.json"))
P = json.load(open("pages.json"))
kept = [r for r in rows if r["keep"]]

# original booklet pages per T-ID (headers checked page by page)
pages_of = {}
for o in P[9:]:
    tid = re.search(r"\bT\d+\b", o["hdr"]).group(0)
    pages_of.setdefault(tid, []).append(o["pdf"])
for r in kept:
    pg = pages_of[r["id"]]
    assert pg[0] == r["page"] and pg == list(range(pg[0], pg[-1] + 1)), r["id"]

idx_pages = front.paginate(kept)
n_front = 1 + len(idx_pages)
here, newpage, nxt = {}, [], n_front + 1
for r in kept:
    here[r["id"]] = nxt
    for op in pages_of[r["id"]]:
        newpage.append((op, nxt, r))
        nxt += 1
total = nxt - 1

marks_full = sum(r["full"] for r in kept)
marks_target = sum(r["target"] for r in kept)
markers = json.load(open("markers.json"))
g = sum(1 for r in kept for k, _ in markers[r["id"]] if k == "G")
o = sum(1 for r in kept for k, _ in markers[r["id"]] if k == "O")
variants = sorted({(r["code"], r["papers"][0]) for r in kept})
removed_de = [r["id"] for r in rows if r["removed_reason"] == "Differential equation"]
n_p2 = sum(1 for r in rows if r["removed_reason"] == "Paper 2")

buf = io.BytesIO()
c = canvas.Canvas(buf, pagesize=(front.W, front.H))
c.setTitle("9709 Paper 3 Chapters 7-8 2024-2026 Questions")
front.draw_cover(
    c, "QUESTION BOOKLET", "Paper 3 | 2024-2026",
    [(str(len(kept)), "unique questions"), (str(marks_full), "full-question marks"),
     (str(len(variants)), "paper variants checked"), (str(2 * len(variants)), "source PDFs checked")],
    f"{g} focus parts / {marks_target} marks; {o} EXTRA parts / {marks_full - marks_target} marks. "
    "Both remain fully answerable. Colour blocks sit immediately before each original part label.",
    [("Coverage",
      "February/March, May/June and October/November 2024 and 2025, plus February/March and "
      "May/June 2026. Paper 3 only: all Paper 2 questions and every Paper 3 question involving a "
      "differential equation have been removed. Chapter 8 omits questions that require integration "
      "by parts or substitution. Original T-IDs are retained."),
     ("How to use this booklet",
      "Work through the remaining questions from T01 to T142; gaps in the numbering are removed "
      "questions. Matching IDs appear in the separate mark scheme booklet. The index gives original "
      "question and page numbers; PDF bookmarks jump directly to each question."),
     ("Repeated papers",
      "The same-question variants in the full booklet were all Paper 2, so none remain here. Each "
      "Paper 3 question appears once."),
     ("Cross-topic questions",
      "Chapter 7 covers partial fractions, binomial expansion and relevant polynomial division. "
      "Chapter 8 includes prerequisite calculus. Algebra used in rational integration is indexed "
      "under both topics. Separate iteration and other out-of-scope parts are EXTRA.")],
    ["For 9709/32 May/June 2026, the source uses a separate answer booklet. Extra ruled writing "
     "pages are provided here. October/November 2026 had no publicly available QP/MS pairs at the cutoff.",
     "Original questions and marking: Cambridge University Press & Assessment / UCLES. Source PDFs: "
     "PapaCambridge and QualifiedQuest. This is an independent topic compilation."],
    front.FOOTER)
note = (f"Removed from the full booklet: {n_p2} Paper 2 questions, and the Paper 3 differential "
        f"equation questions {', '.join(removed_de)}.")
links = front.draw_index(c, idx_pages, here, 2, front.FOOTER, end_note=note)
c.save()
front_reader = PdfReader(io.BytesIO(buf.getvalue()))

# page cleanup: drop clipped off-page copies of neighbouring pages and strip the old
# 'Booklet p. N' digits from the visible header; the new number is drawn on top.
from pypdf.generic import ContentStream, TextStringObject, ByteStringObject
DIGITS = set(range(0x13, 0x1d))   # DejaVuSans glyph ids for 0-9

def clean_page(page, reader):
    ops = ContentStream(page.get_contents(), reader).operations
    out, i, n = [], 0, len(ops)
    while i < n:
        args, op = ops[i]
        if op == b"q" and i + 1 < n and ops[i + 1][1] == b"cm":
            a_, b_, c_, d_, e, f = [float(v) for v in ops[i + 1][0]]
            if abs(a_ - 1.028095) < 1e-4 and abs(d_ - 1.028095) < 1e-4 and b_ == 0 and c_ == 0 and abs(f) > 850:
                depth, j = 0, i
                while True:
                    if ops[j][1] == b"q": depth += 1
                    elif ops[j][1] == b"Q":
                        depth -= 1
                        if depth == 0: break
                    j += 1
                i = j + 1
                continue
        out.append((args, op)); i += 1
    # strip header digits
    tm = cm = None; hit = 0
    for k, (args, op) in enumerate(out):
        if op == b"cm": cm = [float(a) for a in args]
        elif op == b"Tm": tm = [float(a) for a in args]
        elif op == b"TJ" and tm and abs(tm[4] - 493.276) < 0.01 and abs(tm[5] - 824.89) < 0.01 and cm and abs(cm[5] + 1.396) < 0.01:
            arr = args[0]
            last = arr[-1]
            raw = bytes(last) if isinstance(last, bytes) else str(last).encode("latin-1")
            stripped = raw.rstrip(bytes(DIGITS))
            assert len(stripped) < len(raw)
            if stripped:
                arr[-1] = ByteStringObject(stripped)
            else:
                del arr[-1]
                if len(arr) and not isinstance(arr[-1], (str, bytes)): del arr[-1]
            hit += 1
    assert hit == 1, hit
    cs = ContentStream(None, reader); cs.operations = out
    page.replace_contents(cs)

src = PdfReader(SRC)
ob = io.BytesIO()
oc = canvas.Canvas(ob)
for op, npg, r in newpage:
    sp = src.pages[op - 1]
    w, h = float(sp.mediabox.width), float(sp.mediabox.height)
    oc.setPageSize((w, h))
    base = h - (864.604 - 846.669)
    oc.setFillColorRGB(0.25, 0.36, 0.4)
    oc.setFont("DV", 8.225)
    oc.drawString(551.186, base, str(npg))
    oc.showPage()
oc.save()
ov = PdfReader(io.BytesIO(ob.getvalue()))

wr = PdfWriter()
for p in front_reader.pages:
    wr.add_page(p).compress_content_streams(level=9)
for i, (op, npg, r) in enumerate(newpage):
    page = wr.add_page(src.pages[op - 1])
    clean_page(page, wr)
    page.merge_page(ov.pages[i])
    page.compress_content_streams(level=9)
assert len(wr.pages) == total

# bookmarks
wr.add_outline_item("Cover", 0)
wr.add_outline_item("Question index", 1)
parents = {}
for r in kept:
    if r["chapter"] not in parents:
        parents[r["chapter"]] = wr.add_outline_item(r["chapter"], here[r["id"]] - 1)
    wr.add_outline_item(f"{r['id']} | {r['session']} | Paper {' & '.join(r['papers'])} | Q{r['q']}",
                        here[r["id"]] - 1, parent=parents[r["chapter"]])
# index row links
for pi, top, bottom, tid in links:
    wr.add_annotation(1 + pi, Link(rect=(front.X_L, front.H - bottom, front.X_R, front.H - top),
                                   target_page_index=here[tid] - 1))
wr.add_metadata({"/Title": "9709 Paper 3 Chapters 7-8 2024-2026 Questions",
                 "/Subject": "CAIE 9709 Paper 3, Chapters 7-8, Paper 2 and differential equation questions removed"})
wr.compress_identical_objects(remove_duplicates=True, remove_unreferenced=True)
with open(OUT, "wb") as f:
    wr.write(f)
json.dump({"map": [(op, npg) for op, npg, r in newpage], "here": here, "total": total, "front": n_front, "kept": [r["id"] for r in kept],
           "g": g, "o": o, "full": marks_full, "target": marks_target, "variants": variants},
          open("qp_build.json", "w"), indent=1)
print("pages", total, "front", n_front, "index pages", len(idx_pages), "kept", len(kept), g, o, marks_full, marks_target)
