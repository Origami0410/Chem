# -*- coding: utf-8 -*-
"""生成 C10_questions.tsv 与 C10_ms_harvest.md。题面和评分文字逐条取自 questions.jsonl，不改写。

用法  CHEM_REPO=<caie-9701-chemistry 根目录> python harvest_c10.py
"""
import json, os, re
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("CHEM_REPO", HERE.parents[2]))
DB, REL = ROOT / "化学真题逐题索引", "../../../化学真题逐题索引/"
rows = [json.loads(l) for l in (DB / "questions.jsonl").read_text(encoding="utf-8-sig").splitlines()]
raw = [r for r in rows if any(t.startswith("10.") for t in r["topics"])]
sel = [r for r in raw if r["id"] == r["canonical_id"] and r["answer_kind"] != "withdrawn"]
out = json.loads((HERE / "outcomes.json").read_text(encoding="utf-8")); out.pop("_说明")
assert set(out) == {r["id"] for r in sel}
NAME = {"1": "10.1.1 单质反应", "2": "10.1.2 氧化物、氢氧化物、碳酸盐", "3": "10.1.3 热分解", "4": "10.1.4 趋势与预测", "5": "10.1.5 溶解度"}

cols = ["id", "canonical_id", "reference", "paper_type", "primary", "topics", "main_outcome", "all_outcomes", "marks",
        "answer_kind", "answer", "paper_text", "qp_images", "ms_images", "focus"]
lines = ["\t".join(cols)]
for r in raw:
    o = out.get(r["canonical_id"], "")
    v = dict(r, topics=",".join(r["topics"]), qp_images=",".join(r["qp_images"]), ms_images=",".join(r["ms_images"]),
             main_outcome="10.1." + o[0] if o else "", all_outcomes=",".join("10.1." + k for k in sorted(o)))
    lines.append("\t".join(re.sub(r"\s+", " ", str(v[c])) for c in cols))
(HERE / "C10_questions.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")

p1, p2 = [[r for r in sel if r["paper_type"] == t] for t in ("P1", "P2")]
r1, r2 = [[r for r in raw if r["paper_type"] == t] for t in ("P1", "P2")]
S = lambda rs: sum(r["marks"] for r in rs)
md = ["# 主题 10　Group 2 真题与评分点核对", "## 取题范围",
      f"从 [化学真题逐题索引]({REL}README.md) 的 questions.jsonl 全部 {len(rows)} 条记录中，按 topics 包含 10.1 提取。"
      "每条记录的标识、分值、考纲小条、试卷、题面及评分页路径见 C10_questions.tsv，路径相对化学真题逐题索引。笔记中 Mar 即题库 F/M。",
      "|口径|P1 题|P2 小问|P2 分值|\n|---|---:|---:|---:|\n"
      f"|原始关联项|{len(r1)}|{len(r2)}|{S(r2)}|\n|合并相同整卷，排除撤题|{len(p1)}|{len(p2)}|{S(p2)}|\n"
      + "\n".join(f"|其中主标签 {k}|{sum(r['primary'] == k for r in p1)}|{sum(r['primary'] == k for r in p2)}|{S([r for r in p2 if r['primary'] == k])}|"
                  for k, _ in Counter(r["primary"] for r in sel).most_common()),
      f"共涉及 {len({r['paper'] for r in sel})} 份保留卷。所有关联题均有 P1 官方答案键或 P2 本机评分内容，没有撤题、空白评分或外部评分记录。",
      "## 按考纲小条归类", "人工逐题归类，取主要考法计数，跨小条的题只计一次。全部归类见 outcomes.json。",
      "|主要考法|P1 题|P2 小问|P2 分值|\n|---|---:|---:|---:|\n" + "\n".join(
          f"|{NAME[k]}|{sum(out[r['id']][0] == k for r in p1)}|{sum(out[r['id']][0] == k for r in p2)}|{S([r for r in p2 if out[r['id']][0] == k])}|" for k in "35124")]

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
"""- 2025–2027 考纲 p. 27，A Level 27.1 用来划定 BEYOND 的边界。Coursebook 第 11 章印刷页 247–259，第 19 章 pp. 390–391、396。SME_Chem_Notes/10-group-2 下五份讲义。图版位置见 extract_c10.py。
- P1 只有选项为官方答案，正文的排除理由、中间计算与干扰项来源为讲解。旧 Section B 按题头映射，A = 1、2、3，B = 1、2，C = 2、3，D = 1。
- P2 绿色框是合并给分点后的英文作答示范。以下 MS 文字来自题库，表格分栏、上下标、下划线及分值以链接的评分原页为准。
- 四处校正。① SME 的熔点、密度趋势对照 Coursebook Table 11.2。② SME《Reactions of Group 2 Elements》p. 2 的 Mg + H₂O 未配平，Coursebook p. 253 的 (aq) 对照 s17_21/Q3(b)(iii) 与 s19_21/Q1(a)(ii)。③ SME 两篇讲义对 CaSO₄ 的物态不一致，对照 Coursebook p. 251 与 m18_22/Q3(a)(ii)。④ SME 硫酸盐溶解度数值对照 Coursebook Table 19.3 与 w23_12/Q22、s24_11/Q19。
- 正文现象表按物质逐行标依据。标“非MS”的条目已在全题库 P2 评分标准中检索，没有找到对应评分点，取自 Coursebook pp. 236、251–256、376–377，SME 第 10 单元讲义，以及考纲 p. 69 Qualitative analysis notes。标“非MS 推导”的由溶解度数据或趋势推出，资料没有直接写。
- 正文另引用了未标 10.1 的相邻小问和同考点题，用来讲清前提与计算，不计入本单元题数。
- 热稳定性与溶解度趋势的原因属 A Level 27.1，本单元 116 个 P2 小问均未要求解释。""", "## Paper 2 分题核对"]
for r in p2:
    links = [f"[整卷]({REL}{r['paper_text']})"] + [f"[{n}{Path(i).stem[2:]}]({REL}{i})" for f, n in (("qp_images", "题面"), ("ms_images", "评分")) for i in r[f]]
    md += [f"### {r['reference']}　[{r['marks']}]　{'、'.join('10.1.' + k for k in out[r['id']])}", " ／ ".join(links),
           "**题面**　" + re.sub(r"\s+", " ", r["question_text"]), f"**MS**\n\n~~~text\n{r['answer']}\n~~~"]
md += ["## Paper 1 官方答案一览", "|题号|答案|考纲小条|考法|\n|---|---|---|---|\n" + "\n".join(
    f"|[{r['reference']}]({REL}{r['qp_images'][-1]})|{r['answer']}|{'、'.join('10.1.' + k for k in out[r['id']])}|{r['focus']}|" for r in p1)]
(HERE / "C10_ms_harvest.md").write_text("\n\n".join(md) + "\n", encoding="utf-8")
print(len(raw), len(sel), len(groups), len(seen))
