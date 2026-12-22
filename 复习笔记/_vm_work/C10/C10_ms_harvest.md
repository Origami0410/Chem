# 主题 10　Group 2 真题与评分点核对

## 取题范围

从 [化学真题逐题索引](../../../化学真题逐题索引/README.md) 的 questions.jsonl 全部 5934 条记录中，按 topics 包含 10.1 提取。每条记录的标识、分值、考纲小条、试卷、题面及评分页路径见 C10_questions.tsv，路径相对化学真题逐题索引。笔记中 Mar 即题库 F/M。

|口径|P1 题|P2 小问|P2 分值|
|---|---:|---:|---:|
|原始关联项|176|145|198|
|合并相同整卷，排除撤题|149|116|163|
|其中主标签 10.1|149|111|153|
|其中主标签 3.3|0|2|5|
|其中主标签 5.1|0|1|2|
|其中主标签 11.3|0|1|2|
|其中主标签 2.3|0|1|1|

共涉及 102 份保留卷。所有关联题均有 P1 官方答案键或 P2 本机评分内容，没有撤题、空白评分或外部评分记录。

## 按考纲小条归类

人工逐题归类，取主要考法计数，跨小条的题只计一次。全部归类见 outcomes.json。

|主要考法|P1 题|P2 小问|P2 分值|
|---|---:|---:|---:|
|10.1.3 热分解|56|38|48|
|10.1.5 溶解度|42|14|20|
|10.1.1 单质反应|15|28|40|
|10.1.2 氧化物、氢氧化物、碳酸盐|18|30|41|
|10.1.4 趋势与预测|18|6|14|

## P1 跨年重考

题面文字相似度高于 0.85 的共 26 组、53 题。答案字母不同的是选项次序或所求量有变化。

|题号与官方答案|考法|
|---|---|
|9701/11 M/J 2015 Q13 D；9701/11 M/J 2025 Q23 D|含镁碳酸盐热分解较易放气阻燃|
|9701/12 M/J 2015 Q12 D；9701/11 M/J 2018 Q18 D|硝酸盐热解用气体失重反推锶|
|9701/12 M/J 2015 Q13 B；9701/12 O/N 2023 Q21 B|镁带在冷水中缓慢产生气泡|
|9701/12 F/M 2016 Q18 B；9701/13 M/J 2019 Q15 B|石灰水处理含钙河水析碳酸钙|
|9701/12 M/J 2016 Q16 B；9701/13 M/J 2021 Q18 B|钙加稀硫酸放氢并形成白色硫酸钙|
|9701/13 M/J 2016 Q14 B；9701/11 M/J 2019 Q15 B|镁钡盐逐步反应累计白色沉淀|
|9701/13 M/J 2016 Q16 D；9701/13 M/J 2024 Q20 D|镁与水蒸气生成难溶氧化镁|
|9701/11 O/N 2016 Q16 D；9701/12 M/J 2020 Q13 D；9701/14 O/N 2025 Q19 A|硝酸镁热解按双倍摩尔算二氧化氮质量|
|9701/11 O/N 2016 Q18 D；9701/12 F/M 2022 Q21 D|钡比钙氢氧化物易溶且碳酸盐耐热|
|9701/12 O/N 2016 Q17 C；9701/12 O/N 2025 Q19 C|硝酸镁热解配平两种气体|
|9701/12 F/M 2017 Q18 D；9701/12 M/J 2021 Q15 D|由热稳定性与产气辨认硝酸镁|
|9701/11 M/J 2017 Q14 A；9701/11 M/J 2020 Q14 A|氧化钡与水反应更易滤液碱性更强|
|9701/13 M/J 2017 Q15 D；9701/11 O/N 2023 Q19 D|锶比钙与冷水反应更剧烈|
|9701/12 O/N 2017 Q14 C；9701/11 M/J 2025 Q21 A|类推硝酸镭分解成氧化物及两种气体|
|9701/12 O/N 2017 Q19 C；9701/12 O/N 2023 Q23 C|镁钙硝酸盐热解放氧使木条复燃|
|9701/12 F/M 2018 Q15 B；9701/11 M/J 2023 Q23 B|镁锶混合先沉氢氧化镁和硫酸锶|
|9701/11 M/J 2018 Q19 D；9701/12 F/M 2021 Q14 D|钡遇水迅速放气氧化钡入水强碱性|
|9701/12 M/J 2018 Q16 D；9701/12 F/M 2023 Q23 D|镁至钡硫酸盐溶解度递减|
|9701/13 M/J 2018 Q14 C；9701/11 M/J 2022 Q20 C|矿石加硫酸过滤分离硫酸钡和镁盐|
|9701/13 M/J 2018 Q32 A；9701/11 M/J 2021 Q36 A|钙镁比较还原性碳酸盐及氢氧化物|
|9701/11 O/N 2018 Q35 A；9701/12 M/J 2021 Q36 A|多路线制硫酸钡均需过滤洗涤干燥|
|9701/12 O/N 2018 Q14 B；9701/13 M/J 2022 Q21 B|二族硝酸盐热解定量反推钙|
|9701/11 M/J 2019 Q14 A；9701/14 M/J 2025 Q19 A|钡与冷水迅速放氢提高溶液碱性|
|9701/11 O/N 2019 Q14 B；9701/11 O/N 2023 Q21 B|五克硝酸盐热解按气体失重推钙|
|9701/11 O/N 2019 Q15 B；9701/12 M/J 2023 Q21 B|加硫酸根多沉钡加氢氧根多沉镁|
|9701/12 F/M 2022 Q20 B；9701/11 O/N 2025 Q20 B|等质量二族盐热解比较每克产气量|

## 跨考点题目

|id|topics|对应讲解|
|---|---|---|
|w17_22/Q3(b)(ii)|3.3、10.1|10.1.4 趋势与预测|
|s18_22/Q1(b)(iv)|3.3、10.1|10.1.4 趋势与预测|
|m19_22/Q1(d)(ii)|5.1、10.1|10.1.3 热分解|
|s20_21/Q4(b)|10.1、12.1|10.1.2 氧化物、氢氧化物、碳酸盐|
|m23_22/Q2(d)(i)|11.3、10.1|10.1.5 溶解度|
|s24_21/Q2(c)(ii)|2.3、10.1|10.1.2 氧化物、氢氧化物、碳酸盐|
|w24_22/Q3(a)(iv)|10.1、12.1|10.1.2 氧化物、氢氧化物、碳酸盐|

## 资料与评分注意事项

- 2025–2027 考纲 p. 27，A Level 27.1 用来划定 BEYOND 的边界。Coursebook 第 11 章印刷页 247–259，第 19 章 pp. 390–391、396。SME_Chem_Notes/10-group-2 下五份讲义。图版位置见 extract_c10.py。
- P1 只有选项为官方答案，正文的排除理由、中间计算与干扰项来源为讲解。旧 Section B 按题头映射，A = 1、2、3，B = 1、2，C = 2、3，D = 1。
- P2 绿色框是合并给分点后的英文作答示范。以下 MS 文字来自题库，表格分栏、上下标、下划线及分值以链接的评分原页为准。
- 四处校正。① SME 的熔点、密度趋势对照 Coursebook Table 11.2。② SME《Reactions of Group 2 Elements》p. 2 的 Mg + H₂O 未配平，Coursebook p. 253 的 (aq) 对照 s17_21/Q3(b)(iii) 与 s19_21/Q1(a)(ii)。③ SME 两篇讲义对 CaSO₄ 的物态不一致，对照 Coursebook p. 251 与 m18_22/Q3(a)(ii)。④ SME 硫酸盐溶解度数值对照 Coursebook Table 19.3 与 w23_12/Q22、s24_11/Q19。
- 正文现象表按物质逐行标依据。标“非MS”的条目已在全题库 P2 评分标准中检索，没有找到对应评分点，取自 Coursebook pp. 236、251–256、376–377，SME 第 10 单元讲义，以及考纲 p. 69 Qualitative analysis notes。标“非MS 推导”的由溶解度数据或趋势推出，资料没有直接写。
- 正文另引用了未标 10.1 的相邻小问和同考点题，用来讲清前提与计算，不计入本单元题数。
- 热稳定性与溶解度趋势的原因属 A Level 27.1，本单元 116 个 P2 小问均未要求解释。

## Paper 2 分题核对

### 9701/23 M/J 2015 Q2(a)(i)　[3]　10.1.4、10.1.1

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(i) Describe and explain the trend in reactivity of these three elements with cold water. … [3]

**MS**

~~~text
2 (a) (i) Reactivity increases down the group [1]
OR reference to observations that indicate trend
Outer electrons lost more easily down group [1]
Due to increased distance/shielding of outer electrons from nucleus [1] [3]
~~~

### 9701/23 M/J 2015 Q2(a)(ii)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(ii) Give the equation for the reaction of magnesium with cold water. … [1]

**MS**

~~~text
(ii) Mg + 2H2O → Mg(OH)2 + H2 [1] [1]
~~~

### 9701/23 M/J 2015 Q2(a)(iii)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(iii) Suggest why the water eventually turns cloudy during the reaction of magnesium with cold water. … [1]

**MS**

~~~text
(iii) Magnesium hydroxide sparingly soluble/insoluble [1] [1]
~~~

### 9701/23 M/J 2015 Q2(a)(iv)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(iv) Suggest the equation for the reaction of hot magnesium with steam. … [1]

**MS**

~~~text
(iv) Mg + H2O → MgO + H2 [1] [1]
~~~

### 9701/23 M/J 2015 Q2(b)(i)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(i) Give the equation for the reaction of magnesium oxide with nitric acid. … [1]

**MS**

~~~text
(b) (i) MgO + 2HNO3 → Mg(NO3)2 + H2O [1] [1]
~~~

### 9701/23 M/J 2015 Q2(b)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(ii) State the trend in thermal stability of the nitrates of Group II. … [1]

**MS**

~~~text
(ii) (thermal stability) increases down the group [1] [1]
~~~

### 9701/23 M/J 2015 Q2(b)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(iii) Give the equation for the thermal decomposition of magnesium nitrate. … [1]

**MS**

~~~text
(iii) 2Mg(NO3)2 → 2MgO + 4NO2 + O2 [1] [1]
~~~

### 9701/23 M/J 2015 Q2(d)(i)　[2]　10.1.2、10.1.3

[整卷](../../../化学真题逐题索引/papers/s15_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s15_23/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s15_23/qp05.png) ／ [评分03](../../../化学真题逐题索引/pages/s15_23/ms03.png)

**题面**　(i) Write equations to show how calcium carbonate can be converted into calcium hydroxide by a two-step process. … [2] A garden pond, with a total volume of 8000 dm³, has been contaminated in such a way that its pH has fallen to 4. This means that the concentration of hydrogen ions, H⁺, in the water is 1 × 10⁻⁴ mol dm⁻³.

**MS**

~~~text
(d) (i) CaCO3 → CaO + CO2 [1]
CaO + H2O → Ca(OH)2 [1] [2]
~~~

### 9701/22 F/M 2016 Q1(b)(i)　[4]　10.1.3、10.1.1

