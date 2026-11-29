# 脚本输入与复用

所有配置放在本次任务工作目录，不能改写 skill 中的示例。JSON 为 UTF-8；source path 相对 --source-root，所有 page 从 1 开始，表示物理 PDF 页。

## sources.json 与下载清单

参考 `assets/example-sources.json`。每项需要：

- `file_name`：原文件名，仅 basename；同一次任务唯一。
- `session`：场次键，与 project.sessions 和 selection.session 一致。
- `session_label`：归档文件夹名，如 2024-may-june。
- `variant`：字符串卷号，如 "13"。
- `kind`："qp" 或 "ms"。
- `url`、`listing_url`：实际查到的文件和列表链接，不猜造。
- `path`：相对下载根目录的路径，例如 Original_Papers/2024-may-june/QP/9231_s24_qp_13.pdf。
- `expected_text`：封面应出现的科目代码、卷号、场次、年份等。MS 加 MARK SCHEME；不要只检查文件名。
- 可选 `sha256`：已知原文件摘要，用于检查重用文件。

`fetch_sources.py --sources sources.json --root source-files` 只下载不存在的文件，并检查所有项目，写 `source-files/download_manifest.json` 和带物理页标识的 `extracted_text/*.txt`。失败项目保留 status/error，进程非零退出，不假装齐全。`--offline` 禁用下载，可检查用户提供的文件。

build 的 --manifest 接受原 sources 数组或包含 `files` 的下载清单。前者用于已核实来源的本地重建，不替代来源身份审核。构建时重新验证文件可打开、物理页和摘要。

## project.json

复制 `assets/example-project.json` 后修改全部项目内容：科目、章节、年份、截止日期、场次映射、覆盖与排除说明、交叉考点、来源与版权。`book_base`、`period`、`package_name` 用安全短文件名；标题的 HTML 字段仅用 ReportLab 支持的 `<br/>`、`<b>` 等，不使用网页 CSS。

- `title_html` 保持原封面标题的换行节奏；`title_text` 用于元数据。
- `checked_at` 为 ISO 日期；`checked_label` 为 PDF 中的英文日期。
- `sessions` 为场次键到简短英文标签的映射。较长标签可能导致来源行超宽，需要缩短或调整页眉。
- `cross_topic_html`、`duplicate_note`、`html_notes` 根据当次选题填写，不能留下旧题 ID/总分。
- `ms_header_rect` 为已确认的原 MS 表头区域，可由每个 clip.header_rect 覆盖。
- 可选 `ms_page_size` 默认 [842,595]；换考试局时重新核对表格宽度和布局。
- `allow_missing_sources` 默认 false。只有已清楚说明覆盖缺口时才设为 true，输出会列出失败文件；不能用它掩盖题目缺失。
- 统计数量从来源和 selection 计算。`papers` 为已获取的 QP 数，只有完成逐卷审阅后才生成最终文件。

## selection.json

参考 `assets/example-selection.json`。每个唯一题目包含：

```json
{
  "id": "T01", "session": "s24", "variants": ["13"],
  "question": 2, "qp_pages": [4, 5], "marks": 7,
  "topic_en": "Squared roots plus one; second and third power sums",
  "topic_zh": "平方加一的新根；二、三次幂和", "note": "",
  "sources": [{"variant": "13",
    "qp": {"file_name": "9231_s24_qp_13.pdf"},
    "ms": {"file_name": "9231_s24_ms_13.pdf"},
    "ms_pages": [7, 8]}],
  "ms_clips": [
    {"page": 7, "rect": [20,76.64,822,549], "labels": ["2(a)","2(b)"]},
    {"page": 8, "rect": [20,76.64,822,335.58], "labels": ["2(c)"]}
  ]
}
```

