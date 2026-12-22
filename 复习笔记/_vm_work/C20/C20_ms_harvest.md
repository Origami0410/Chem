# 主题 20　Polymerisation 真题与评分点核对

## 取题范围

从 [化学真题逐题索引](../../../化学真题逐题索引/README.md) 的 questions.jsonl 全部 5934 条记录中，按 topics 包含 20.x 提取。每条记录的标识、分值、考纲小条、试卷、题面及评分页路径见 C20_questions.tsv，路径相对化学真题逐题索引。笔记中 Mar 即题库 F/M。

|口径|P1 题|P2 小问|P2 分值|
|---|---:|---:|---:|
|原始关联项|57|50|74|
|合并相同整卷，排除撤题|50|39|58|
|其中主标签 20.1|48|39|58|
|其中主标签 18.2|2|0|0|

共涉及 71 份保留卷。所有关联题均有 P1 官方答案键或 P2 本机评分内容，没有撤题，没有空白评分或外部评分记录。

## 按考纲小条归类

人工逐题归类，取主要考法计数，跨小条的题只计一次。全部归类见 outcomes.json。

|主要考法|P1 题|P2 小问|P2 分值|
|---|---:|---:|---:|
|20.1.1 加聚的定义、键的变化与性质|7|9|12|
|20.1.2 由单体写重复单元|9|19|30|
|20.1.3 由链段或重复单元倒推单体|20|4|6|
|20.1.4 处置困难与燃烧产物|8|7|10|
|20.1 计算 聚合度、Mᵣ 与手性碳计数|3|0|0|
|跨章 聚合物侧链的水解|3|0|0|

## P1 跨年重考

题面文字相似度高于 0.85 的共 4 组、8 题。答案字母不同的是选项次序或所求量有变化。

|题号与官方答案|考法|
|---|---|
|9701/12 F/M 2016 Q22 B；9701/11 M/J 2024 Q39 B|加聚链截取两个主链碳还原含氯烯烃|
|9701/11 M/J 2016 Q40 B；9701/11 O/N 2020 Q40 B|加聚物侧链酯基可酸解或碱解|
|9701/12 M/J 2016 Q21 B；9701/12 O/N 2024 Q39 B|烯丙醇加聚保留羟甲基侧链|
|9701/13 M/J 2019 Q22 B；9701/13 M/J 2023 Q39 B|聚合链每碳均带甲基反推2-丁烯|

## 跨考点题目

|id|topics|对应讲解|
|---|---|---|
|s16_11/Q40|18.2、20.1|跨章 聚合物侧链的水解|
|s16_23/Q3(b)(ii)|20.1、14.1|20.1.1 加聚的定义、键的变化与性质|
|s17_12/Q38|20.1、13.4|20.1 计算 聚合度、Mᵣ 与手性碳计数|
|s17_13/Q24|20.1、15.1|跨章 聚合物侧链的水解|
|w17_12/Q23|20.1、13.3|20.1.1 加聚的定义、键的变化与性质|
|s18_23/Q2(b)(ii)|20.1、13.1|20.1.3 由链段或重复单元倒推单体|
|w18_12/Q22|20.1、14.2|20.1.1 加聚的定义、键的变化与性质|
|w20_11/Q40|18.2、20.1|跨章 聚合物侧链的水解|
|s25_23/Q5(b)(vi)|20.1、18.2|20.1.2 由单体写重复单元|
|w25_21/Q4(b)(iii)|20.1、13.4|20.1.2 由单体写重复单元|

## 资料与评分注意事项