[整卷](../../../化学真题逐题索引/papers/m16_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/m16_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/m16_22/qp03.png) ／ [评分02](../../../化学真题逐题索引/pages/m16_22/ms02.png)

**题面**　(i) Give the formula of each of the compounds A to D. A … B … C … D … [4]

**MS**

~~~text
(b) (i) A = Mg(NO3)2 [1]
B = H2 [1] [4]
C = NO2 OR O2 [1]
D = O2 OR NO2 [1]
~~~

### 9701/22 F/M 2016 Q1(b)(ii)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/m16_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/m16_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/m16_22/qp03.png) ／ [评分02](../../../化学真题逐题索引/pages/m16_22/ms02.png)

**题面**　(ii) E reacts with dilute aqueous acid to produce a gas that turns limewater cloudy. Suggest the identity of reagent X. … [1]

**MS**

~~~text
(ii) any Group I carbonate OR ammonium carbonate [1] [1]
[12]
~~~

### 9701/21 M/J 2016 Q3(a)(i)　[3]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_21/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/s16_21/ms04.png)

**题面**　(i) Describe what you would see when some calcium is added to cold water. … [3]

**MS**

~~~text
3 (a) (i) bubbles/effervescence/fizzing [1]
calcium gets smaller/disappears [1] max
water turns cloudy/milky [1] [3]
calcium sinks [1]
~~~

### 9701/21 M/J 2016 Q3(a)(ii)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_21/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/s16_21/ms04.png)

**题面**　(ii) Write an equation for the reaction taking place in (i). … [1]

**MS**

~~~text
(ii) Ca + 2H2O → Ca(OH)2 + H2 [1] [1]
~~~

### 9701/21 M/J 2016 Q3(a)(iii)　[1]　10.1.1、10.1.5

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_21/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/s16_21/ms04.png)

**题面**　(iii) Describe how the reaction of barium with cold water would differ from the reaction of calcium in (i) in terms of what you would see. … [1]

**MS**

~~~text
(iii) faster bubbling/disappearance of Ba
OR [1]
no/less precipitate forms (owtte) [1]
~~~

### 9701/21 M/J 2016 Q3(b)(iv)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s16_21/ms05.png)

**题面**　(iv) Suggest a reason why magnesium oxide cannot be used as a lining for any furnaces containing acidic materials. … [1]

**MS**

~~~text
(iv) MgO is basic / reacts with acid [1] [1]
~~~

### 9701/21 M/J 2016 Q3(c)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s16_21/ms05.png)

**题面**　(i) State the trend in the temperature of thermal decomposition of these Group 2 nitrates and carbonates. … [1]

**MS**

~~~text
(c) (i) increases (down the group) [1] [1]
~~~

### 9701/21 M/J 2016 Q3(c)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s16_21/ms05.png)

**题面**　(ii) Give the equation for the thermal decomposition of magnesium carbonate. … [1]

**MS**

~~~text
(ii) MgCO3 → MgO + CO2 [1] [1]
~~~

### 9701/21 M/J 2016 Q3(c)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s16_21/ms05.png)

**题面**　(iii) Give the equation for the thermal decomposition of calcium nitrate. … [1]

**MS**

~~~text
(iii) 2Ca(NO3)2 → 2CaO + 4NO2 + O2 [1] [1]
[15]
~~~

### 9701/21 O/N 2016 Q3(b)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w16_21/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/w16_21/ms04.png)

**题面**　(i) Identify the anion in salt L. … [1]

**MS**

~~~text
3(b)(i) Nitrate/Nitrate(V)/NO3⁻ 1 1
~~~

### 9701/21 O/N 2016 Q3(b)(ii)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/w16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w16_21/qp07.png) ／ [评分04](../../../化学真题逐题索引/pages/w16_21/ms04.png)

**题面**　(ii) Identify the element M and write an ionic equation for the formation of the white precipitate with sulfuric acid. M = … equation … [1]

**MS**

~~~text
3(b)(ii) Ba/barium OR Sr/Strontium 1
Ba²⁺ + SO4²⁻ → BaSO4 OR Sr²⁺ + SO4²⁻ → SrSO4 1
~~~

### 9701/21 O/N 2016 Q3(b)(iii)　[2]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/w16_21/ms05.png)

**题面**　(iii) Give the formula of salt L and use it to write an equation for the thermal decomposition of salt L. formula of salt L … equation … [2]

**MS**

~~~text
3(b)(iii) Ba(NO3)2 OR Sr(NO3)2 1 2
2Ba(NO3)2 → 2BaO + 4NO2 + O2 1
OR
2Sr(NO3)2 → 2SrO + 4NO2 + O2
~~~

### 9701/21 O/N 2016 Q3(c)(i)　[2]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/w16_21/ms05.png)

**题面**　(i) Write ionic equations for the neutralisation of acid by each of calcium hydroxide and calcium carbonate. calcium hydroxide … calcium carbonate … [2]

**MS**

~~~text
3(c)(i) H⁺ + OH⁻ → H2O OR Ca(OH)2 + 2H⁺ → Ca²⁺ + 2H2O 1 2
2H⁺ + CO3²⁻ → CO2 + H2O OR CaCO3 + 2H⁺ → Ca²⁺ + CO2 + H2O 1
OR H⁺ + CO3²⁻ → HCO3⁻ OR CaCO3 + H⁺ → Ca²⁺ + HCO3⁻
~~~

### 9701/21 O/N 2016 Q3(c)(ii)　[2]　10.1.2、10.1.5

[整卷](../../../化学真题逐题索引/papers/w16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/w16_21/ms05.png)

**题面**　(ii) Suggest and explain why calcium carbonate is a better choice than calcium hydroxide for this purpose in areas of high rainfall. … [2]

**MS**

~~~text
3(c)(ii) Calcium carbonate is insoluble/less soluble (ora) 1 2
Calcium carbonate is less likely to be/won’t get washed away (ora) 1
OR
Calcium carbonate lasts longer (ora)
OR
Calcium carbonate is less reactive/reacts more slowly (ora)
~~~

### 9701/21 O/N 2016 Q3(d)　[2]　10.1.1

[整卷](../../../化学真题逐题索引/papers/w16_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w16_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w16_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/w16_21/ms05.png)

**题面**　(d) Magnesium reacts with both cold water and steam. Give the formula of the magnesium-containing product of each of these reactions. with cold water … with steam … [2]

**MS**

~~~text
3(d) Mg(OH)2 1 2
MgO 1
~~~

### 9701/21 M/J 2017 Q3(a)(iii)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(iii) the element that forms a soluble hydroxide and an insoluble sulfate, … [1]

**MS**

~~~text
3(a)(iii) G 〔1〕
~~~

### 9701/21 M/J 2017 Q3(b)(ii)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(ii) State what would be seen during the reaction in (b)(i). … [1]

**MS**

~~~text
3(b)(ii) white flame/white light/white smoke/white solid 〔1〕
~~~

### 9701/21 M/J 2017 Q3(b)(iii)　[2]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(iii) Write an equation for the reaction of magnesium with cold water. Include state symbols. … [2]

**MS**

~~~text
3(b)(iii) Mg(s) + 2H O(l) ₂ → Mg(OH)₂(s) + H₂(g) 〔2〕
~~~

### 9701/21 M/J 2017 Q3(c)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s17_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(i) Write an equation for the thermal decomposition of magnesium nitrate. … [1]

**MS**

~~~text
3(c)(i) 2Mg(NO3)2 → 2MgO + 4NO2 + O2 〔1〕
~~~

### 9701/21 M/J 2017 Q3(c)(ii)　[2]　10.1.3、10.1.2

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s17_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(ii) The thermal decomposition of calcium carbonate forms a solid product that is industrially important. This solid product reacts with water to form a compound commonly known as slaked lime. Write equations for the thermal decomposition of calcium carbonate and the reaction of the solid product to form slaked lime. thermal decomposition … formation of slaked lime … [2]

**MS**

~~~text
3(c)(ii) CaCO ₃ → CaO + CO₂ 〔1〕
CaO + H₂O → Ca(OH)₂ 〔1〕
~~~

### 9701/21 M/J 2017 Q3(d)(i)　[2]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s17_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(i) Describe this use and explain what makes these two compounds suitable for it. … [2]

**MS**

~~~text
3(d)(i) reduce acidity in soil/increase pH of soil 〔1〕
(both) basic/base(s) 〔1〕
~~~

### 9701/21 M/J 2017 Q3(d)(ii)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s17_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s17_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s17_21/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/s17_21/ms05.png)

**题面**　(ii) Write an ionic equation to illustrate this use of calcium carbonate. … [1]

**MS**

~~~text
3(d)(ii) CaCO + 2H ⁺ → Ca²⁺ + CO + H O 〔1〕
3 2 2
OR
CaCO + 2H ⁺ → Ca²⁺ +H CO
3 2 3
~~~

### 9701/22 O/N 2017 Q3(b)(ii)　[2]　10.1.4

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w17_22/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/w17_22/ms04.png)

**题面**　(ii) The melting point decreases down Group 2. Explain this trend. … [2]

**MS**

~~~text
3(b)(ii) increased metallic/(cat)ionic radius/size 〔1〕
OR decreasing (cat)ion charge-density
decreased attraction (of ions) for delocalised/outer electrons 〔1〕
~~~

### 9701/22 O/N 2017 Q3(c)(i)　[2]　10.1.1

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w17_22/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/w17_22/ms04.png)

**题面**　(i) State the reagent needed for each of reactions 1 and 2. reaction 1 … reaction 2 … [2]

**MS**

~~~text
3(c)(i) reaction 1: HNO3 or nitric((V)) acid 〔1〕
reaction 2: water/H2O 〔1〕
~~~

### 9701/22 O/N 2017 Q3(c)(ii)　[2]　10.1.1

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w17_22/qp06.png) ／ [评分04](../../../化学真题逐题索引/pages/w17_22/ms04.png)

**题面**　(ii) Name X and write an equation for its formation. name … equation … [2]

**MS**

~~~text
3(c)(ii) barium oxide 〔1〕
2Ba + O2 → 2BaO 〔1〕
~~~

### 9701/22 O/N 2017 Q3(c)(iii)　[2]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w17_22/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w17_22/qp07.png) ／ [评分04](../../../化学真题逐题索引/pages/w17_22/ms04.png)

**题面**　(iii) The Ba(NO₃)₂(aq), produced by reaction 1, is heated to dryness. The anhydrous solid is then heated strongly and decomposes. Barium oxide is produced, together with two other products. Identify the two other products of this decomposition reaction and state what would be observed. … [2]

**MS**

~~~text
3(c)(iii) NO2/nitrogen dioxide/nitrogen(IV) oxide AND O2/oxygen 〔1〕
(red/yellow-)brown gas OR gas given off that relights glowing splint 〔1〕
~~~

### 9701/22 O/N 2017 Q3(c)(iv)　[3]　10.1.5

[整卷](../../../化学真题逐题索引/papers/w17_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w17_22/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w17_22/qp07.png) ／ [评分04](../../../化学真题逐题索引/pages/w17_22/ms04.png)