- sources 列出全部对应原卷，第一项用于嵌入题册；即使去重，其余原文件也保留。
- 每份 source 的 ms_pages 必须单独核对。若重复题在不同 QP 页，可用 source.qp_pages 覆盖。
- ms_clips 是第一份 source.ms 的裁切区域，使用 `remove_rotation()` 后坐标。每个 clip 生成一页；一个原页可以按完整评分行分成多个 clips。`labels` 是人工审阅记录，不是自动正确性证明。
- 可选 `qp_clips: [{"page":4,"rect":[x0,y0,x1,y1]}]` 用于剔除共享页上的无关题；保留原坐标和页面尺寸。默认插入完整原页。
- 可选 `qp_page_labels` / `ms_page_labels` 提供整数印刷页码，目录显示它们，链接仍用物理页；MS clip.page_label 可覆盖页眉中的标签。非数字页码需要调整显示函数。
- 配置顺序即题目顺序；不会静默重新排序或把近似题去重。筛选、分值、题号对应、重复判定必须在运行前完成。
- 若仅收录部分小问，将 marks 改为收录分值，并设置 `marks_scope_label` 为 `for the selected parts`，避免误标完整大题总分。

## 构建与检查

```bash
python "$SKILL_DIR/scripts/build_booklets.py" \
  --project "$WORK/project.json" --selection "$WORK/selection.json" \
  --manifest "$WORK/source-files/download_manifest.json" \
  --source-root "$WORK/source-files" --output "$WORK/output"
```

输出 `<package>/` 中有 Questions.pdf、Mark_Schemes.pdf、INDEX.html、Original_Papers、download_manifest.json、question_index.json、README.txt；输出目录另有完整 ZIP 和 build_report.json。为避免旧题残留，目标 package 必须为空；重建使用新的 output 目录。

前置页数通过重复排版自动收敛，再计算每题正文页码，不固定为 2。脚本拒绝越界裁切、页码错误、过长页眉或不适合当前纸张的评分表；根据实际页适配，不缩小到难以阅读。

`render_review.py <pdf> --output <dir>` 将每页渲染为 PNG，并每 12 页生成一个 contact sheet。用图像工具查看总览和清晰单页；程序成功不代表数学内容和布局正确。

字体由 assets 提供；许可随包。用当前环境提供的 Python 运行；缺 PyMuPDF/ReportLab/Pillow 时使用环境允许的依赖安装方式。不依赖原对话临时目录、浏览器会话或下载缓存。

## 彩标版必填：scope_parts

每个selection题组保留上述完整QP/MS映射，并增加全部最小标号小题：

```json
"scope_parts": [
  {"label":"1(a)","scope":"target","marks":4,
   "qp_anchors":[{"page":2,"rect":[72,95,90,111]}],
   "ms_anchors":[{"page":3,"rect":[57,93,78,106]}]},
  {"label":"1(b)","scope":"extra","marks":5,
   "qp_anchors":[{"page":2,"rect":[72,410,90,426]}],
   "ms_anchors":[{"page":3,"rect":[57,393,78,406]}]}
]
```

以上坐标仅示意，绝不能照抄。rect紧包原始可见题号；QP可只包(a)或(ii)，MS可包1(a)(ii)。page为第一份原件的物理页，MS坐标在remove_rotation后取得。多份续表或替代答案重复题号分别列anchor；同一小题marks仍只计一次。原字形贴近框边时留足提取所需的微小白边。

可在anchor中用before_rect指定经过目视核对的源坐标色块矩形；不指定时脚本仅根据已确认题号及邻近字形计算安全留白，不能用来分类或猜题号。

row.marks为完整原始题组分，必须等于所有scope_parts分值之和。脚本派生target_marks、extra_marks、full_marks，封面与索引分开显示；scope_markers.json记录实际题册页及题号标记区域。默认强制要求QP/MS每个anchor恰好覆盖一次，缺失、重复或裁断均报错。

旧example-selection.json仅保留基础来源/裁切范例；新版实际运行前必须逐题补齐scope_parts和原始坐标，不能自动补写“已核查”，也不能关闭校验沿用无标记的旧版输出。