- 2025–2027 考纲 p. 37。Coursebook 第 15 章印刷页 315–317。SME_Chem_Notes/20-polymerisation 下 2 份讲义。图版位置见 extract_c20.py。
- “20.1 计算”指由 Mᵣ 求聚合度、数 σ 键与手性碳。“跨章”指侧链酯基、卤素的水解。
- 正文另引标签不在 20 的 s17_12/Q6、s18_12/Q1、w23_12/Q6、w20_12/Q32、s25_23/Q5(c)、m22_22/Q4(b)(iii)、m21_22/Q3(d)(ii)、w22_21/Q4(a)、w22_22/Q3(a)(i)，不在本表计数内。
- P1 只有选项为官方答案，正文的排除理由、中间计算与干扰项来源为讲解。旧 Section B 按题头映射，A = 1、2、3，B = 1、2，C = 2、3，D = 1。
- P2 绿色框是合并给分点后的英文作答示范。以下 MS 文字来自题库，表格分栏、上下标、下划线及分值以链接的评分原页为准。多数 repeat unit 答案为图示，见原页。
- 正文现象表按物质逐行标依据。标“非MS”的取自 Coursebook 或 SME，标“非MS 推导”的资料没有直接写。
- 校正见正文两个 CORRECTED 框，都来自 SME《Addition Polymerisation》pp. 1、3。

## Paper 2 分题核对

### 9701/23 M/J 2016 Q3(b)(ii)　[4]　20.1.1

[整卷](../../../化学真题逐题索引/papers/s16_23.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_23/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s16_23/qp07.png) ／ [评分04](../../../化学真题逐题索引/pages/s16_23/ms04.png)

**题面**　(ii) Suggest a use for each of the products from your equation in (i). Explain what makes each product from (i) suitable for the use you suggest. use of ethene … explanation … use of other product … explanation … [4]

**MS**

~~~text
(ii) ethene use = making polythene/plastic/polymers [1] [4]
feature of ethene = double bond/unsaturated [1]
octane/alkane use = fuel/petrol [1]
feature of octane/alkane = flammability/releases energy when burned/combusted [1]
~~~

### 9701/21 O/N 2016 Q4(b)(iv)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w16_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w16_21/qp08.png) ／ [评分06](../../../化学真题逐题索引/pages/w16_21/ms06.png)

**题面**　(iv) Draw the structure of part of a molecule of the addition polymer formed from this compound, showing exactly three repeat units. [1]

**MS**

~~~text
4(b)(iv) 1 1
~~~

### 9701/22 F/M 2017 Q3(a)(iii)　[2]　20.1.2

[整卷](../../../化学真题逐题索引/papers/m17_22.txt) ／ [题面11](../../../化学真题逐题索引/pages/m17_22/qp11.png) ／ [评分05](../../../化学真题逐题索引/pages/m17_22/ms05.png)

**题面**　(iii) Draw the structure of the repeat unit of polymer Q. [2]

**MS**

~~~text
3(a)(iii) 2
C–C backbone with dangling bonds 1
rest of structure 1
~~~

### 9701/22 O/N 2017 Q4(d)(ii)　[3]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w17_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/w17_22/qp09.png) ／ [题面10](../../../化学真题逐题索引/pages/w17_22/qp10.png) ／ [评分06](../../../化学真题逐题索引/pages/w17_22/ms06.png)

**题面**　(ii) Methylpropene can be polymerised to form a poly(alkene). State the type of polymerisation and draw the repeat unit of the polymer formed from methylpropene. type of polymerisation … repeat unit [3]

**MS**

~~~text
4(d)(ii) addition 〔1〕
〔2〕
marking points:
• correct number of tetravalent carbon atoms in backbone, with extension bonds
• correct groups on backbone carbon atoms and only one repeat unit
~~~

### 9701/22 O/N 2017 Q4(d)(iii)　[1]　20.1.4

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w17_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/w17_22/qp09.png) ／ [题面10](../../../化学真题逐题索引/pages/w17_22/qp10.png) ／ [评分06](../../../化学真题逐题索引/pages/w17_22/ms06.png)

**题面**　(iii) State the difficulty associated with the disposal of poly(alkenes). … [1]

**MS**

~~~text
4(d)(iii) not/non- biodegradable / harmful combustion products 〔1〕
~~~

### 9701/21 M/J 2018 Q2(c)(ii)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/s18_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s18_21/qp06.png) ／ [评分05](../../../化学真题逐题索引/pages/s18_21/ms05.png)

**题面**　(ii) Give the full name of the process used to produce poly(ethene) from ethene. … [1]

**MS**

~~~text
2(c)(ii) addition polymerisation 〔1〕
~~~

### 9701/21 M/J 2018 Q2(c)(iii)　[2]　20.1.4

