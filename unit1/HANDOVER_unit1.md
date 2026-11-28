# 交接补充：Unit 1（数据表示）

## 交付物
- `CS9618_Unit1_MS_notes.pdf`：38 页，封面目录可跳转（15 节：1-A 到 1-E、2-A 到 2-D、3-A 到 3-B、4-A 到 4-C、5）。
- 源文件：`u1src/*.src.html`，构建前缀 `u1_`。

## 怎么来的
- 这一单元没有原笔记，从原卷直接整理。
- 原卷：9618 2021 s – 2026 s 共 33 份 QP + 33 份 MS（2026 w 还没公布）；9608 2015–2021 共 42 份 QP + 42 份 MS。
- 下载源：papacambridge（`https://pastpapers.papacambridge.com/directories/CAIE/CAIE-pastpapers/upload/{9618|9608}_{s|w}{yy}_{qp|ms}_{11|12|13}.pdf`）；9618 s22 用 PMT；9608 w20 全套、w15 qp12、w21 qp12/13 用 dynamicpapers（`https://dynamicpapers.com/wp-content/uploads/2015/09/<同样文件名>`）。
- 考纲：`https://www.cambridgeinternational.org/Images/721397-2027-2029-syllabus.pdf`（version 3，2026 年 10 月）。

## 逐题人工核对（第二轮）
- 应要求不用关键词筛题：67 份不重复的 QP 逐题读了一遍（另 8 份是同一套题印成两个卷号：9608 s15·11/12、s16·11/12、s17·11/13、w15·11/13、w16·11/13、w17·11/13，9618 s21·11/13、w21·11/13）。
- 逐题记录在 `manual_log.md`：✔ 笔记已有，＋ 补进去了，✘ 不属于第一单元（位操作、IP、parity 等）。
- 补进笔记的：9618 s21·12 Q4(b)(i)、s26·13 Q6(d)、w25·12 Q6(b)；9608 s19·12 Q4(b)、s19·13 Q5(a)、s17·11 Q4(c)、s21·11 Q3(c)(ii)、s17·12 Q4(b)(i)、w20·13 Q1、w21·13 Q6，以及 10 处 1-B 的 9608 同类出处。

## 技术改动（会影响 Unit 2 / 3 的地方都只是新增）
- `render/u2.css` 末尾新增 `table.ans`、`.flag`、`.box.gray`、`pre.wk` 等新类名，旧类名没动。
- `render/build.py`：表头重复的正则从 `cmp|flow` 扩到 `cmp|flow|ans`。
- `render/print.css`：新增 `table.ans tr { break-inside: avoid; }`。
- 新脚本 `render/assemble1.py`（由 assemble3.py 改出）：`build.py u1src u1_` → `assemble1.py`。
- Python 版 Playwright 需要 `pip install playwright`（不用装浏览器，用 `/usr/bin/google-chrome`）。
- 2021 年的标签两套考纲都有，`fixtags.py` 管不到；Unit 1 里的 2021 标签已逐个核对。

## 待你决定
1. 第 5 节（9608 才有的视频、编辑软件）标了“可能超纲”，背不背由你定。
2. 计算题只放了 MS 步骤、评分规则和原题答案；要不要删掉练习表、只留步骤。
3. 第 16 条“最少背诵方案”只在 2-D（矢量图好处）写了一句提示，没有把其他点挪进“可不背”框。
4. 已知的 MS 问题：«o:w15·12» Q3(c) 官方 MS 漏印；«o:w19·13» Q2(b)(ii) MS 把 sampling rate 写成了 sampling resolution；image resolution 的 “per unit measurement / dpi” 几份 MS 说法不一致（已在 2-A 标注）。