**题面**　(iv) State what would be observed when excess MgSO₄(aq) is added to the Ba(OH)₂(aq) produced in reaction 2. Explain your answer. … [3]

**MS**

~~~text
3(c)(iv) white ppt/solid/suspension 〔1〕
of BaSO4/barium sulfate OR Mg(OH)2/magnesium hydroxide 〔1〕
BaSO4 is insoluble OR Mg(OH)2 is insoluble/partially/slightly/sparingly soluble 〔1〕
~~~

### 9701/22 F/M 2018 Q3(a)(i)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/m18_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/m18_22/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/m18_22/ms05.png)

**题面**　(i) Write an equation for the reaction of calcium with dilute nitric acid. State symbols are not required. … [1]

**MS**

~~~text
3(a)(i) Ca + 2HNO3 → Ca(NO3)2 + H2 〔1〕
~~~

### 9701/22 F/M 2018 Q3(a)(ii)　[2]　10.1.1、10.1.5

[整卷](../../../化学真题逐题索引/papers/m18_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/m18_22/qp07.png) ／ [评分05](../../../化学真题逐题索引/pages/m18_22/ms05.png)

**题面**　(ii) When calcium metal is placed in dilute sulfuric acid, it reacts vigorously at first. After a short time, a crust of calcium sulfate forms on the calcium metal and the reaction stops. Some of the calcium metal and dilute sulfuric acid remain unreacted. Suggest an explanation for these observations. … [2]

**MS**

~~~text
3(a)(ii) CaSO4 does not react (with sulfuric acid) 〔2〕
coating / crust / protective layer / CaSO4 prevents reaction (of sulfuric acid) with calcium
~~~

### 9701/22 M/J 2018 Q1(a)(i)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s18_22/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s18_22/ms04.png)

**题面**　(i) Write an equation for the reaction of magnesium with cold water. … [1]

**MS**

~~~text
1(a)(i) Mg + 2H2O → Mg(OH)2 + H2 〔1〕
~~~

### 9701/22 M/J 2018 Q1(a)(ii)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s18_22/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s18_22/ms04.png)

**题面**　(ii) Suggest why the solution is cloudy after the reaction of magnesium with cold water. … [1]

**MS**

~~~text
1(a)(ii) the product/Mg(OH)2 sparingly soluble/slightly soluble/less soluble (than NaOH) 〔1〕
~~~

### 9701/22 M/J 2018 Q1(b)(i)　[2]　10.1.4

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s18_22/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s18_22/ms04.png)

**题面**　(i) Explain why there is a general increase in reactivity from Mg to Ba. … [2]

**MS**

~~~text
1(b)(i) any two from: 〔2〕
• (from Mg to Ba) larger (atomic) radius/more shells/more shielding
• electron(s) are less tightly held (by nucleus)/less attracted (to nucleus)
• ionisation energy/ies decrease(s)/electron(s) lost (more) easily (down the group)
• lower activation energy (for the reactions down the group)
~~~

### 9701/22 M/J 2018 Q1(b)(ii)　[3]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s18_22/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s18_22/ms04.png)

**题面**　(ii) Give two observations for the reaction of magnesium with oxygen. Write an equation for this reaction. Include state symbols. equation … [3]

**MS**

~~~text
1(b)(ii) white light/white flame 〔1〕
white smoke/white solid 〔1〕
2Mg(s) + O2(g) → 2MgO(s) 〔1〕
~~~

### 9701/22 M/J 2018 Q1(b)(iii)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s18_22/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s18_22/ms04.png)

**题面**　(iii) Write an equation for the reaction of magnesium with sulfuric acid. … [1]

**MS**

~~~text
1(b)(iii) Mg + H2SO4 → MgSO4 + H2 〔1〕
~~~

### 9701/22 M/J 2018 Q1(b)(iv)　[3]　10.1.4

[整卷](../../../化学真题逐题索引/papers/s18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s18_22/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s18_22/ms04.png)

**题面**　(iv) Suggest why there is a general decrease in the melting points of the elements down Group 2. … [3]

**MS**

~~~text
1(b)(iv) any two from: 〔2〕
• increasing (cation) size/(cat)ionic radius increases/increasing size of atoms
• overall charge on (cation) is constant/(+)2/decreasing charge density of (+2 charged cation)
• number of delocalised/outer/valence electrons (per atom) remains the same/2
• increased shielding
〔1〕
decreasing (strength of) attraction between (cat)ion/nucleus/nuclear charge AND delocalised electron(s)
~~~

### 9701/21 O/N 2018 Q2(d)(i)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/w18_21/qp05.png) ／ [评分05](../../../化学真题逐题索引/pages/w18_21/ms05.png)

**题面**　(i) Suggest why calcium hydroxide is added to some soils. … [1]

**MS**

~~~text
2(d)(i) to increase / raise pH 〔1〕
~~~

### 9701/21 O/N 2018 Q2(d)(iii)　[2]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/w18_21/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/w18_21/ms06.png)

**题面**　(iii) Another fertiliser, calcium ammonium nitrate, is formed when solid calcium carbonate is added to a mixture of aqueous ammonium nitrate and dilute nitric acid. Suggest what would be observed in this reaction. … [2]

**MS**

~~~text
2(d)(iii) M1 effervescence / fizzing / bubbling 〔2〕
M2 solid disappears
~~~

### 9701/21 O/N 2018 Q2(d)(iv)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面05](../../../化学真题逐题索引/pages/w18_21/qp05.png) ／ [评分06](../../../化学真题逐题索引/pages/w18_21/ms06.png)

**题面**　(iv) Calcium nitrate decomposes at a higher temperature than calcium ammonium nitrate. Write an equation for the thermal decomposition of calcium nitrate. … [1]

**MS**

~~~text
2(d)(iv) 2Ca(NO3)2 → 2CaO + 4NO2 + O2 〔1〕
~~~

### 9701/22 F/M 2019 Q1(d)(ii)　[2]　10.1.3

[整卷](../../../化学真题逐题索引/papers/m19_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/m19_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/m19_22/qp03.png) ／ [评分04](../../../化学真题逐题索引/pages/m19_22/ms04.png)

**题面**　(ii) NO₂ can be formed by different chemical reactions. Write equations for the formation of NO₂ by: ● the reaction of N₂ with O₂ ● the thermal decomposition of magnesium nitrate. [2]

**MS**

~~~text
1(d)(ii) M1 ½N2 + O2 → NO2 〔2〕
M2 Mg(NO3)2 → MgO + 2NO2 + ½O2
~~~

### 9701/21 M/J 2019 Q1(a)(i)　[2]　10.1.4

[整卷](../../../化学真题逐题索引/papers/s19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s19_21/ms04.png)

**题面**　(i) Calcium reacts in cold water more quickly than magnesium because more energy is required to remove the outer electrons in magnesium. This occurs even though calcium atoms have a greater nuclear charge. Explain why more energy is required to remove the outer electrons in magnesium than in calcium. … [2]

**MS**

~~~text
1(a)(i) M1 (one) fewer (inner) shell of electrons / less shielding (effect) ORA 〔1〕
M2 smaller distance of the outer electrons (from the nucleus) / stronger nuclear attraction to the (outer) electrons ORA 〔1〕
~~~

### 9701/21 M/J 2019 Q1(a)(ii)　[2]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s19_21/ms04.png)

**题面**　(ii) 0.001 mol of strontium reacts with an excess of cold water. When the reaction is complete a colourless solution is seen. Construct the equation for the reaction of strontium with cold water. Include state symbols. … [2]

**MS**

~~~text
1(a)(ii) Sr(s) + 2H2O(l) → Sr(OH)2(aq) + H2(g) 〔1〕
M1 species AND balancing
M2 state symbols 〔1〕
~~~

### 9701/21 M/J 2019 Q1(a)(iii)　[2]　10.1.5

[整卷](../../../化学真题逐题索引/papers/s19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s19_21/ms04.png)

**题面**　(iii) 0.005 mol of calcium and 0.005 mol of strontium are added separately to two beakers. Each beaker contains 100 cm³ of cold water. At the end of each reaction a white solid and a colourless solution are seen in both beakers. Predict which element, calcium or strontium, produces the more alkaline solution. Explain your answer. … [2]

**MS**

~~~text
1(a)(iii) M1 strontium AND forms a more soluble hydroxide 〔1〕
M2 strontium hydroxide is a stronger base / produces more OH⁻ / it dissociates more 〔1〕
~~~

### 9701/21 M/J 2019 Q1(a)(iv)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s19_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s19_21/qp02.png) ／ [评分04](../../../化学真题逐题索引/pages/s19_21/ms04.png)

**题面**　(iv) Describe one observation when magnesium carbonate is added to excess dilute sulfuric acid. … [1]

**MS**

~~~text
1(a)(iv) (white) solid dissolves / effervescence 〔1〕
~~~

### 9701/21 M/J 2019 Q1(b)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s19_21.txt) ／ [题面03](../../../化学真题逐题索引/pages/s19_21/qp03.png) ／ [评分04](../../../化学真题逐题索引/pages/s19_21/ms04.png)

**题面**　(iii) Write an equation for the reaction of XCO₃ when it is heated. … [1]

**MS**

~~~text
1(b)(iii) XCO3 → XO + CO2 〔1〕
~~~

### 9701/23 M/J 2019 Q3(a)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s19_23.txt) ／ [题面06](../../../化学真题逐题索引/pages/s19_23/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/s19_23/ms06.png)

**题面**　3 (a) Magnesium reacts with oxygen to form magnesium oxide. State two observations that would be made when magnesium is heated strongly and placed in a gas jar of pure oxygen. … [1]

**MS**

~~~text
3(a) white light / flame 〔1〕
AND
(produces a) white / grey solid / ash / powder / smoke
~~~

### 9701/23 M/J 2019 Q3(b)(i)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s19_23.txt) ／ [题面06](../../../化学真题逐题索引/pages/s19_23/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/s19_23/ms06.png)

**题面**　(i) Give the equation to show how magnesium oxide relieves acid indigestion. … [1]

**MS**

~~~text
3(b)(i) MgO + 2HCl → MgCl2 + H2O 〔1〕
~~~

### 9701/23 M/J 2019 Q3(d)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s19_23.txt) ／ [题面06](../../../化学真题逐题索引/pages/s19_23/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/s19_23/ms06.png)

**题面**　(i) Write an equation for this reaction. Include state symbols. … [1]

**MS**

~~~text
3(d)(i) MgCO3(s) → MgO(s) + CO2(g) 〔1〕
~~~

### 9701/23 M/J 2019 Q3(d)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s19_23.txt) ／ [题面06](../../../化学真题逐题索引/pages/s19_23/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/s19_23/ms06.png)

**题面**　(ii) Name the type of reaction occurring during this process. … [1]

**MS**

~~~text
3(d)(ii) (thermal) decomposition 〔1〕
~~~

### 9701/22 O/N 2019 Q2(b)(i)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w19_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w19_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/w19_22/ms06.png)

**题面**　(i) Beryllium hydroxide, Be(OH)₂, is an amphoteric compound that shows similar chemical reactions to aluminium oxide. State the meaning of the term amphoteric. … [1]

**MS**