[整卷](../../../化学真题逐题索引/papers/s18_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s18_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s18_21/qp07.png) ／ [评分06](../../../化学真题逐题索引/pages/s18_21/ms06.png)

**题面**　(iii) Give two reasons why poly(ethene) should be reused or recycled rather than just thrown away. … [2]

**MS**

~~~text
2(c)(iii) two from 〔2〕
save space in landfill
avoid litter
prevent eyesore
non-biodegradable
conserves non-renewable resources
harmful incineration products
harmful to wildlife
~~~

### 9701/21 M/J 2018 Q2(c)(iv)　[2]　20.1.3

[整卷](../../../化学真题逐题索引/papers/s18_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s18_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s18_21/qp07.png) ／ [评分06](../../../化学真题逐题索引/pages/s18_21/ms06.png)

**题面**　(iv) Part of a polymer chain, produced by the same type of process as poly(ethene), is shown. COOCH₃ COOCH₃ COOCH₃ CH₂ C CH₂ C CH₂ C CH₃ CH₃ CH₃ Give the displayed formula of the monomer used to produce this polymer. [2]

**MS**

~~~text
2(c)(iv)
correct monomer 〔1〕
fully displayed 〔1〕
~~~

### 9701/22 M/J 2018 Q3(b)(ii)　[2]　20.1.2

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/s18_22/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/s18_22/ms07.png)

**题面**　(ii) Draw the repeat unit of the polymer that is produced from but-2-ene. [2]

**MS**

~~~text
3(b)(ii) -CH(CH3)CH(CH3)-
OR
even number of C’s in correct backbone with ‘end bonds’ AND no C=C 〔1〕
CH3 and H on each of two C drawn for 1 repeat unit only AND all the carbons must be tetravalent 〔1〕
~~~

### 9701/22 M/J 2018 Q3(b)(iii)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/s18_22/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/s18_22/ms07.png)

**题面**　(iii) Name the type of polymerisation that occurs during the production of the polymer in (ii). … [1]

**MS**

~~~text
3(b)(iii) addition 〔1〕
~~~

### 9701/23 M/J 2018 Q2(b)(ii)　[2]　20.1.3

[整卷](../../../化学真题逐题索引/papers/s18_23.txt) ／ [题面05](../../../化学真题逐题索引/pages/s18_23/qp05.png) ／ [题面06](../../../化学真题逐题索引/pages/s18_23/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/s18_23/ms06.png)

**题面**　(ii) A structural isomer of pent-1-ene is used as the monomer to form a polymer. The repeat unit of this polymer is shown. H CH₃ C C H CH₂CH₃ Draw the displayed formula of the monomer used to make this polymer. Give the name of the monomer. [2]

**MS**

~~~text
2(b)(ii) H 〔1〕
H C H
H H C H
H C C
H C H
H
2-methylbut-1-ene 〔1〕
~~~

### 9701/21 O/N 2018 Q3(c)(i)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w18_21/qp06.png) ／ [题面08](../../../化学真题逐题索引/pages/w18_21/qp08.png) ／ [评分06](../../../化学真题逐题索引/pages/w18_21/ms06.png)

**题面**　(i) State the type of polymerisation that occurs during the production of PTFE. … [1]

**MS**

~~~text
3(c)(i) addition 〔1〕
~~~

### 9701/21 O/N 2018 Q3(c)(ii)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w18_21/qp06.png) ／ [题面08](../../../化学真题逐题索引/pages/w18_21/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/w18_21/ms07.png)

**题面**　(ii) Draw the repeat unit of PTFE. [1]

**MS**

~~~text
3(c)(ii) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/21 O/N 2018 Q3(c)(iii)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w18_21/qp06.png) ／ [题面08](../../../化学真题逐题索引/pages/w18_21/qp08.png) ／ [评分07](../../../化学真题逐题索引/pages/w18_21/ms07.png)

**题面**　(iii) Suggest why PTFE is used as a coating for cooking pans. … [1]

**MS**

~~~text
3(c)(iii) molecule unreactive / inert 〔1〕
~~~

