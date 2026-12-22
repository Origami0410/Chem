# -*- coding: utf-8 -*-
"""核对主题 14 源稿。检查引用题号、P1 答案、图号与图片，并列出尚未写进正文的本单元真题。

用法  CHEM_REPO=<caie-9701-chemistry 根目录> python check_c14.py
"""
import json, os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("CHEM_REPO", HERE.parents[2]))
text = (HERE / "chem_topic14_v1.md").read_text(encoding="utf-8")
rows = {}
for line in (ROOT / "化学真题逐题索引/questions.jsonl").read_text(encoding="utf-8-sig").splitlines():
    r = json.loads(line); rows[r["id"]] = r
unit = [r for r in rows.values() if any(t.startswith("14.") for t in r["topics"])
        and r["id"] == r["canonical_id"] and r["answer_kind"] != "withdrawn"]
SEASON = {"Mar": "m", "M/J": "s", "O/N": "w"}
ROMAN = ["i", "ii", "iii", "iv", "v", "vi", "vii"]
REF = re.compile(r"9701/(\d\d) (Mar|M/J|O/N) (20\d\d) Q(\d+)((?:\([a-z]+\))*)(?:–\(([ivx]+)\))?")


def resolve(m):
    """一处引用可能写成 Q2(a)(i)(ii) 或 Q2(a)(ii)–(iv)，展开成题库 id。"""
    paper = SEASON[m[2]] + m[3][2:] + "_" + m[1]
    base = f"{paper}/Q{m[4]}"
    parts = re.findall(r"\(([a-z]+)\)", m[5])
    if not parts:
        return [base] if base in rows else [k for k in rows if k.startswith(base + "(")]
    letter, rom = parts[0], parts[1:]
    if m[6]:
        rom = ROMAN[ROMAN.index(rom[-1]):ROMAN.index(m[6]) + 1]
    if not rom:
        k = f"{base}({letter})"
        return [k] if k in rows else [x for x in rows if x.startswith(k + "(")]
    return [f"{base}({letter})({x})" for x in rom]


bad, cited, checked = [], set(), 0
for m in REF.finditer(text):
    ids = resolve(m)
    if not ids or any(i not in rows for i in ids):
        bad.append(f"题号不存在 {m[0]} -> {ids}"); continue
    cited |= {rows[i]["canonical_id"] for i in ids}
    if rows[ids[0]]["paper_type"] == "P1":
        tail = re.split(r"[；〕）|\n]", text[m.end():m.end() + 160])[0]
        a = re.match(r"，([A-D])(?![A-Za-z])", tail) or re.search(r"均 ([A-D])(?![A-Za-z])", tail)
        if a:
            checked += 1
            if a[1] != rows[ids[0]]["answer"]:
                bad.append(f"答案不符 {m[0]} 写 {a[1]}，官方 {rows[ids[0]]['answer']}")
figs = [int(x) for x in re.findall(r"<figcaption>Figure 14\.(\d+)", text)]
if figs != list(range(1, len(figs) + 1)): bad.append(f"图号不连续 {figs}")
for x in re.findall(r"Figures? 14\.(\d+)(?:–14\.(\d+))?", text):
    if any(v and int(v) > len(figs) for v in x): bad.append(f"正文引用了不存在的图 {x}")
used = set(re.findall(r'src="figs/([^"]+)"', text)); have = {p.name for p in (HERE / "figs").glob("*.png")}
if used != have: bad.append(f"图片不一致 缺 {used - have} 多 {have - used}")
missing = [r for r in unit if r["id"] not in cited]
print(f"引用 {len(REF.findall(text))} 处，P1 答案核对 {checked} 处，图 {len(figs)} 幅")
print(f"本单元 {len(unit)} 题，正文引用 {len(unit) - len(missing)} 题，未引用 {len(missing)}")
for r in missing: print("  未引用", r["id"], r["reference"], r["answer"][:40].replace("\n", " "), r["focus"])
print("\n".join("错误 " + b for b in bad) or "无错误")
sys.exit(bool(bad))
