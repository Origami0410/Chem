"""Find which vertical bands of a CAIE mark-scheme page belong to a given question."""
import re

LABEL = re.compile(r"(\d{1,2})((?:\([a-z]{1,4}\))*)$")


def merge(vals, tol=0.9):
    out = []
    for v in sorted(vals):
        if not out or v - out[-1] > tol:
            out.append(v)
    return out


def analyze(p, target, carry):
    """p: pdfplumber page. Returns dict with masks [(top,bottom)], labels, last_q."""
    words = p.extract_words()
    foot = [w["top"] for w in words if w["text"] == "©" and w["top"] > 450]
    foot_top = (min(foot) - 2) if foot else 548.0
    content_top = 47.5
    labels, headers = [], []
    hdrs = [w for w in words if w["text"] == "Question" and w["x0"] < 116 and content_top < w["top"] < foot_top]
    # right border of the Question column: first long vertical rule right of the header word
    qright = 116.0
    if hdrs:
        hx1 = min(h["x1"] for h in hdrs)
        vs = [e["x0"] for e in p.vertical_edges if e["x0"] > hx1 - 0.5 and e["bottom"] - e["top"] > 8]
        if vs:
            qright = min(vs)
    for w in words:
        if not (content_top < w["top"] < foot_top) or w["x0"] > 116:
            continue
        if w["text"] == "Question":
            headers.append(w)
            continue
        m = LABEL.match(w["text"])
        if m and w["x0"] > 55 and w["x1"] < qright - 0.5:
            labels.append((w, int(m.group(1)), m.group(1) + (m.group(2)[:m.group(2).find(")") + 1] if m.group(2) else "")))
    labels.sort(key=lambda t: t[0]["top"])
    headers.sort(key=lambda w: w["top"])
    hl = merge([e["top"] for e in p.horizontal_edges
                if e["x1"] - e["x0"] > 30 and content_top - 1 < e["top"] < foot_top])
    if not hl:
        raise ValueError("no table rules")

    def above(y):
        c = [h for h in hl if h <= y]
        return max(c) if c else content_top

    segs = []
    for w, q, part in labels:
        start = above(w["top"] - 0.5)
        own_hdr = None
        hs = [h for h in headers if h["bottom"] <= start + 0.5 and start - h["bottom"] < 15]
        if hs:
            h = hs[-1]
            grp = [v for v in hl if h["top"] - 14 <= v <= h["top"]]
            own_hdr = min(grp) if grp else above(h["top"] - 0.5)
        segs.append(dict(q=q, part=part, word=w, start=own_hdr if own_hdr is not None else start,
                         row_start=start, own_hdr=own_hdr is not None))
    # merge consecutive labels: a segment ends where the next one starts
    table_end = max(hl)
    for i, s in enumerate(segs):
        s["end"] = segs[i + 1]["start"] if i + 1 < len(segs) else table_end
        s["vis_end"] = s["end"]
        if i + 1 < len(segs) and segs[i + 1]["own_hdr"]:
            # next question is a separate table: stop at this table's own bottom rule
            prev = [h for h in hl if s["row_start"] < h < segs[i + 1]["start"] - 1]
            if prev:
                s["vis_end"] = max(prev)

    vis = []
    first_start = segs[0]["start"] if segs else table_end
    pre_has_rows = any(content_top < h < first_start - 1 for h in hl)
    if carry == target and pre_has_rows:
        vis.append((content_top, first_start + 0.8))
    tsegs = [s for s in segs if s["q"] == target]
    for s in tsegs:
        vis.append((s["start"] - 0.8, s["vis_end"] + 0.8))
    if tsegs and not tsegs[0]["own_hdr"] and not (carry == target and pre_has_rows):
        # keep the column header row of the table the target sits in
        hs = [h for h in headers if h["bottom"] <= tsegs[0]["start"] + 0.5]
        if hs:
            h = hs[-1]
            grp = [v for v in hl if h["top"] - 14 <= v <= h["top"]]
            top = min(grp) if grp else above(h["top"] - 0.5)
            bot = above(h["bottom"] + 6)  # rule under the header row
            vis.append((top - 0.8, bot + 0.8))
    vis.sort()
    # complement inside [content_top, table_end+1]
    masks, y = [], content_top
    lo, hi = content_top, max(table_end + 1.5, content_top)
    for a, b in vis:
        a, b = max(a, lo), min(b, hi)
        if a > y + 0.3:
            masks.append((y, a))
        y = max(y, b)
    if hi > y + 0.3:
        masks.append((y, hi))
    last_q = segs[-1]["q"] if segs else carry
    return dict(masks=masks, labels=[(s["word"], s["part"]) for s in tsegs], last_q=last_q,
                nlabels=len(segs), visible=vis, table_end=table_end)