### 9701/21 O/N 2018 Q3(c)(iv)　[2]　20.1.4

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w18_21/qp06.png) ／ [题面08](../../../化学真题逐题索引/pages/w18_21/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/w18_21/qp09.png) ／ [评分07](../../../化学真题逐题索引/pages/w18_21/ms07.png)

**题面**　(iv) Waste disposal can cause litter problems. State two other difficulties associated with the disposal of PTFE. 1 … 2 … [2] Question 4 starts on the next page.

**MS**

~~~text
3(c)(iv) non-biodegradable 〔2〕
creates toxic / harmful gases / HF / CO2 / CO if burnt
~~~

### 9701/22 O/N 2018 Q4(c)　[3]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w18_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w18_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w18_22/qp11.png) ／ [评分09](../../../化学真题逐题索引/pages/w18_22/ms09.png)

**题面**　(c) R can be used to make a polymer, W, in two steps. addition intermediate NaOH(aq) R polymer W polymerisation Draw one repeat unit of W. [3]

**MS**

~~~text
4(c) 〔3〕
OR
-CH2CH(CO2Na)-
~~~

### 9701/22 O/N 2019 Q4(c)(ii)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w19_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w19_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w19_22/qp11.png) ／ [评分09](../../../化学真题逐题索引/pages/w19_22/ms09.png)

**题面**　(ii) Prenol can be polymerised to form poly(prenol). Draw one repeat unit of poly(prenol). [1]

**MS**

~~~text
4(c)(ii) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/22 F/M 2020 Q3(c)(ii)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面09](../../../化学真题逐题索引/pages/m20_22/qp09.png) ／ [题面11](../../../化学真题逐题索引/pages/m20_22/qp11.png) ／ [评分09](../../../化学真题逐题索引/pages/m20_22/ms09.png)

**题面**　(ii) Draw the repeat unit of the addition polymer that can be formed from 4-pentenoic acid. [1]

**MS**

~~~text
3(c)(ii) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/22 F/M 2021 Q3(d)(i)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/m21_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m21_22/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/m21_22/qp10.png) ／ [评分09](../../../化学真题逐题索引/pages/m21_22/ms09.png)

**题面**　(i) Name the type of reaction shown in reaction 1. … [1]

**MS**

~~~text
3(d)(i) addition polymerisation 〔1〕
~~~

### 9701/21 M/J 2021 Q5(d)　[1]　20.1.3

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面09](../../../化学真题逐题索引/pages/s21_21/qp09.png) ／ [评分09](../../../化学真题逐题索引/pages/s21_21/ms09.png)

**题面**　(d) X reacts with another reagent to form Y. Molecules of Y react together to form addition polymer Z. The diagram shows the repeat unit of polymer Z. repeat unit of polymer Z O O⁻Na⁺ Draw the structural formula of monomer Y. [1]

**MS**

~~~text
5(d) 〔1〕
OR CH2CH(CO2(–)Na⁽⁺⁾)
OR CH2=CH(COO⁽⁻⁾Na⁽⁺⁾)
OR OR , etc.
~~~

### 9701/21 M/J 2021 Q5(e)(i)　[1]　20.1.4

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面09](../../../化学真题逐题索引/pages/s21_21/qp09.png) ／ [评分09](../../../化学真题逐题索引/pages/s21_21/ms09.png)

**题面**　(i) Identify a gas released during the combustion of Z which contributes to the enhanced greenhouse effect. … [1]

**MS**

~~~text
5(e)(i) carbon dioxide / CO2 〔1〕
~~~

### 9701/21 M/J 2021 Q5(e)(ii)　[1]　20.1.4

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面09](../../../化学真题逐题索引/pages/s21_21/qp09.png) ／ [评分09](../../../化学真题逐题索引/pages/s21_21/ms09.png)

**题面**　(ii) Identify another gas which could be produced during the combustion of pure Z. Describe a consequence, other than the enhanced greenhouse effect, of its release into the atmosphere. gas … consequence … [1]

**MS**

~~~text
5(e)(ii) CO / hydrocarbons AND toxic / poisonous / harmful to health / (catalyses formation of) photochemical smog 〔1〕
~~~