~~~text
2(b)(i) reacts with both acid and base 〔1〕
~~~

### 9701/22 O/N 2019 Q2(b)(iii)　[1]　10.1.1、10.1.2

[整卷](../../../化学真题逐题索引/papers/w19_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w19_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/w19_22/ms06.png)

**题面**　(iii) Two methods of preparing strontium hydroxide are shown. H₂O strontium H₂O strontium strontium hydroxide oxide reaction 1 reaction 2 State one difference between the observations you would make for reaction 1 and reaction 2. … [1]

**MS**

~~~text
2(b)(iii) reaction with strontium / reaction 1 will effervesce / fizz / bubble 〔1〕
OR
no fizzes / bubbles / effervescence with SrO
~~~

### 9701/22 O/N 2019 Q2(b)(iv)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/w19_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/w19_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/w19_22/ms06.png)

**题面**　(iv) State how the solubility of the Group 2 hydroxides changes down the group. … [1]

**MS**

~~~text
2(b)(iv) increases 〔1〕
~~~

### 9701/22 F/M 2020 Q1(a)(i)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/m20_22/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/m20_22/ms05.png)

**题面**　(a) (i) Write the equation for the reaction of calcium oxide with water. … [1]

**MS**

~~~text
1(a)(i) CaO + H2O → Ca(OH)2 〔1〕
~~~

### 9701/21 M/J 2020 Q4(b)　[2]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s20_21.txt) ／ [题面07](../../../化学真题逐题索引/pages/s20_21/qp07.png) ／ [评分08](../../../化学真题逐题索引/pages/s20_21/ms08.png)

**题面**　(b) State two reasons why this mixture of products is added to some soils. 1 … 2 … [2]

**MS**

~~~text
4(b) Two reasons why product mixture is added to soil – allow in any order 〔2〕
M1 Acts as a fertiliser / adds nutrients (for plants)
M2 Neutralise acid soils / increases the pH of acid soil
~~~

### 9701/23 M/J 2020 Q1(a)(i)　[2]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s20_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s20_23/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s20_23/ms06.png)

**题面**　(i) Describe two observations for this reaction. … [2]

**MS**

~~~text
1(a)(i) M1 green flame / white flame (with green tinge) 〔2〕
M2 white solid formed
~~~

### 9701/23 M/J 2020 Q1(a)(ii)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s20_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s20_23/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s20_23/ms06.png)

**题面**　(ii) Write an equation for this reaction. Include state symbols. … [1]

**MS**

~~~text
1(a)(ii) 2Ba(s) + O2(g) → 2BaO(s) 〔1〕
~~~

### 9701/23 M/J 2020 Q1(b)(i)　[3]　10.1.2、10.1.3

[整卷](../../../化学真题逐题索引/papers/s20_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s20_23/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s20_23/ms06.png)

**题面**　(i) Describe how the two-step process is carried out to convert calcium carbonate into calcium hydroxide. Include relevant equations. … [3]

**MS**

~~~text
1(b)(i) M1 heat (followed by) add water 〔3〕
M2 CaCO3 → CaO + CO2
M3 CaO + H2O → Ca(OH)2
~~~

### 9701/23 M/J 2020 Q1(b)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s20_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s20_23/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s20_23/ms06.png)

**题面**　(ii) Name the type of reaction occurring when calcium carbonate is converted into calcium oxide. … [1]

**MS**

~~~text
1(b)(ii) thermal decomposition. 〔1〕
~~~

### 9701/23 M/J 2020 Q1(b)(iii)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s20_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s20_23/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s20_23/ms06.png)

**题面**　(iii) State one common use for both calcium carbonate and calcium hydroxide. … [1]

**MS**

~~~text
1(b)(iii) neutralise acid soil / reduce the acidity in soil / increase the pH in soil 〔1〕
~~~

### 9701/21 O/N 2020 Q2(c)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w20_21.txt) ／ [题面03](../../../化学真题逐题索引/pages/w20_21/qp03.png) ／ [题面04](../../../化学真题逐题索引/pages/w20_21/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/w20_21/ms06.png)

**题面**　(i) State the type of reaction occurring in reaction 1. … [1]

**MS**

~~~text
2(c)(i) thermal decomposition 〔1〕
~~~

### 9701/21 M/J 2021 Q1(b)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s21_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_21/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_21/ms05.png)

**题面**　(iii) Identify another compound containing calcium ions which will also produce carbon dioxide and calcium oxide when it is heated. … [1]

**MS**

~~~text
1(b)(iii) calcium carbonate / CaCO3 〔1〕
~~~

### 9701/22 M/J 2021 Q1(f)(i)　[3]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/s21_22/qp03.png) ／ [评分05](../../../化学真题逐题索引/pages/s21_22/ms05.png)

**题面**　(i) Explain how the action of heat is used to identify which sample is: ● MgCO₃ ● Mg(NO₃)₂ ● MgO. … [3]

**MS**

~~~text
1(f)(i) explain how the action of heat is used to identify the 3 samples 〔1〕
M1 nitrate AND carbonate lose mass / less than 1 g
M2 nitrate produces brown (NO2) fumes 〔1〕
M3 MgO no reaction / MgO no change 〔1〕
~~~

### 9701/22 M/J 2021 Q1(g)　[2]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s21_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/s21_22/qp03.png) ／ [评分06](../../../化学真题逐题索引/pages/s21_22/ms06.png)

**题面**　(g) A sample of MgCO₃(s) is distinguished from a sample of Mg(OH)₂(s) by adding a small amount of each solid to HCl (aq). State one similarity and one difference in these two reactions. similarity … difference … [2]

**MS**

~~~text
1(g) One similarity 〔1〕
M1 solid(s) disappear(s)
One difference 〔1〕
M2 MgCO3 fizzes (due to CO2) OR no fizzing with Mg(OH)2
~~~

### 9701/21 O/N 2021 Q2(a)(i)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/w21_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w21_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w21_21/ms07.png)

**题面**　(a) (i) Reaction 1 produces Ca(NO₃)₂ and one other product. Identify the other product. … [1]

**MS**

~~~text
2(a)(i) hydrogen / H2 〔1〕
~~~

### 9701/21 O/N 2021 Q2(a)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w21_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w21_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w21_21/ms07.png)

**题面**　(ii) Construct an equation for the thermal decomposition of Ca(NO₃)₂(s). … [1]

**MS**

~~~text
2(a)(ii) Ca(NO3)2 → CaO + 2NO2 + ½O2 〔1〕
~~~

### 9701/21 O/N 2021 Q2(a)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w21_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w21_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w21_21/ms07.png)

**题面**　(iii) State the trend in the thermal stability of the Group 2 nitrates down the group. … [1]

**MS**

~~~text
2(a)(iii) (thermal stability) increases 〔1〕
~~~

### 9701/21 O/N 2021 Q2(a)(iv)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w21_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w21_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w21_21/ms07.png)

**题面**　(iv) In reaction 3, excess CO₂ is bubbled through water containing CaCO₃. A solution of Ca(HCO₃)₂(aq) forms. Construct an equation for reaction 3. … [1]

**MS**

~~~text
2(a)(iv) CaCO3 + H2O + CO2 → Ca(HCO3)2 〔1〕
~~~

### 9701/21 O/N 2021 Q2(b)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w21_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w21_21/qp06.png) ／ [评分07](../../../化学真题逐题索引/pages/w21_21/ms07.png)

**题面**　(b) Describe how Ca(OH)₂ is used in agriculture. … [1]

**MS**

~~~text
2(b) reduces acidity of soil 〔1〕
~~~

### 9701/21 M/J 2022 Q1(b)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s22_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s22_21/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s22_21/ms05.png)

**题面**　(b) (i) Write the equation for the thermal decomposition of calcium nitrate. … [1]

**MS**

~~~text
1(b)(i) Ca(NO3)2 → CaO + 2NO2 + ½O2 〔1〕
~~~

### 9701/21 M/J 2022 Q1(b)(ii)　[1]　10.1.3、10.1.4

[整卷](../../../化学真题逐题索引/papers/s22_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s22_21/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s22_21/ms05.png)

**题面**　(ii) Suggest which of the Group 2 nitrates, calcium, magnesium or radium, requires the highest temperature to decompose. Explain your answer. … [1]

**MS**

~~~text
1(b)(ii) radium (nitrate) as thermal stability increases down group / has the greatest thermal stability 〔1〕
~~~

### 9701/21 M/J 2022 Q1(c)　[1]　10.1.5、10.1.4

[整卷](../../../化学真题逐题索引/papers/s22_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s22_21/qp02.png) ／ [评分05](../../../化学真题逐题索引/pages/s22_21/ms05.png)

**题面**　(c) Predict what you would observe when aqueous radium chloride is added to aqueous sodium sulfate. Do not refer to temperature changes in your answer. … [1]

**MS**

~~~text
1(c) white precipitate / solid (of radium sulfate) 〔1〕
~~~

### 9701/21 M/J 2022 Q1(f)(i)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s22_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s22_21/qp02.png) ／ [题面04](../../../化学真题逐题索引/pages/s22_21/qp04.png) ／ [评分05](../../../化学真题逐题索引/pages/s22_21/ms05.png)

**题面**　(i) State one observation when magnesium burns in oxygen. Do not refer to temperature changes in your answer. … [1]

**MS**

~~~text
1(f)(i) white flame / light OR white solid / smoke 〔1〕
~~~

### 9701/22 M/J 2022 Q2(c)(i)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s22_22/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/s22_22/ms06.png)

**题面**　(i) Construct an equation for the reaction of Ra with H₂O. … [1]

**MS**

~~~text
2(c)(i) Ra + 2H2O → Ra(OH)2 + H2 〔1〕
~~~

### 9701/22 M/J 2022 Q2(c)(ii)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s22_22/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/s22_22/ms06.png)

**题面**　(ii) Identify which element, Ra or Ca, reacts with H₂O at a faster rate. Suggest how the observations of each reaction would differ. … [1]

**MS**

~~~text
2(c)(ii) Ra – more bubbles per unit time 〔1〕
OR
With Ra solid disappears more quickly
OR
Ra is the first to stop fizzing
ora
~~~

### 9701/22 M/J 2022 Q2(c)(iii)　[2]　10.1.4

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s22_22/qp04.png) ／ [评分07](../../../化学真题逐题索引/pages/s22_22/ms07.png)

**题面**　(iii) Suggest why these reactions occur at different rates. … [2]

**MS**

~~~text
2(c)(iii) option 1 〔2〕
suggest why these reactions occur at different rates (collision theory)
M1 difference in activation energy / ionisation energy
M2 affects the frequency of effective collisions (between particles / molecules)
OR
affects the proportion of particles with energy greater than activation energy
option 2
suggest why the elements have different reactivity in terms of atomic structure (which results in a different rate)
M1 ionisation energies are different
M2 a decrease in nuclear attraction due to
EITHER
increase in shielding
OR
increase in distance of outer electron from nucleus
OR
increase in number of shells of electrons ora
~~~

### 9701/22 M/J 2022 Q2(c)(iv)　[2]　10.1.5

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s22_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s22_22/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s22_22/ms07.png)

