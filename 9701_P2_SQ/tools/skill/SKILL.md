---
name: compile-topic-pastpapers-marked
description: 按章节整理真题的独立题号彩标版。用于分章真题、完整作答版或要求醒目标记范围的练习整理；逐小题审阅，题号紧前加绿/橙色块，保留EXTRA完整题干、作答空间和官方MS。适用于CAIE及其他考试局；不用于单题讲解。
---

# 真题分章练习整理

沿用用户认可的 CAIE 9231 P1 多项式的根练习包。保持相同的视觉系统和资料组织方式；根据新任务重新确定考试范围、题目和数量。

## 题号彩标与完整作答原则（必须执行）

- 按最小原始小题判断主要考点，记录重点/EXTRA；只用代码记录、计分和定位，不用关键词或固定题号代替学科判断。
- 在每个最小小题的**原始题号紧前**加醒目实心色块，并给题号加淡色底框。重点用绿色；EXTRA用橙色。不能只在远处页边、封面或索引标记。
- 保留所选题组的全部原始小题、公共题干、图表、作答线及留白；原本因范围而排除的部分改标EXTRA，同样可以正常作答。不得写“已删、不要求作答”，不得遮盖、灰化正文或压缩作答空间。
- 在官方MS对应题号前同步加相同颜色，保留全部展示小题的完整评分行、续表、替代答案及Guidance。
- 分开统计重点与EXTRA的小题数和分数，以及完整题组总分；颜色只表示范围，不等于零分。整道未入选的大题无需加入专题正文，仍随原卷归档。
- 对照原卷逐项确认题号坐标；同页重复(i)/(ii)按完整层级与实际位置核对，不能拿第一个同名文本自动匹配。色块不得碰到前面的父级题号、正文或图表。
- 阅读 `references/scope-marking.md`，按 `references/data-contract.md` 补齐 `scope_parts` 与QP/MS原始题号坐标。随包脚本缺少映射或发现遮挡会停止，不得通过关闭校验省略标记。

## 开始前

- 从当前请求确定考试局、科目代码、阶段、试卷组件、年份/场次、目标章节与截止日期。只询问会实质改变范围且无法推断的缺失信息。
- 先读 `references/workflow.md` 和 `references/layout.md`。运行脚本前读 `references/data-contract.md`。
- 用图像查看工具查看 `assets/reference-cover.png`、`reference-index.png`、`reference-qp.png`、`reference-ms.png`。它们是版式基准，不是装饰灵感。
- `assets/example-*.json` 是已完成项目的可运行数据示例。复制到新任务工作目录后改写；不要把 9231、2024–2026、13 题、108 分或既有题号当成新任务默认事实。

## 执行流程

1. **核定章节。** 查对应年份的官方考纲，按实际考查知识筛选，不按单个关键词或固定题号筛选。
2. **建立完整来源清单。** 检索真实场次目录，逐一枚举所需组件的所有公开卷号，配对 QP/MS；未公开、缺失和获取失败分开记录。优先官方文件，必要时使用可核验的公开镜像。
3. **下载并核验。** 保留原始文件字节、原名、来源 URL、场次、卷号、页数和 SHA-256。运行 `scripts/fetch_sources.py`；已有文件用 `--offline` 检查，不重复下载。
4. **逐卷筛题。** 文本提取用于定位，原 PDF 渲染用于确认。特别核对分数线、上标、负号、希腊字母以及新根变换。逐卷留下收录/排除及理由，不因“通常这一章在 Q2”跳过其他题。
5. **去重并配答案。** 对真正相同的题只收一次，保留全部原卷和对应关系；题目类似但系数、条件、小问或分值不同则分别收录。QP/MS 核对同年、同场次、同卷号、同题号和所有小问。跨章大题保留完整题组；逐小题标明重点或EXTRA，重点分和完整分分别统计。
6. **编排。** 按年份、场次、卷号排序，统一 T01、T02…；题册和评分册用相同 ID。使用 `scripts/build_booklets.py` 生成两册、中文 HTML 索引、来源清单、题目索引和完整 ZIP。默认保留原题英文与原版数学排版，不重打题干，不加原创解答；使用逐小题scope_parts驱动原题号前的颜色标记。
7. **检查和交付。** 对照来源检查每个入选题及每块评分表的边界，渲染检查所有输出页，确认目录、书签、页码、分值、来源链接和原卷数量。使用当前环境的文件保存能力持久保存成品，交付题册、评分册和完整包。逐个检查QP/MS的题号色块、颜色对应及完整作答空间；保存scope_markers.json映射。简要说明覆盖范围、重点/EXTRA统计、去重数量及缺口。

## 复用命令

`SKILL_DIR` 指本 SKILL.md 所在目录；`WORK` 为本次任务目录。Python 需要 PyMuPDF (`fitz`) 和 ReportLab，Pillow 仅用于检查缩略图。

```bash
python "$SKILL_DIR/scripts/fetch_sources.py" --sources "$WORK/sources.json" --root "$WORK/source-files"
python "$SKILL_DIR/scripts/build_booklets.py" --project "$WORK/project.json" --selection "$WORK/selection.json" --manifest "$WORK/source-files/download_manifest.json" --source-root "$WORK/source-files" --output "$WORK/output"
python "$SKILL_DIR/scripts/render_review.py" "$WORK/output/<package>/<questions>.pdf" --output "$WORK/review/qp"
python "$SKILL_DIR/scripts/render_review.py" "$WORK/output/<package>/<mark-schemes>.pdf" --output "$WORK/review/ms"
```

## 不变的排版约定

- 白底、深蓝正文、青绿强调、浅青统计卡；使用随包字体，具体数值见 `references/layout.md`。
- 封面 → 可跨页的题目目录 → 原题/评分表。目录变长时增加页数并自动重算跳转，不能强行缩小字体或写死正文从第 3 页开始。
- QP 保留原页大小、数学排版、图、分值和答题空间；在安全顶部空白添加很小的来源标识。共享页面才裁切无关题，不裁掉相关设问或留白。
- MS 保留官方评分表及 Question / Answer / Marks / Guidance 列；宽表用横向页，跨页完整保留，不缩成难以阅读的小图。评分表坐标按实际文件核对，不跨考试局照抄。
- 题号与出处清晰，PDF 有书签，HTML 有原卷相对链接；包内文件完整解压后可离线使用。

## 参考资料

- `references/workflow.md`：范围、筛题、去重、公式识别及质量检查。
- `references/layout.md`：精确字体、配色、尺寸和版式。
- `references/scope-marking.md`：题号彩标、完整作答与对应MS的强制规则。
- `references/data-contract.md`：脚本输入、裁切坐标与运行方式。
- `assets/example-project.json`、`example-selection.json`、`example-sources.json`：脱离临时路径的原项目配置。