### 9701/22 O/N 2021 Q3(e)(vi)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w21_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w21_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w21_22/qp11.png) ／ [题面12](../../../化学真题逐题索引/pages/w21_22/qp12.png) ／ [评分11](../../../化学真题逐题索引/pages/w21_22/ms11.png)

**题面**　(vi) Y can form an addition polymer Z. Draw one repeat unit of Z. [1]

**MS**

~~~text
3(e)(vi) 〔1〕
OR
~~~

### 9701/22 F/M 2022 Q4(b)(ii)　[2]　20.1.2

[整卷](../../../化学真题逐题索引/papers/m22_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/m22_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/m22_22/qp13.png) ／ [评分09](../../../化学真题逐题索引/pages/m22_22/ms09.png)

**题面**　(ii) Draw one repeat unit of the addition polymer Perspex®. [2]

**MS**

~~~text
4(b)(ii) 〔2〕
carbon backbone with ‘dangling’ bonds [1]
rest of structure correct [1]
~~~

### 9701/22 M/J 2022 Q4(c)(i)　[1]　20.1.3

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面09](../../../化学真题逐题索引/pages/s22_22/qp09.png) ／ [评分11](../../../化学真题逐题索引/pages/s22_22/ms11.png)

**题面**　(i) Draw the monomer of X. [1]

**MS**

~~~text
4(c)(i) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/22 M/J 2022 Q4(c)(ii)　[1]　20.1.4

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面09](../../../化学真题逐题索引/pages/s22_22/qp09.png) ／ [评分11](../../../化学真题逐题索引/pages/s22_22/ms11.png)

**题面**　(ii) Suggest one reason why the disposal of items made from X is difficult. … [1]

**MS**

~~~text
4(c)(ii) non-biodegradable 〔1〕
OR
poisonous / harmful HCl made when burnt
~~~

### 9701/21 O/N 2022 Q4(d)(i)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面10](../../../化学真题逐题索引/pages/w22_21/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w22_21/qp11.png) ／ [评分09](../../../化学真题逐题索引/pages/w22_21/ms09.png)

**题面**　(i) Identify the type of polymer that forms from C2. … [1]

**MS**

~~~text
4(d)(i) addition 〔1〕
~~~

### 9701/21 O/N 2022 Q4(d)(ii)　[2]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面10](../../../化学真题逐题索引/pages/w22_21/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w22_21/qp11.png) ／ [评分10](../../../化学真题逐题索引/pages/w22_21/ms10.png)

**题面**　(ii) Draw one repeat unit of the polymer formed from C2. [2]

**MS**

~~~text
4(d)(ii) 〔1〕
correct carbon backbone including ‘dangling’ bonds
for ONE repeat unit
rest of structure correct 〔1〕
~~~

### 9701/22 O/N 2022 Q3(b)(i)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/w22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w22_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/w22_22/qp09.png) ／ [评分12](../../../化学真题逐题索引/pages/w22_22/ms12.png)

**题面**　(i) Identify the type of polymer that forms from D2. … [1]

**MS**

~~~text
3(b)(i) addition 〔1〕
~~~

### 9701/22 O/N 2022 Q3(b)(ii)　[2]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w22_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/w22_22/qp09.png) ／ [评分12](../../../化学真题逐题索引/pages/w22_22/ms12.png)

**题面**　(ii) Draw one repeat unit of polymer Z. [2]

**MS**

~~~text
3(b)(ii) 〔1〕
M1 correct carbon backbone of one repeat unit including ‘dangling’ bonds
M2 rest of structure correct 〔1〕
~~~

### 9701/22 F/M 2023 Q4(a)(ii)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/m23_22/qp12.png) ／ [评分09](../../../化学真题逐题索引/pages/m23_22/ms09.png)

**题面**　(ii) Draw the structure of one repeat unit of the addition polymer that forms from E. [1]

**MS**

~~~text
4(a)(ii) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/23 M/J 2023 Q6(a)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/s23_23.txt) ／ [题面12](../../../化学真题逐题索引/pages/s23_23/qp12.png) ／ [评分10](../../../化学真题逐题索引/pages/s23_23/ms10.png)

**题面**　(a) Draw one repeat unit of the addition polymer of W. [1]

**MS**

