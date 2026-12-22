# -*- coding: utf-8 -*-
"""生成 C2_questions.tsv 与 C2_ms_harvest.md。题面和评分文字逐条取自 questions.jsonl，不改写。

用法  CHEM_REPO=<caie-9701-chemistry 根目录> python harvest_c2.py
"""
import json, os, re
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("CHEM_REPO", HERE.parents[2]))
DB, REL = ROOT / "化学真题逐题索引", "../../../化学真题逐题索引/"
rows = [json.loads(l) for l in (DB / "questions.jsonl").read_text(encoding="utf-8-sig").splitlines()]
raw = [r for r in rows if any(t.startswith("2.") for t in r["topics"])]
sel = [r for r in raw if r["id"] == r["canonical_id"] and r["answer_kind"] != "withdrawn"]
out = json.loads((HERE / "outcomes.json").read_text(encoding="utf-8")); out.pop("_说明")
assert set(out) == {r["id"] for r in sel}
NAME = {"2.1 定义": "2.1 定义 unified atomic mass unit 与四个 relative mass 的定义", "2.1 计算": "2.1 计算 由丰度求 Ar，或反求丰度、同位素质量", "2.2.1": "2.2.1 mole 与 Avogadro constant，数粒子", "2.3.1": "2.3.1 离子电荷与化学式", "2.3.2": "2.3.2 写方程式、离子方程式、state symbols", "2.3.3、2.3.5": "2.3.3、2.3.5 empirical 与 molecular formula，质量分数", "2.3.4": "2.3.4 water of crystallisation", "2.4.1(a)": "2.4.1(a) reacting masses 与 percentage yield", "2.4.1(b)": "2.4.1(b) gas volumes 与 combustion", "2.4.1(c)": "2.4.1(c) solutions 与 titration", "2.4.1(d)": "2.4.1(d) limiting 与 excess reagent", "2.4.1(e)": "2.4.1(e) 由数据反推化学计量或身份", "跨章": "跨章 借用本章计算，主考其他主题"}

cols = ["id", "canonical_id", "reference", "paper_type", "primary", "topics", "main_outcome", "all_outcomes", "marks",
        "answer_kind", "answer", "paper_text", "qp_images", "ms_images", "focus"]
lines = ["\t".join(cols)]
for r in raw:
    o = out.get(r["canonical_id"], "")
    v = dict(r, topics=",".join(r["topics"]), qp_images=",".join(r["qp_images"]), ms_images=",".join(r["ms_images"]),
             main_outcome=o[0] if o else "", all_outcomes=",".join(o))
    lines.append("\t".join(re.sub(r"\s+", " ", str(v[c])) for c in cols))