**题面**　(iv) One of the solutions is cloudy when the reaction has finished. At the end of each reaction, universal indicator is added to each reaction mixture. Suggest pH values of the solutions made in both reactions. Explain your answer. … [2]

**MS**

~~~text
2(c)(iv) M1 〔2〕
· pH value (or values) for each solution must be greater > 7
AND
· pH value (or range values) identified for solution made from Ra must be greater than pH values (or range of values)
stated for Ca
M2 any one from:
· solubility of group 2 hydroxides increases down the group
· Ra(OH)2 is more soluble
· greater concentration of OH⁻(aq) in the solution involving Ra
· more OH⁻ (aq) in the solutioninvolvingRa
~~~

### 9701/21 O/N 2022 Q2(b)(i)　[2]　10.1.1、10.1.2

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面04](../../../化学真题逐题索引/pages/w22_21/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/w22_21/ms06.png)

**题面**　(i) Identify the other products of reactions 1 and 2. reaction 1 … reaction 2 … [2]

**MS**

~~~text
2(b)(i) reaction 1 = hydrogen / H2 〔1〕
reaction 2 = carbon dioxide / CO2 AND water / H2O 〔1〕
~~~

### 9701/21 O/N 2022 Q2(b)(ii)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面04](../../../化学真题逐题索引/pages/w22_21/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/w22_21/ms06.png)

**题面**　(ii) Reaction 3 is used to form a precipitate of Mg(OH)₂ from MgCl₂(aq). State why Ca(OH)₂(aq) would not form a precipitate of Ba(OH)₂ from BaCl₂(aq). … [1]

**MS**

~~~text
2(b)(ii) Ba(OH)2 is soluble (in aqueous solution) / solubility of Group 2 hydroxides increases down group 〔1〕
~~~

### 9701/21 O/N 2022 Q2(b)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面04](../../../化学真题逐题索引/pages/w22_21/qp04.png) ／ [评分06](../../../化学真题逐题索引/pages/w22_21/ms06.png)

**题面**　(iii) State the type of reaction that occurs in reaction 4. … [1]

**MS**

~~~text
2(b)(iii) thermal decomposition 〔1〕
~~~

### 9701/22 F/M 2023 Q1(d)(iii)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/m23_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/m23_22/qp03.png) ／ [评分05](../../../化学真题逐题索引/pages/m23_22/ms05.png)

**题面**　(iii) Construct an equation for the reaction of CO₂ with Mg(OH)₂. … [1]

**MS**

~~~text
1(d)(iii) CO2 + Mg(OH)2 → MgCO3 + H2O 〔1〕
~~~

### 9701/22 F/M 2023 Q2(b)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m23_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m23_22/ms06.png)

**题面**　(b) Write an equation for the reaction of magnesium with cold water. … [1]

**MS**

~~~text
2(b) Mg + 2H2O → Mg(OH)2 + H2 〔1〕
~~~

### 9701/22 F/M 2023 Q2(c)　[2]　10.1.5

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m23_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/m23_22/ms06.png)

**题面**　(c) Identify a single reagent that can be used to distinguish separate samples of dilute Mg(NO₃)₂(aq) and dilute Ba(NO₃)₂(aq). Explain your answer. reagent … explanation … [2]

**MS**

~~~text
2(c) reagent = any named/formula of soluble sulfate OR H2SO4 〔1〕
OR any named/formula of soluble hydroxide
BaSO4 insoluble (& MgSO4 soluble) 〔1〕
OR (Ba(OH)2 soluble &) Mg(OH)2 insoluble
~~~

### 9701/22 F/M 2023 Q2(d)(i)　[2]　10.1.5

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面06](../../../化学真题逐题索引/pages/m23_22/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/m23_22/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/m23_22/ms07.png)

**题面**　(d) (i) Describe what is observed when SrI₂(aq) reacts with concentrated sulfuric acid. … [2]

**MS**

~~~text
2(d)(i) white precipitate 〔2〕
yellow solid effervescence / misty fumes
(dark) grey solid / purple gas rotten egg smell
~~~

### 9701/23 M/J 2023 Q2(b)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s23_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s23_23/qp04.png) ／ [评分07](../../../化学真题逐题索引/pages/s23_23/ms07.png)

**题面**　(b) Aluminium nitrate is a white soluble salt. On heating aluminium nitrate, thermal decomposition occurs and a brown gas is seen. State the formula of the salt of another element in Period 3 which also decomposes on heating to produce a brown gas. … [1]

**MS**

~~~text
2(b) Mg(NO3)2 〔1〕
~~~

### 9701/21 O/N 2023 Q2(a)(i)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w23_21/qp06.png) ／ [评分11](../../../化学真题逐题索引/pages/w23_21/ms11.png)

**题面**　(a) (i) State the variation in solubilities of group 2 hydroxides. … [1]

**MS**

~~~text
2(a)(i) increases down the group 〔1〕
~~~

### 9701/21 O/N 2023 Q2(a)(ii)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w23_21/qp06.png) ／ [评分11](../../../化学真题逐题索引/pages/w23_21/ms11.png)

**题面**　(ii) State what is observed in reaction 1. … [1]

**MS**

~~~text
2(a)(ii) white solid disappears 〔1〕
~~~

### 9701/21 O/N 2023 Q2(a)(iii)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w23_21/qp06.png) ／ [评分11](../../../化学真题逐题索引/pages/w23_21/ms11.png)

**题面**　(iii) Suggest a reactant for reaction 2. … [1]

**MS**

~~~text
2(a)(iii) CO2 / carbon dioxide 〔1〕
~~~

### 9701/21 O/N 2023 Q2(a)(iv)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w23_21/qp06.png) ／ [评分11](../../../化学真题逐题索引/pages/w23_21/ms11.png)

**题面**　(iv) Identify A. … [1]

**MS**

~~~text
2(a)(iv) Ba(CH3COO)2 / barium ethanoate 〔1〕
~~~

### 9701/21 O/N 2023 Q2(a)(v)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w23_21/qp06.png) ／ [评分11](../../../化学真题逐题索引/pages/w23_21/ms11.png)

**题面**　(v) Ba(OH)₂ is made by the reaction of Ba with water. Write an equation for this reaction. … [1]

**MS**

~~~text
2(a)(v) Ba + 2H2O → Ba(OH)2 + H2 〔1〕
~~~

### 9701/21 O/N 2023 Q2(b)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w23_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w23_21/qp07.png) ／ [评分11](../../../化学真题逐题索引/pages/w23_21/ms11.png)

**题面**　(i) State which compound decomposes first when barytocalcite is heated. Explain your answer. … [1]

**MS**

~~~text
2(b)(i) CaCO3 AND thermal stability of carbonates increases down the group 〔1〕
~~~

### 9701/21 O/N 2023 Q2(b)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w23_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w23_21/qp07.png) ／ [评分11](../../../化学真题逐题索引/pages/w23_21/ms11.png)

**题面**　(ii) Construct an equation for the complete thermal decomposition of barytocalcite. The formula of barytocalcite is BaCa(CO₃)₂. BaCa(CO₃)₂ … [1]

**MS**

~~~text
2(b)(ii) BaCa(CO3)2 → BaO + CaO + 2CO2 〔1〕
~~~

### 9701/22 O/N 2023 Q2(f)(i)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w23_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/w23_22/qp04.png) ／ [题面06](../../../化学真题逐题索引/pages/w23_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/w23_22/ms06.png)

**题面**　(i) Identify a base that the student could use. … [1]

**MS**

~~~text
2(f)(i) magnesium hydroxide / Mg(OH)2 〔1〕
~~~

### 9701/22 O/N 2023 Q2(f)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w23_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/w23_22/qp04.png) ／ [题面06](../../../化学真题逐题索引/pages/w23_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/w23_22/ms06.png)

**题面**　(ii) The student evaporates the water to obtain magnesium nitrate solid. When this solid is heated it decomposes. Write an equation for the decomposition of magnesium nitrate. … [1]

**MS**

~~~text
2(f)(ii) Mg(NO3)2 → MgO + 2NO2 + ½O2 〔1〕
~~~

### 9701/22 O/N 2023 Q2(f)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w23_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/w23_22/qp04.png) ／ [题面06](../../../化学真题逐题索引/pages/w23_22/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/w23_22/ms06.png)

**题面**　(iii) State how the thermal stability of Group 2 nitrates changes down the group. … [1]

**MS**

~~~text
2(f)(iii) increases 〔1〕
~~~

### 9701/21 M/J 2024 Q2(c)(ii)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面04](../../../化学真题逐题索引/pages/s24_21/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s24_21/qp05.png) ／ [评分07](../../../化学真题逐题索引/pages/s24_21/ms07.png)

**题面**　(ii) Magnesium nitride reacts with an excess of water to produce ammonia and magnesium hydroxide only. Construct an equation to describe this reaction. … [1]

**MS**

~~~text
2(c)(ii) Mg3N2 + 6H2O → 3Mg(OH)2 + 2NH3 〔1〕
~~~

### 9701/22 M/J 2024 Q2(c)　[2]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s24_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/s24_22/qp04.png) ／ [题面05](../../../化学真题逐题索引/pages/s24_22/qp05.png) ／ [评分09](../../../化学真题逐题索引/pages/s24_22/ms09.png)

**题面**　(c) Z is a salt that contains a Period 4 element from Group 2. When Z is heated brown gas forms. Identify the formula of Z and use it to write an equation for the reaction. … [2]

**MS**

~~~text
2(c) Ca(NO3)2 → CaO + 2NO2 + ½O2 〔2〕
M1 correct formula for calcium nitrate: Ca(NO3)2
M2 correct balanced equation
~~~

### 9701/23 M/J 2024 Q1(d)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/s24_23.txt) ／ [题面03](../../../化学真题逐题索引/pages/s24_23/qp03.png) ／ [评分06](../../../化学真题逐题索引/pages/s24_23/ms06.png)

**题面**　(ii) Calcium oxide can be made from calcium carbonate in a single-step reaction. Identify the type of reaction that occurs. … [1]

**MS**

~~~text
1(d)(ii) thermal decomposition 〔1〕
~~~

### 9701/21 O/N 2024 Q3(b)(i)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w24_21/qp08.png) ／ [评分08](../../../化学真题逐题索引/pages/w24_21/ms08.png)

**题面**　(i) Write an equation for the reaction of magnesium carbonate with dilute HCl(aq). … [1]

**MS**

~~~text
3(b)(i) MgCO3 + 2HCl → MgCl2 + CO2 + H2O 〔1〕
~~~

### 9701/21 O/N 2024 Q3(b)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w24_21/qp08.png) ／ [评分08](../../../化学真题逐题索引/pages/w24_21/ms08.png)

**题面**　(ii) Describe the thermal stability of the carbonates down Group 2. … [1]

**MS**

~~~text
3(b)(ii) thermal stability increases down the group 〔1〕
~~~

### 9701/22 O/N 2024 Q3(a)(iv)　[1]　10.1.2

[整卷](../../../化学真题逐题索引/papers/w24_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/w24_22/qp07.png) ／ [评分08](../../../化学真题逐题索引/pages/w24_22/ms08.png)