~~~text
6(a) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/21 O/N 2023 Q4(a)(v)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w23_21/qp12.png) ／ [评分13](../../../化学真题逐题索引/pages/w23_21/ms13.png)

**题面**　(v) C can form an addition polymer. Draw the structure of one repeat unit of this addition polymer. [1]

**MS**

~~~text
4(a)(v) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/22 F/M 2024 Q2(d)(iii)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/m24_22.txt) ／ [题面05](../../../化学真题逐题索引/pages/m24_22/qp05.png) ／ [题面07](../../../化学真题逐题索引/pages/m24_22/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/m24_22/ms07.png)

**题面**　(iii) Draw one repeat unit of the addition polymer that forms from L. [1]

**MS**

~~~text
2(d)(iii) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/22 O/N 2024 Q4(c)(ii)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w24_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w24_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w24_22/qp11.png) ／ [评分10](../../../化学真题逐题索引/pages/w24_22/ms10.png)

**题面**　(ii) Draw the structure of one repeat unit of polymer C in the box. one repeat unit of polymer C [1]

**MS**

~~~text
4(c)(ii) 〔1〕
OR
~~~

### 9701/23 M/J 2025 Q5(b)(vi)　[1]　20.1.2

[整卷](../../../化学真题逐题索引/papers/s25_23.txt) ／ [题面09](../../../化学真题逐题索引/pages/s25_23/qp09.png) ／ [题面11](../../../化学真题逐题索引/pages/s25_23/qp11.png) ／ [评分10](../../../化学真题逐题索引/pages/s25_23/ms10.png)

**题面**　(vi) Z is used to produce addition polymer Q. Draw the repeat unit of polymer Q. [1]

**MS**

~~~text
5(b)(vi) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/21 O/N 2025 Q4(b)(i)　[1]　20.1.1

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w25_21/qp12.png) ／ [评分11](../../../化学真题逐题索引/pages/w25_21/ms11.png)

**题面**　(i) Identify the type of polymerisation that forms poly(propene) from propene. … [1]

**MS**

~~~text
4(b)(i) addition 〔1〕
~~~

### 9701/21 O/N 2025 Q4(b)(iii)　[3]　20.1.2

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w25_21/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w25_21/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/w25_21/ms11.png)

**题面**　(iii) Draw a section of poly(propene), showing two repeat units. Use your diagram to identify the type of stereoisomerism shown by poly(propene). Explain your answer. section of poly(propene) [3]

**MS**

~~~text
4(b)(iii) 〔3〕
M1
M2 optical isomerism
M3 the methylated carbon has four different groups attached
~~~

### 9701/21 O/N 2025 Q4(b)(iv)　[2]　20.1.4

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w25_21/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w25_21/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/w25_21/ms11.png)

**题面**　(iv) State two difficulties associated with the disposal of poly(propene). 1 … 2 … [2]

**MS**

~~~text
4(b)(iv) M1 non-biodegradability 〔2〕
M2 harmful combustion products
~~~

## Paper 1 官方答案一览