(HERE / "C2_questions.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

p1, p2 = [[r for r in sel if r["paper_type"] == t] for t in ("P1", "P2")]
r1, r2 = [[r for r in raw if r["paper_type"] == t] for t in ("P1", "P2")]
S = lambda rs: sum(r["marks"] for r in rs)
_w = sorted(r["id"] for r in raw if r["answer_kind"] == "withdrawn")
WD = f"官方作废题 {'、'.join(_w)} 不计入。" if _w else "没有撤题，"
md = ["# 主题 2　Atoms, Molecules & Stoichiometry 真题与评分点核对", "## 取题范围",
      f"从 [化学真题逐题索引]({REL}README.md) 的 questions.jsonl 全部 {len(rows)} 条记录中，按 topics 包含 2.x 提取。"
      "每条记录的标识、分值、考纲小条、试卷、题面及评分页路径见 C2_questions.tsv，路径相对化学真题逐题索引。笔记中 Mar 即题库 F/M。",
      "|口径|P1 题|P2 小问|P2 分值|\n|---|---:|---:|---:|\n"
      f"|原始关联项|{len(r1)}|{len(r2)}|{S(r2)}|\n|合并相同整卷，排除撤题|{len(p1)}|{len(p2)}|{S(p2)}|\n"
      + "\n".join(f"|其中主标签 {k}|{sum(r['primary'] == k for r in p1)}|{sum(r['primary'] == k for r in p2)}|{S([r for r in p2 if r['primary'] == k])}|"
                  for k, _ in Counter(r["primary"] for r in sel).most_common()),
      f"共涉及 {len({r['paper'] for r in sel})} 份保留卷。所有关联题均有 P1 官方答案键或 P2 本机评分内容，{WD}没有空白评分或外部评分记录。",
      "## 按考纲小条归类", "人工逐题归类，取主要考法计数，跨小条的题只计一次。全部归类见 outcomes.json。",
      "|主要考法|P1 题|P2 小问|P2 分值|\n|---|---:|---:|---:|\n" + "\n".join(
          f"|{NAME[k]}|{sum(out[r['id']][0] == k for r in p1)}|{sum(out[r['id']][0] == k for r in p2)}|{S([r for r in p2 if out[r['id']][0] == k])}|" for k in NAME)]

norm = lambda r: re.sub(r"[^a-z0-9]+", " ", re.sub(r"^\d+", "", r["question_text"]).lower())
txt, seen, groups = [norm(r) for r in p1], set(), []
for i in range(len(p1)):
    if i in seen: continue
    g = [i] + [j for j in range(i + 1, len(p1)) if (m := SequenceMatcher(None, txt[i], txt[j], autojunk=False)).quick_ratio() > .82 and m.ratio() > .85]
    if len(g) > 1: seen.update(g); groups.append(g)
md += ["## P1 跨年重考", f"题面文字相似度高于 0.85 的共 {len(groups)} 组、{len(seen)} 题。答案字母不同的是选项次序或所求量有变化。",
       "|题号与官方答案|考法|\n|---|---|\n" + "\n".join("|" + "；".join(f"{p1[k]['reference']} {p1[k]['answer']}" for k in g) + f"|{p1[g[0]]['focus']}|" for g in groups)]
md += ["## 跨考点题目", "|id|topics|对应讲解|\n|---|---|---|\n" + "\n".join(
    f"|{r['id']}|{'、'.join(r['topics'])}|{NAME[out[r['id']][0]]}|" for r in sel if len(r["topics"]) > 1)]
md += ["## 资料与评分注意事项",
"""- 2025–2027 考纲 pp. 18–19、p. 80。Coursebook 第 3 章印刷页 36–70。SME_Chem_Notes/2-atoms-molecules-and-stoichiometry 下 7 份讲义。图版位置见 extract_c2.py。
- “2.1 计算”含由质谱数据求 Ar 的题，谱图读法在主题 22。“跨章”指借用 mole 计算但主考 5.1、7.1、14.2、22.2 的小问。
- w19_22/Q4(e)(iv) 题库标为 2.4，实际考 carbocation 稳定性，归入跨章。
- w24_22/Q1(b)(iii) 题面给质量百分比，MS 直接当作丰度加权得 100.92。严格按原子数换算为 97.2，正文已注明。
- m19_22/Q2(a)(i) 问 relative formula mass，MS 按 molecule 给分。
- P1 只有选项为官方答案，正文的算式与干扰项来源为讲解，全部数值已重算。旧 Section B 按题头映射，A = 1、2、3，B = 1、2，C = 2、3，D = 1。
- P2 绿色框是合并给分点后的作答示范。以下 MS 文字来自题库，表格分栏、上下标、下划线及分值以链接的评分原页为准。
- 正文现象表标“非MS”的取自 Coursebook 或 SME，标“非MS 推导”的资料没有直接写。
- 校正见正文五个 CORRECTED 框：SME 的 Avogadro constant 单位与 “molecules of NaCl”；Coursebook 与 SME 的 “ionic compound always empirical”；SME 的 CuSO4•7H2O 例题；SME 的 propane 燃烧式；Coursebook p. 52、p. 60 印刷错误。""", "## Paper 2 分题核对"]
for r in p2:
    links = [f"[整卷]({REL}{r['paper_text']})"] + [f"[{n}{Path(i).stem[2:]}]({REL}{i})" for f, n in (("qp_images", "题面"), ("ms_images", "评分")) for i in r[f]]
    md += [f"### {r['reference']}　[{r['marks']}]　{'、'.join(out[r['id']])}", " ／ ".join(links),
           "**题面**　" + re.sub(r"\s+", " ", r["question_text"]), f"**MS**\n\n~~~text\n{r['answer']}\n~~~"]
md += ["## Paper 1 官方答案一览", "|题号|答案|考纲小条|考法|\n|---|---|---|---|\n" + "\n".join(
    f"|[{r['reference']}]({REL}{r['qp_images'][-1]})|{r['answer']}|{'、'.join(out[r['id']])}|{r['focus']}|" for r in p1)]
(HERE / "C2_ms_harvest.md").write_text("\n\n".join(md) + "\n", encoding="utf-8")
print(len(raw), len(sel), len(groups), len(seen))