**题面**　(iv) Nitric acid reacts with basic oxides to form nitrates. Write an equation for the reaction of nitric acid with calcium oxide. … [1]

**MS**

~~~text
3(a)(iv) 2HNO3 + CaO → Ca(NO3)2 + H2O 〔1〕
~~~

### 9701/22 O/N 2024 Q3(a)(v)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w24_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/w24_22/qp07.png) ／ [评分08](../../../化学真题逐题索引/pages/w24_22/ms08.png)

**题面**　(v) Describe what is seen when solid calcium nitrate is heated strongly. … [1]

**MS**

~~~text
3(a)(v) brown fumes given off 〔1〕
~~~

### 9701/22 F/M 2025 Q2(d)(i)　[2]　10.1.2

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/m25_22/qp07.png) ／ [评分06](../../../化学真题逐题索引/pages/m25_22/ms06.png)

**题面**　(d) (i) State what is observed when dilute hydrochloric acid is added to separate samples of barium oxide and barium carbonate. barium oxide … barium carbonate … [2]

**MS**

~~~text
2(d)(i) barium oxide (white) solid disappears / dissolves 〔2〕
barium carbonate effervescence AND (white) solid disappears / dissolves
~~~

### 9701/22 F/M 2025 Q2(d)(ii)　[1]　10.1.1

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/m25_22/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(ii) Write an equation for the reaction of strontium, Sr, with an excess of cold water. … [1]

**MS**

~~~text
2(d)(ii) Sr + 2H2O → Sr(OH)2 + H2 〔1〕
~~~

### 9701/22 F/M 2025 Q2(d)(iii)　[1]　10.1.5

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/m25_22/qp07.png) ／ [评分07](../../../化学真题逐题索引/pages/m25_22/ms07.png)

**题面**　(iii) State the variation in solubility of the Group 2 sulfates down the group. … [1]

**MS**

~~~text
2(d)(iii) decreases (down the group) 〔1〕
~~~

### 9701/21 O/N 2025 Q2(d)(i)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w25_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w25_21/qp07.png) ／ [评分09](../../../化学真题逐题索引/pages/w25_21/ms09.png)

**题面**　(i) State the trend in thermal stability of the Group 2 nitrates down the group. … [1]

**MS**

~~~text
2(d)(i) (thermal stability) increases (down the group) 〔1〕
~~~

### 9701/21 O/N 2025 Q2(d)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w25_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/w25_21/qp07.png) ／ [评分09](../../../化学真题逐题索引/pages/w25_21/ms09.png)

**题面**　(ii) Identify the other products of the thermal decomposition of Group 2 nitrates. … [1]

**MS**

~~~text
2(d)(ii) NO2 AND O2 〔1〕
~~~

### 9701/22 O/N 2025 Q2(f)(i)　[2]　10.1.2、10.1.5

[整卷](../../../化学真题逐题索引/papers/w25_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/w25_22/qp04.png) ／ [题面06](../../../化学真题逐题索引/pages/w25_22/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/w25_22/ms08.png)

**题面**　(i) Construct an equation to show the reaction of aqueous MgCl₂ with aqueous Na₂CO₃. Use state symbols in your equation. … [2]

**MS**

~~~text
2(f)(i) MgCl2(aq) + Na2CO3(aq) → MgCO3(s) + 2NaCl(aq) 〔2〕
M1 formulae in balanced equation
M2 state symbols
~~~

### 9701/22 O/N 2025 Q2(f)(ii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w25_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/w25_22/qp04.png) ／ [题面06](../../../化学真题逐题索引/pages/w25_22/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/w25_22/ms08.png)

**题面**　(ii) Identify the products of the thermal decomposition of the white precipitate. … [1]

**MS**

~~~text
2(f)(ii) MgO / magnesium oxide AND CO2 /carbon dioxide 〔1〕
~~~

### 9701/22 O/N 2025 Q2(f)(iii)　[1]　10.1.3

[整卷](../../../化学真题逐题索引/papers/w25_22.txt) ／ [题面04](../../../化学真题逐题索引/pages/w25_22/qp04.png) ／ [题面06](../../../化学真题逐题索引/pages/w25_22/qp06.png) ／ [评分08](../../../化学真题逐题索引/pages/w25_22/ms08.png)

**题面**　(iii) State the trend in thermal stability of the Group 2 carbonates down the group. … [1]

**MS**

~~~text
2(f)(iii) (thermal stability) increases (down the group) 〔1〕
~~~

## Paper 1 官方答案一览

