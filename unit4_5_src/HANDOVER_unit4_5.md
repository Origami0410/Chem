# 交接：Unit 4 / 5 / 6 / 7 / 8 重写版

- 成品：`unit4/`、`unit5/`、`unit6/`、`unit7/`、`unit8/`（每节一张 PNG，另有整单元 PDF）。源文件：`unit4_5_src/u4src`、`u5src`、`u6src`、`u7src`、`u8src`。
- 重出：`python3 unit4_5_src/build.py 4`、`python3 unit4_5_src/build.py 5`、`python3 unit4_5_src/build.py 6`、`python3 unit4_5_src/build.py 7`、`python3 unit4_5_src/build.py 8`，结果在 `unit4_5_src/out/`。需要 `pip install playwright pypdf reportlab` 和 `fonts-noto-cjk`。
- 标记：`«s25·12 o:w17·11»` 来源标签（9608 每个都要写 `o:`），`⟦2⟧` 得分点数，`⟨…⟩` 中文拆解。
- `render/user_4.2_pages.pdf` 是用户自己插进 Unit 4 的三页，原样放在 4.1-F 之后。

## 写法规则（用户确认过）
- 句子可以改写、同义替换，以少背为先；MS 只用来核对得分点有没有丢。
- 每个得分点全单元只写一次。不按卷列答案，不写“哪份卷选哪个”。
- 自选名称题只给一条“首选写什么”，选的是在各卷里最不容易被题干排除的答案。
- 填空、连线、改错、追踪题不放原题，提取成句子、对照表或读法规则。
- MS 里用 `//` 隔开的是同一分，只留最短的一种，并按 1 点标。
- MS 里加粗、下划线的词是必写词，不能删（纯文字提取看不到，要读 PDF 字体）。加粗的 *and* 表示两边都写才给分。比较题要留住比较对象，例如 than VGA。

## 新旧章节对应
- 4.1-E = 旧 4.1-E + F；4.1-F = 旧 G + H；4.2-B = 旧 B + C；4.2-C = 旧 D；4.2-D = 旧 E + F + G；4.3-A = 旧 A + B + C；4.3-B = 旧 D。
- 5.1-D = 旧 D + E + F；5.1-E = 旧 G + H；5.1-F = 旧 I；5.2-A = 旧 A + B + C；5.2-B = 旧 D；5.2-C = 旧 E + F。

- 6.1-B = 旧 6.1-B + C ①；6.1-C = 旧 C ② + D + E + F + G；6.1-D = 旧 H；6.2-A = 旧 6.2-A + B + C + D + G；6.2-B = 旧 E + F。
- 7.1-A = 旧 7.1-A + C + D；7.1-B = 旧 B；7.1-C = 旧 E + F + G ① + H ①；7.1-D = 旧 G + H + I；7.1-E = 旧 J + K + L + M；7.1-F = 旧 L ③ + N + O。

## Unit 8
- 没有旧笔记，从原卷整理。原卷和分类来自用户的公开仓库 ASH19900601/CAIE-9618-CSNotes（只读），分类在 `work/bytopic/8.*`。
- 理解类内容（E-R 图、规范化、SQL）按 Unit 4 汇编的做法写：语句表 + 一个自拟例子 + 读题和易错规则，不列真题答案，不硬凑背诵句。
- 8.1-C 到 8.3 共用一个自拟数据库（STUDENT、COURSE、TUTOR、ENROLMENT），改数据后要重新跑一遍 SQL 核对结果。
- `er.py` 生成 E-R 图的 SVG。

## 核对记录
- 5.2-B ③ 的两句缺点已用 9608 w20·13 Q3(c) 原 MS 核对，意思一致。