|题号|答案|考纲小条|考法|
|---|---|---|---|
|[9701/12 F/M 2016 Q22](../../../化学真题逐题索引/pages/m16_12/qp08.png)|B|20.1.3|加聚链截取两个主链碳还原含氯烯烃|
|[9701/12 F/M 2016 Q29](../../../化学真题逐题索引/pages/m16_12/qp11.png)|A|20.1.4|聚氯乙烯裂解生成含氯烯烃|
|[9701/11 M/J 2016 Q38](../../../化学真题逐题索引/pages/s16_11/qp14.png)|B|20.1.2|环己烯加聚保留原双键两碳在环内|
|[9701/11 M/J 2016 Q40](../../../化学真题逐题索引/pages/s16_11/qp15.png)|B|跨章|加聚物侧链酯基可酸解或碱解|
|[9701/12 M/J 2016 Q21](../../../化学真题逐题索引/pages/s16_12/qp08.png)|B|20.1.2|烯丙醇加聚保留羟甲基侧链|
|[9701/11 O/N 2016 Q22](../../../化学真题逐题索引/pages/w16_11/qp09.png)|D|20.1.4|聚氯乙烯难降解燃烧释放氯化氢|
|[9701/12 F/M 2017 Q24](../../../化学真题逐题索引/pages/m17_12/qp09.png)|B|20.1.1|乙烯加聚后碳碳键变长变弱|
|[9701/11 M/J 2017 Q23](../../../化学真题逐题索引/pages/s17_11/qp08.png)|B|20.1 计算|聚乙烯分子量除单体质量求聚合度|
|[9701/12 M/J 2017 Q38](../../../化学真题逐题索引/pages/s17_12/qp13.png)|B|20.1 计算|聚氯乙烯按重复单元算分子量和手性碳|
|[9701/13 M/J 2017 Q24](../../../化学真题逐题索引/pages/s17_13/qp09.png)|C|跨章|邻二氯乙烯先加聚再水解得多羟基链|
|[9701/11 O/N 2017 Q23](../../../化学真题逐题索引/pages/w17_11/qp09.png)|B|20.1.3|聚合链辨认氯乙烯单体连接方向|
|[9701/12 O/N 2017 Q23](../../../化学真题逐题索引/pages/w17_12/qp08.png)|A|20.1.1|加聚断π键再形成碳碳σ键|
|[9701/12 F/M 2018 Q37](../../../化学真题逐题索引/pages/m18_12/qp11.png)|A|20.1.4|加聚物难生物降解最简式与单体相同|
|[9701/11 M/J 2018 Q37](../../../化学真题逐题索引/pages/s18_11/qp13.png)|C|20.1.3|聚合片段隔碳连氯反推聚氯乙烯|
|[9701/13 M/J 2018 Q22](../../../化学真题逐题索引/pages/s18_13/qp09.png)|D|20.1.4|聚氯乙烯重复单元仅一碳连氯|
|[9701/12 O/N 2018 Q22](../../../化学真题逐题索引/pages/w18_12/qp08.png)|B|20.1.1|乙烯易冷氧化聚乙烯失去双键|
|[9701/11 M/J 2019 Q37](../../../化学真题逐题索引/pages/s19_11/qp13.png)|A|20.1.4|聚烯烃难降解燃烧可能产生有害物|
|[9701/12 M/J 2019 Q22](../../../化学真题逐题索引/pages/s19_12/qp08.png)|D|20.1.3|恢复单体双键再选含双键最长链|
|[9701/13 M/J 2019 Q22](../../../化学真题逐题索引/pages/s19_13/qp10.png)|B|20.1.3|聚合链每碳均带甲基反推2-丁烯|
|[9701/12 F/M 2020 Q24](../../../化学真题逐题索引/pages/m20_12/qp08.png)|A|20.1.3|取相邻主链二碳按侧链复原单体|
|[9701/11 M/J 2020 Q24](../../../化学真题逐题索引/pages/s20_11/qp08.png)|A|20.1.1|聚丙烯饱和主链键角约一百零九度|
|[9701/11 M/J 2020 Q40](../../../化学真题逐题索引/pages/s20_11/qp14.png)|A|20.1.2|三种二氯乙烯共聚检查相邻重复单元|
|[9701/12 M/J 2020 Q29](../../../化学真题逐题索引/pages/s20_12/qp09.png)|D|20.1.1|聚氯乙烯链间靠范德华力维系|
|[9701/11 O/N 2020 Q22](../../../化学真题逐题索引/pages/w20_11/qp07.png)|A|20.1.4|聚氯乙烯完全燃烧仍产生酸性气体|
|[9701/11 O/N 2020 Q40](../../../化学真题逐题索引/pages/w20_11/qp13.png)|B|跨章|聚合物侧链酯基能酸碱水解|
|[9701/12 O/N 2020 Q22](../../../化学真题逐题索引/pages/w20_12/qp07.png)|B|20.1.3|残余双键反推丁二烯与氯乙烯|
|[9701/12 M/J 2021 Q38](../../../化学真题逐题索引/pages/s21_12/qp15.png)|A|20.1.1|加聚反应双键打开形成主链|
|[9701/12 O/N 2021 Q38](../../../化学真题逐题索引/pages/w21_12/qp14.png)|A|20.1.1|含氧分子式也可写出能加聚的烯|
|[9701/12 F/M 2022 Q37](../../../化学真题逐题索引/pages/m22_12/qp14.png)|B|20.1.3|主链每两碳一氯反推氯乙烯|
|[9701/11 M/J 2022 Q39](../../../化学真题逐题索引/pages/s22_11/qp13.png)|D|20.1.3|扣丙烯片段由残余双键还原共轭二烯|
|[9701/12 M/J 2022 Q39](../../../化学真题逐题索引/pages/s22_12/qp14.png)|C|20.1.2|环己烯加聚保环相邻碳接主链|
|[9701/13 M/J 2022 Q40](../../../化学真题逐题索引/pages/s22_13/qp15.png)|C|20.1 计算|加聚物按重复单元数换分子质量|
|[9701/11 O/N 2022 Q39](../../../化学真题逐题索引/pages/w22_11/qp13.png)|C|20.1.2|顺式聚丁二烯双键两侧主链同向|
|[9701/12 O/N 2022 Q39](../../../化学真题逐题索引/pages/w22_12/qp16.png)|C|20.1.3|重复单元还原双键按丙烯主链命名|
|[9701/11 M/J 2023 Q39](../../../化学真题逐题索引/pages/s23_11/qp14.png)|D|20.1.3|主链保留双键反推丁二烯|
|[9701/13 M/J 2023 Q39](../../../化学真题逐题索引/pages/s23_13/qp14.png)|B|20.1.3|主链每碳带一甲基反推2-丁烯单体|
|[9701/12 F/M 2024 Q39](../../../化学真题逐题索引/pages/m24_12/qp15.png)|C|20.1.3|重复单元甲乙侧链反推戊烯双键位置|
|[9701/11 M/J 2024 Q39](../../../化学真题逐题索引/pages/s24_11/qp15.png)|B|20.1.3|还原氯代烯单体按最长链编号|
|[9701/12 M/J 2024 Q39](../../../化学真题逐题索引/pages/s24_12/qp13.png)|D|20.1.2|丙烯酸乙酯加聚保留侧链酯基|
|[9701/13 M/J 2024 Q37](../../../化学真题逐题索引/pages/s24_13/qp14.png)|B|20.1.4|聚氯乙烯燃烧酸性气体与重复单元|
|[9701/11 O/N 2024 Q39](../../../化学真题逐题索引/pages/w24_11/qp15.png)|A|20.1.3|共聚链每两碳拆回两种氯代烯|
|[9701/12 O/N 2024 Q39](../../../化学真题逐题索引/pages/w24_12/qp13.png)|B|20.1.2|烯丙醇加聚羟甲基留侧链|
|[9701/12 F/M 2025 Q29](../../../化学真题逐题索引/pages/m25_12/qp11.png)|C|20.1.2|氰基丙烯酸酯加聚腈和酯均留侧链|
|[9701/11 M/J 2025 Q32](../../../化学真题逐题索引/pages/s25_11/qp13.png)|A|20.1.2|聚氯乙烯链段核对每两碳一氯|
|[9701/12 M/J 2025 Q26](../../../化学真题逐题索引/pages/s25_12/qp10.png)|A|20.1.4|含氯羟基共聚链拆两单体及燃烧危害|
|[9701/13 M/J 2025 Q25](../../../化学真题逐题索引/pages/s25_13/qp11.png)|D|20.1.3|两种重复单元拆回戊烯和丁烯|
|[9701/14 M/J 2025 Q39](../../../化学真题逐题索引/pages/s25_14/qp15.png)|A|20.1.3|每两碳一腈基反推丙烯腈单体|
|[9701/11 O/N 2025 Q32](../../../化学真题逐题索引/pages/w25_11/qp12.png)|D|20.1.3|共聚链拆出甲基丙烯和丙烯|
|[9701/12 O/N 2025 Q39](../../../化学真题逐题索引/pages/w25_12/qp14.png)|A|20.1.3|聚合物乙酰氧侧链还原乙酸乙烯酯|
|[9701/14 O/N 2025 Q39](../../../化学真题逐题索引/pages/w25_14/qp14.png)|D|20.1.3|聚甲基丙烯酸甲酯主链两碳复原双键|