|题号|答案|考纲小条|考法|
|---|---|---|---|
|[9701/11 M/J 2015 Q13](../../../化学真题逐题索引/pages/s15_11/qp05.png)|D|10.1.3|含镁碳酸盐热分解较易放气阻燃|
|[9701/11 M/J 2015 Q19](../../../化学真题逐题索引/pages/s15_11/qp07.png)|C|10.1.3|硝酸钙热解按等摩尔氧化钙算残重|
|[9701/11 M/J 2015 Q36](../../../化学真题逐题索引/pages/s15_11/qp13.png)|D|10.1.5|硫酸盐及氢氧化物溶解度交叉锁定锶|
|[9701/12 M/J 2015 Q12](../../../化学真题逐题索引/pages/s15_12/qp05.png)|D|10.1.3|硝酸盐热解用气体失重反推锶|
|[9701/12 M/J 2015 Q13](../../../化学真题逐题索引/pages/s15_12/qp05.png)|B|10.1.1|镁带在冷水中缓慢产生气泡|
|[9701/12 M/J 2015 Q14](../../../化学真题逐题索引/pages/s15_12/qp05.png)|C|10.1.3|碳酸镁热解留下耐火氧化镁|
|[9701/13 M/J 2015 Q18](../../../化学真题逐题索引/pages/s15_13/qp08.png)|B|10.1.3、10.1.4|类比镁推断碳酸锂热解产物|
|[9701/11 O/N 2015 Q12](../../../化学真题逐题索引/pages/w15_11/qp05.png)|A|10.1.5、10.1.3|饱和碱液比石灰水碱性弱锁定镁|
|[9701/11 O/N 2015 Q13](../../../化学真题逐题索引/pages/w15_11/qp05.png)|A|10.1.2、10.1.5|碳酸钡难溶于水但可溶于胃酸|
|[9701/11 O/N 2015 Q35](../../../化学真题逐题索引/pages/w15_11/qp12.png)|B|10.1.4、10.1.3|二族硝酸盐热解同时放氧和二氧化氮|
|[9701/12 O/N 2015 Q12](../../../化学真题逐题索引/pages/w15_12/qp05.png)|D|10.1.4、10.1.3|二族向下碳酸盐愈难热解|
|[9701/12 O/N 2015 Q35](../../../化学真题逐题索引/pages/w15_12/qp14.png)|D|10.1.5、10.1.2|钙锶盐溶解度及热稳定性方向|
|[9701/12 F/M 2016 Q18](../../../化学真题逐题索引/pages/m16_12/qp06.png)|B|10.1.2|石灰水处理含钙河水析碳酸钙|
|[9701/12 F/M 2016 Q36](../../../化学真题逐题索引/pages/m16_12/qp15.png)|D|10.1.3|硝酸钙热解氧气为原盐半摩尔|
|[9701/11 M/J 2016 Q14](../../../化学真题逐题索引/pages/s16_11/qp05.png)|A|10.1.5、10.1.1|氢氧化物溶解度与冷水反应区分钡镁|
|[9701/11 M/J 2016 Q16](../../../化学真题逐题索引/pages/s16_11/qp06.png)|C|10.1.2|熟石灰中和土壤酸性改善生长|
|[9701/12 M/J 2016 Q14](../../../化学真题逐题索引/pages/s16_12/qp06.png)|D|10.1.3|比较等量碳酸钙与硝酸钙热解气量|
|[9701/12 M/J 2016 Q16](../../../化学真题逐题索引/pages/s16_12/qp06.png)|B|10.1.1、10.1.5|钙加稀硫酸放氢并形成白色硫酸钙|
|[9701/13 M/J 2016 Q14](../../../化学真题逐题索引/pages/s16_13/qp06.png)|B|10.1.5、10.1.2|镁钡盐逐步反应累计白色沉淀|
|[9701/13 M/J 2016 Q15](../../../化学真题逐题索引/pages/s16_13/qp06.png)|A|10.1.3|硝酸镁热解氧气与二氧化氮按质量比|
|[9701/13 M/J 2016 Q16](../../../化学真题逐题索引/pages/s16_13/qp06.png)|D|10.1.1|镁与水蒸气生成难溶氧化镁|
|[9701/11 O/N 2016 Q16](../../../化学真题逐题索引/pages/w16_11/qp07.png)|D|10.1.3|硝酸镁热解按双倍摩尔算二氧化氮质量|
|[9701/11 O/N 2016 Q18](../../../化学真题逐题索引/pages/w16_11/qp08.png)|D|10.1.3、10.1.5|钡比钙氢氧化物易溶且碳酸盐耐热|
|[9701/12 O/N 2016 Q17](../../../化学真题逐题索引/pages/w16_12/qp08.png)|C|10.1.3|硝酸镁热解配平两种气体|
|[9701/12 O/N 2016 Q35](../../../化学真题逐题索引/pages/w16_12/qp14.png)|B|10.1.3|等质量镁钡碳酸盐热解比较失重|
|[9701/12 F/M 2017 Q14](../../../化学真题逐题索引/pages/m17_12/qp06.png)|A|10.1.1、10.1.4|钡半径大易失电子与水反应更快|
|[9701/12 F/M 2017 Q18](../../../化学真题逐题索引/pages/m17_12/qp08.png)|D|10.1.3|由热稳定性与产气辨认硝酸镁|
|[9701/11 M/J 2017 Q14](../../../化学真题逐题索引/pages/s17_11/qp06.png)|A|10.1.5、10.1.2|氧化钡与水反应更易滤液碱性更强|
|[9701/11 M/J 2017 Q15](../../../化学真题逐题索引/pages/s17_11/qp06.png)|C|10.1.2、10.1.3|加热后加酸检验有无碳酸镁剩余|
|[9701/12 M/J 2017 Q14](../../../化学真题逐题索引/pages/s17_12/qp06.png)|C|10.1.5、10.1.4|镁至钡硫酸盐溶解度减小|
|[9701/12 M/J 2017 Q15](../../../化学真题逐题索引/pages/s17_12/qp07.png)|D|10.1.2|氧化钙加水滤液通二氧化碳析白沉淀|
|[9701/13 M/J 2017 Q14](../../../化学真题逐题索引/pages/s17_13/qp06.png)|B|10.1.2|碳酸钙难溶可煅烧加水制熟石灰|
|[9701/13 M/J 2017 Q15](../../../化学真题逐题索引/pages/s17_13/qp07.png)|D|10.1.1、10.1.4|锶比钙与冷水反应更剧烈|
|[9701/13 M/J 2017 Q35](../../../化学真题逐题索引/pages/s17_13/qp14.png)|A|10.1.3|水合硝酸镁加热同时观察水滴和棕气|
|[9701/11 O/N 2017 Q14](../../../化学真题逐题索引/pages/w17_11/qp06.png)|B|10.1.2|用氢氧化钙降低土壤酸度|
|[9701/11 O/N 2017 Q15](../../../化学真题逐题索引/pages/w17_11/qp06.png)|C|10.1.5、10.1.2|白云石遇硫酸析硫酸钙镁盐可溶|
|[9701/11 O/N 2017 Q35](../../../化学真题逐题索引/pages/w17_11/qp13.png)|B|10.1.4、10.1.3、10.1.5|钡比钙活泼且氢氧化物更易溶|
|[9701/12 O/N 2017 Q14](../../../化学真题逐题索引/pages/w17_12/qp06.png)|C|10.1.3、10.1.4|类推硝酸镭分解成氧化物及两种气体|
|[9701/12 O/N 2017 Q19](../../../化学真题逐题索引/pages/w17_12/qp07.png)|C|10.1.3|镁钙硝酸盐热解放氧使木条复燃|
|[9701/12 O/N 2017 Q35](../../../化学真题逐题索引/pages/w17_12/qp12.png)|A|10.1.4、10.1.5|二族向下电离能下降氢氧化物更易溶|
|[9701/12 F/M 2018 Q5](../../../化学真题逐题索引/pages/m18_12/qp02.png)|C|10.1.3|硝酸钙热解残留等摩尔氧化钙|
|[9701/12 F/M 2018 Q15](../../../化学真题逐题索引/pages/m18_12/qp05.png)|B|10.1.5|镁锶混合先沉氢氧化镁和硫酸锶|
|[9701/11 M/J 2018 Q18](../../../化学真题逐题索引/pages/s18_11/qp06.png)|D|10.1.3|硝酸盐热解由失重推金属为锶|
|[9701/11 M/J 2018 Q19](../../../化学真题逐题索引/pages/s18_11/qp06.png)|D|10.1.1、10.1.2|钡遇水迅速放气氧化钡入水强碱性|
|[9701/12 M/J 2018 Q16](../../../化学真题逐题索引/pages/s18_12/qp06.png)|D|10.1.5、10.1.4|镁至钡硫酸盐溶解度递减|
|[9701/12 M/J 2018 Q36](../../../化学真题逐题索引/pages/s18_12/qp11.png)|B|10.1.5、10.1.2|氧化钡遇硫酸铵放氨并析硫酸钡|
|[9701/13 M/J 2018 Q14](../../../化学真题逐题索引/pages/s18_13/qp06.png)|C|10.1.5|矿石加硫酸过滤分离硫酸钡和镁盐|
|[9701/13 M/J 2018 Q32](../../../化学真题逐题索引/pages/s18_13/qp12.png)|A|10.1.4、10.1.3、10.1.5|钙镁比较还原性碳酸盐及氢氧化物|
|[9701/11 O/N 2018 Q15](../../../化学真题逐题索引/pages/w18_11/qp06.png)|B|10.1.3|硝酸钙热解棕气与助燃氧共存|
|[9701/11 O/N 2018 Q35](../../../化学真题逐题索引/pages/w18_11/qp14.png)|A|10.1.5、10.1.1、10.1.2、10.1.3|多路线制硫酸钡均需过滤洗涤干燥|
|[9701/11 O/N 2018 Q36](../../../化学真题逐题索引/pages/w18_11/qp14.png)|A|10.1.4、10.1.5|镁至钡半径屏蔽及氢氧化物溶解度增加|
|[9701/12 O/N 2018 Q14](../../../化学真题逐题索引/pages/w18_12/qp06.png)|B|10.1.3|二族硝酸盐热解定量反推钙|
|[9701/12 O/N 2018 Q15](../../../化学真题逐题索引/pages/w18_12/qp06.png)|B|10.1.4、10.1.1|镁较钡电离能高与水反应慢|
|[9701/12 O/N 2018 Q36](../../../化学真题逐题索引/pages/w18_12/qp13.png)|B|10.1.2、10.1.5|氢氧化钙溶液呈碱性能提高土壤酸碱值|
|[9701/12 F/M 2019 Q14](../../../化学真题逐题索引/pages/m19_12/qp06.png)|A|10.1.5、10.1.1|金属与水后加入硫酸沉淀辨钡|
|[9701/12 F/M 2019 Q15](../../../化学真题逐题索引/pages/m19_12/qp06.png)|A|10.1.3|硝酸钙热解按半量氧气换算体积|
|[9701/12 F/M 2019 Q16](../../../化学真题逐题索引/pages/m19_12/qp07.png)|B|10.1.4、10.1.1、10.1.5|根据活性和氢氧化物溶解度排钡锶钙|
|[9701/11 M/J 2019 Q14](../../../化学真题逐题索引/pages/s19_11/qp06.png)|A|10.1.1、10.1.5|钡与冷水迅速放氢提高溶液碱性|
|[9701/11 M/J 2019 Q15](../../../化学真题逐题索引/pages/s19_11/qp06.png)|B|10.1.5、10.1.2|镁钡盐分步加试剂数三份白色沉淀|
|[9701/11 M/J 2019 Q36](../../../化学真题逐题索引/pages/s19_11/qp13.png)|A|10.1.3|镁碳酸盐硝酸盐混热放出三种气体|
|[9701/12 M/J 2019 Q15](../../../化学真题逐题索引/pages/s19_12/qp06.png)|D|10.1.5|镁盐加氨碳酸盐或钡盐判白沉淀|
|[9701/12 M/J 2019 Q16](../../../化学真题逐题索引/pages/s19_12/qp06.png)|D|10.1.3、10.1.5|由白盐溶解性及受热行为辨硝酸钡|
|[9701/12 M/J 2019 Q35](../../../化学真题逐题索引/pages/s19_12/qp13.png)|D|10.1.3|硝酸钙热解同时给两种气态产物|
|[9701/13 M/J 2019 Q14](../../../化学真题逐题索引/pages/s19_13/qp08.png)|C|10.1.5、10.1.2|碳酸钡镁加酸放气后加碱只沉镁|
|[9701/13 M/J 2019 Q15](../../../化学真题逐题索引/pages/s19_13/qp08.png)|B|10.1.2|河水碳酸根加石灰水生成碳酸钙|
|[9701/11 O/N 2019 Q14](../../../化学真题逐题索引/pages/w19_11/qp06.png)|B|10.1.3|五克硝酸盐热解按气体失重推钙|
|[9701/11 O/N 2019 Q15](../../../化学真题逐题索引/pages/w19_11/qp06.png)|B|10.1.5|加硫酸根多沉钡加氢氧根多沉镁|
|[9701/12 O/N 2019 Q13](../../../化学真题逐题索引/pages/w19_12/qp06.png)|A|10.1.2、10.1.3|镁至钡碳酸盐遇稀硝酸都冒泡|
|[9701/12 O/N 2019 Q14](../../../化学真题逐题索引/pages/w19_12/qp07.png)|C|10.1.5、10.1.2|饱和钙钡碱液沉淀和碳酸钡鉴别|
|[9701/12 F/M 2020 Q13](../../../化学真题逐题索引/pages/m20_12/qp05.png)|A|10.1.2、10.1.5|碳酸钡不溶水但能溶于酸|
|[9701/12 F/M 2020 Q17](../../../化学真题逐题索引/pages/m20_12/qp06.png)|C|10.1.3|硝酸钙热解气体酸性且助燃|
|[9701/11 M/J 2020 Q14](../../../化学真题逐题索引/pages/s20_11/qp05.png)|A|10.1.5、10.1.2|氧化钡与水反应更快滤液比镁碱性强|
|[9701/11 M/J 2020 Q17](../../../化学真题逐题索引/pages/s20_11/qp06.png)|C|10.1.3|硝酸镁热解合计氧和二氧化氮体积|
|[9701/12 M/J 2020 Q13](../../../化学真题逐题索引/pages/s20_12/qp04.png)|D|10.1.3|硝酸镁热解按二倍摩尔计二氧化氮|
|[9701/12 M/J 2020 Q17](../../../化学真题逐题索引/pages/s20_12/qp05.png)|C|10.1.5、10.1.4|镁至钡氢氧化物溶解度逐渐增大|
|[9701/13 M/J 2020 Q14](../../../化学真题逐题索引/pages/s20_13/qp05.png)|A|10.1.4|第二族向下离子半径逐渐增大|
|[9701/13 M/J 2020 Q18](../../../化学真题逐题索引/pages/s20_13/qp06.png)|B|10.1.5、10.1.4|钙至钡氢氧化物溶解度增大|
|[9701/13 M/J 2020 Q35](../../../化学真题逐题索引/pages/s20_13/qp12.png)|A|10.1.3|硝酸锶热解棕气氧气及白色残渣|
|[9701/11 O/N 2020 Q13](../../../化学真题逐题索引/pages/w20_11/qp05.png)|B|10.1.4、10.1.2、10.1.5|由族内趋势判断原子半径和活性|
|[9701/11 O/N 2020 Q15](../../../化学真题逐题索引/pages/w20_11/qp05.png)|C|10.1.5、10.1.1|钙遇水及钡盐遇硫酸根析白固体|
|[9701/11 O/N 2020 Q18](../../../化学真题逐题索引/pages/w20_11/qp06.png)|D|10.1.3、10.1.4|镁至钡两项性质分别判断趋势|
|[9701/12 O/N 2020 Q13](../../../化学真题逐题索引/pages/w20_12/qp05.png)|B|10.1.1、10.1.5|钡焰绿色且氢氧化物强碱性|
|[9701/12 O/N 2020 Q35](../../../化学真题逐题索引/pages/w20_12/qp12.png)|A|10.1.4、10.1.5|沿族外推硫酸镭溶解度|
|[9701/12 F/M 2021 Q14](../../../化学真题逐题索引/pages/m21_12/qp06.png)|D|10.1.1、10.1.2|钡遇水剧烈冒泡溶液强碱|
|[9701/12 F/M 2021 Q15](../../../化学真题逐题索引/pages/m21_12/qp06.png)|B|10.1.3、10.1.5|强热白盐按分解产物辨盐|
|[9701/11 M/J 2021 Q14](../../../化学真题逐题索引/pages/s21_11/qp06.png)|A|10.1.5、10.1.2|混合氧化物硫酸盐比较溶解性|
|[9701/11 M/J 2021 Q15](../../../化学真题逐题索引/pages/s21_11/qp06.png)|A|10.1.3|镁盐热分解排除一氧化碳|
|[9701/11 M/J 2021 Q36](../../../化学真题逐题索引/pages/s21_11/qp14.png)|A|10.1.4、10.1.3、10.1.5|比较镁钡还原性与碳酸盐热稳定性|
|[9701/12 M/J 2021 Q14](../../../化学真题逐题索引/pages/s21_12/qp05.png)|C|10.1.2|用氢氧化钙中和酸性土壤|
|[9701/12 M/J 2021 Q15](../../../化学真题逐题索引/pages/s21_12/qp06.png)|D|10.1.3|加热硝酸镁得棕气及氧气|
|[9701/12 M/J 2021 Q36](../../../化学真题逐题索引/pages/s21_12/qp15.png)|A|10.1.5、10.1.1、10.1.2、10.1.3|二族盐制备路线核对沉淀与杂质|
|[9701/13 M/J 2021 Q17](../../../化学真题逐题索引/pages/s21_13/qp06.png)|C|10.1.2、10.1.5|镁钡化合物溶解性与用途配对|
|[9701/13 M/J 2021 Q18](../../../化学真题逐题索引/pages/s21_13/qp07.png)|B|10.1.1、10.1.5|金属或碳酸盐遇酸由现象辨固体|
|[9701/11 O/N 2021 Q14](../../../化学真题逐题索引/pages/w21_11/qp05.png)|C|10.1.5|二族盐及氢氧化物按溶解度筛选|
|[9701/11 O/N 2021 Q36](../../../化学真题逐题索引/pages/w21_11/qp13.png)|C|10.1.2、10.1.3|硝酸钙热解得氧化钙遇水反应|
|[9701/12 O/N 2021 Q13](../../../化学真题逐题索引/pages/w21_12/qp06.png)|B|10.1.5、10.1.3|二族硝酸盐向下热稳定性增加|
|[9701/12 F/M 2022 Q20](../../../化学真题逐题索引/pages/m22_12/qp10.png)|B|10.1.3|等质量二族盐热解比较每克产气量|
|[9701/12 F/M 2022 Q21](../../../化学真题逐题索引/pages/m22_12/qp10.png)|D|10.1.3、10.1.5|比较二族盐与氢氧化物溶解趋势|
|[9701/11 M/J 2022 Q20](../../../化学真题逐题索引/pages/s22_11/qp07.png)|C|10.1.5|利用硫酸钡难溶分离混合碳酸盐|
|[9701/11 M/J 2022 Q21](../../../化学真题逐题索引/pages/s22_11/qp08.png)|B|10.1.3|硝酸镁热解氧气助燃棕气显酸|
|[9701/12 M/J 2022 Q20](../../../化学真题逐题索引/pages/s22_12/qp08.png)|B|10.1.2|碳酸钙用途联系溶解性与反应|
|[9701/12 M/J 2022 Q21](../../../化学真题逐题索引/pages/s22_12/qp08.png)|D|10.1.5、10.1.2|碳酸盐加硫酸考虑难溶覆盖层|
|[9701/13 M/J 2022 Q20](../../../化学真题逐题索引/pages/s22_13/qp08.png)|B|10.1.5|氯化镁加碱析白色氢氧化物|
|[9701/13 M/J 2022 Q21](../../../化学真题逐题索引/pages/s22_13/qp08.png)|B|10.1.3|硝酸盐热分解质量损失反推钙盐|
|[9701/11 O/N 2022 Q19](../../../化学真题逐题索引/pages/w22_11/qp07.png)|A|10.1.5、10.1.2|氧化钡入水所得溶液碱性最强|
|[9701/11 O/N 2022 Q20](../../../化学真题逐题索引/pages/w22_11/qp07.png)|D|10.1.3、10.1.5|热分解温度与溶解度沿族分别比较|
|[9701/12 O/N 2022 Q19](../../../化学真题逐题索引/pages/w22_12/qp09.png)|B|10.1.3|比较二族硝酸盐热分解温度|
|[9701/12 O/N 2022 Q20](../../../化学真题逐题索引/pages/w22_12/qp10.png)|A|10.1.5|四管沉淀量兼顾限量与摩尔质量|
|[9701/12 F/M 2023 Q21](../../../化学真题逐题索引/pages/m23_12/qp08.png)|B|10.1.3|硝酸钙热分解合计氧和二氧化氮|
|[9701/12 F/M 2023 Q23](../../../化学真题逐题索引/pages/m23_12/qp09.png)|D|10.1.5、10.1.4|镁至钡硫酸盐溶解度逐渐降低|
|[9701/11 M/J 2023 Q16](../../../化学真题逐题索引/pages/s23_11/qp07.png)|D|10.1.3|比较热分解失重率选硝酸镁|
|[9701/11 M/J 2023 Q23](../../../化学真题逐题索引/pages/s23_11/qp09.png)|B|10.1.5|硫酸根先沉锶氢氧根先沉镁|
|[9701/12 M/J 2023 Q20](../../../化学真题逐题索引/pages/s23_12/qp07.png)|A|10.1.4、10.1.3|钡较活泼且碳酸钡较稳定|
|[9701/12 M/J 2023 Q21](../../../化学真题逐题索引/pages/s23_12/qp08.png)|B|10.1.5|二族离子由相对沉淀量反推溶解性|
|[9701/13 M/J 2023 Q23](../../../化学真题逐题索引/pages/s23_13/qp09.png)|C|10.1.5|等体积饱和二族盐液按溶解度比较|
|[9701/11 O/N 2023 Q19](../../../化学真题逐题索引/pages/w23_11/qp08.png)|D|10.1.1、10.1.4|钙锶与水反应比较剧烈程度|
|[9701/11 O/N 2023 Q20](../../../化学真题逐题索引/pages/w23_11/qp08.png)|A|10.1.5|二族化合物由溶解与受热现象推断|
|[9701/11 O/N 2023 Q21](../../../化学真题逐题索引/pages/w23_11/qp09.png)|B|10.1.3|硝酸盐受热定量由失重反推钙|
|[9701/12 O/N 2023 Q21](../../../化学真题逐题索引/pages/w23_12/qp08.png)|B|10.1.1|镁条与冷水反应极缓慢|
|[9701/12 O/N 2023 Q22](../../../化学真题逐题索引/pages/w23_12/qp09.png)|A|10.1.4、10.1.3、10.1.5|二族化合物热稳定与溶解度配对|
|[9701/12 O/N 2023 Q23](../../../化学真题逐题索引/pages/w23_12/qp09.png)|C|10.1.3|混合物受热产物反推镁钙硝酸盐|
|[9701/12 F/M 2024 Q19](../../../化学真题逐题索引/pages/m24_12/qp08.png)|D|10.1.1、10.1.5|镁钙与硫酸反应考虑硫酸钙覆盖|
|[9701/12 F/M 2024 Q20](../../../化学真题逐题索引/pages/m24_12/qp08.png)|B|10.1.2|白云石双碳酸盐分解与酸反应计量|
|[9701/12 F/M 2024 Q22](../../../化学真题逐题索引/pages/m24_12/qp09.png)|C|10.1.3|钙锶硝酸盐按焰色及受热性质辨别|
|[9701/11 M/J 2024 Q19](../../../化学真题逐题索引/pages/s24_11/qp08.png)|B|10.1.4、10.1.3、10.1.5|按二族溶解度趋势分配数值|
|[9701/11 M/J 2024 Q20](../../../化学真题逐题索引/pages/s24_11/qp08.png)|C|10.1.3|硝酸盐分解合计各气体体积|
|[9701/12 M/J 2024 Q17](../../../化学真题逐题索引/pages/s24_12/qp06.png)|B|10.1.3|钙盐混合物热解统计不同产物去重|
|[9701/12 M/J 2024 Q18](../../../化学真题逐题索引/pages/s24_12/qp07.png)|C|10.1.5、10.1.2|氧化钡与水形成强碱溶液|
|[9701/13 M/J 2024 Q19](../../../化学真题逐题索引/pages/s24_13/qp09.png)|C|10.1.3|一摩尔硝酸钙分解产两点五摩尔气|
|[9701/13 M/J 2024 Q20](../../../化学真题逐题索引/pages/s24_13/qp09.png)|D|10.1.1|热镁与水蒸气生成难溶白色氧化物|
|[9701/11 O/N 2024 Q19](../../../化学真题逐题索引/pages/w24_11/qp08.png)|C|10.1.5|钡镁氢氧化物由溶解性区别|
|[9701/11 O/N 2024 Q20](../../../化学真题逐题索引/pages/w24_11/qp09.png)|B|10.1.3|由受热产物及电荷配平选硝酸钙|
|[9701/12 O/N 2024 Q20](../../../化学真题逐题索引/pages/w24_12/qp07.png)|B|10.1.3、10.1.5|按周期及硝酸盐热解系数锁定金属|
|[9701/12 O/N 2024 Q21](../../../化学真题逐题索引/pages/w24_12/qp07.png)|C|10.1.5、10.1.1、10.1.2、10.1.3|镁钡碳酸盐比较热分解难易|
|[9701/12 F/M 2025 Q18](../../../化学真题逐题索引/pages/m25_12/qp07.png)|C|10.1.5|二族反应路线由产物比较族内趋势|
|[9701/11 M/J 2025 Q21](../../../化学真题逐题索引/pages/s25_11/qp09.png)|A|10.1.3、10.1.4|按二族规律外推硝酸镭热分解|
|[9701/11 M/J 2025 Q23](../../../化学真题逐题索引/pages/s25_11/qp10.png)|D|10.1.3|双碳酸盐矿物按二族组成比较|
|[9701/12 M/J 2025 Q19](../../../化学真题逐题索引/pages/s25_12/qp08.png)|D|10.1.4、10.1.3、10.1.5|锶比镁易失电子还原性强|
|[9701/12 M/J 2025 Q23](../../../化学真题逐题索引/pages/s25_12/qp09.png)|B|10.1.3|等质量二族化合物比较每克产气量|
|[9701/13 M/J 2025 Q18](../../../化学真题逐题索引/pages/s25_13/qp09.png)|D|10.1.2|钡锶及其氧化物与水比较产物|
|[9701/13 M/J 2025 Q24](../../../化学真题逐题索引/pages/s25_13/qp11.png)|C|10.1.4、10.1.1、10.1.3、10.1.5|族内趋势定位锶再求硝酸锶式量|
|[9701/14 M/J 2025 Q19](../../../化学真题逐题索引/pages/s25_14/qp08.png)|A|10.1.1、10.1.5|钡遇水放氢且氢氧化物强碱|
|[9701/14 M/J 2025 Q22](../../../化学真题逐题索引/pages/s25_14/qp09.png)|B|10.1.2、10.1.1、10.1.3|钙经两步反应生成氢氧化钙|
|[9701/11 O/N 2025 Q19](../../../化学真题逐题索引/pages/w25_11/qp07.png)|D|10.1.4|外推镭与水反应比钡更快|
|[9701/11 O/N 2025 Q20](../../../化学真题逐题索引/pages/w25_11/qp07.png)|B|10.1.3|等质量四盐热解硝酸钙产气最多|
|[9701/12 O/N 2025 Q19](../../../化学真题逐题索引/pages/w25_12/qp07.png)|C|10.1.3|硝酸镁热解产氧化镁二氧化氮及氧|
|[9701/12 O/N 2025 Q20](../../../化学真题逐题索引/pages/w25_12/qp08.png)|B|10.1.5|白沉淀结合溶解性确定硫酸根|
|[9701/14 O/N 2025 Q19](../../../化学真题逐题索引/pages/w25_14/qp07.png)|A|10.1.3|硝酸镁热分解两摩尔放一摩尔氧|
|[9701/14 O/N 2025 Q20](../../../化学真题逐题索引/pages/w25_14/qp08.png)|B|10.1.3、10.1.4|向下比较二族两项物性增减方向|
