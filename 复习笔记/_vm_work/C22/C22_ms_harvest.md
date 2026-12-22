# 主题 22　Analytical Techniques 真题与评分点核对

## 取题范围

从 [化学真题逐题索引](../../../化学真题逐题索引/README.md) 的 questions.jsonl 全部 5934 条记录中，按 topics 包含 22.x 提取。每条记录的标识、分值、考纲小条、试卷、题面及评分页路径见 C22_questions.tsv，路径相对化学真题逐题索引。笔记中 Mar 即题库 F/M。

|口径|P1 题|P2 小问|P2 分值|
|---|---:|---:|---:|
|原始关联项|69|95|165|
|合并相同整卷，排除撤题|58|81|142|
|其中主标签 22.1|35|43|83|
|其中主标签 22.2|23|36|56|
|其中主标签 2.1|0|1|2|
|其中主标签 16.1|0|1|1|

共涉及 99 份保留卷。所有关联题均有 P1 官方答案键或 P2 本机评分内容，没有撤题，没有空白评分。s24_22/Q5 的评分内容来自题库收录的外部 14 页版 MS。

## 按考纲小条归类

人工逐题归类，取主要考法计数，跨小条的题只计一次。全部归类见 outcomes.json。

|主要考法|P1 题|P2 小问|P2 分值|
|---|---:|---:|---:|
|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|33|25|47|
|22.1.1 比较 预测或说明两张谱的差异，监测反应|1|19|37|
|22.2.1 m/e、同位素组合与带电离子|4|1|1|
|22.2.2 由丰度求 Ar，或由 Ar 反求丰度|10|9|15|
|22.2.3 由 molecular ion 定 Mr 与分子式|0|5|5|
|22.2.4 写 fragment ion，推结构|1|6|12|
|22.2.5 [M+1]⁺ 与碳原子数|7|10|17|
|22.2.6 [M+2]⁺ 与 Cl、Br|2|6|8|

## P1 跨年重考

题面文字相似度高于 0.85 的共 3 组、6 题。答案字母不同的是选项次序或所求量有变化。

|题号与官方答案|考法|
|---|---|
|9701/12 M/J 2018 Q30 C；9701/12 F/M 2023 Q38 C|羰基强峰无羟基宽峰识别丙酮|
|9701/12 O/N 2018 Q30 C；9701/11 O/N 2023 Q39 C|强羟基宽峰无羰基峰辨认甘油|
|9701/12 M/J 2019 Q2 B；9701/12 O/N 2023 Q40 B|氧三同位素组成双原子峰重合后五种|

## 跨考点题目

|id|topics|对应讲解|
|---|---|---|
|s15_21/Q1(b)(ii)|22.2、2.1|22.2.2 由丰度求 Ar，或由 Ar 反求丰度|
|m18_12/Q30|22.1、13.4、16.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s18_11/Q30|22.1、16.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s18_12/Q30|22.1、17.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s18_13/Q30|22.1、14.2|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|w18_11/Q30|22.1、16.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|w18_22/Q1(d)(ii)|2.1、22.2|22.2.2 由丰度求 Ar，或由 Ar 反求丰度|
|s19_13/Q40|22.1、13.4、18.2|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|w19_12/Q30|22.1、2.3|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s20_12/Q38|22.1、17.1、19.2|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|m21_12/Q30|22.1、14.2|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s21_11/Q26|22.1、2.3|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s22_11/Q40|22.1、22.2|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|w22_12/Q40|22.1、17.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s23_12/Q40|22.2、2.1|22.2.2 由丰度求 Ar，或由 Ar 反求丰度|
|w23_11/Q40|22.2、17.1|22.2.5 [M+1]⁺ 与碳原子数|
|m24_22/Q4(c)(ii)|22.1、18.2|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s24_12/Q40|22.1、16.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s24_21/Q6(c)(i)|22.2、2.3|22.2.5 [M+1]⁺ 与碳原子数|
|s24_22/Q5(b)(ii)|16.1、17.1、22.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|w24_21/Q4(f)(ii)|22.1、19.2|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|w24_22/Q4(e)(i)|22.1、22.2、18.1|22.1.1 读谱 由图谱或吸收值认键、官能团、化合物|
|s25_14/Q40|22.2、2.1|22.2.1 m/e、同位素组合与带电离子|
|w25_12/Q40|22.1、14.2|22.1.1 比较 预测或说明两张谱的差异，监测反应|

## 资料与评分注意事项

- 2025–2027 考纲 p. 38 与 Data section p. 90。Coursebook 第 3 章印刷页 41–46、第 18 章印刷页 360–361。SME_Chem_Notes/22-analytical-techniques 下 5 份讲义。图版位置见 extract_c22.py。
- “22.1.1 读谱”指已给谱图或吸收值，“22.1.1 比较”指预测差异或监测反应。
- 正文另引标签不在 22 的 Ar 反求题（s22_21/Q1(e)(ii)、m17_22/Q1(c)(iii)、w19_22/Q1(b)(i)、s25_22/Q2(a)(ii)），不在本表计数内。
- s22_12/Q40 题库标签为 22.1，实际考 m/e = 43 的 fragment，本表归入 22.2.4。w20_12/Q30 选项 C 是 CH3CO2CH3，题库备注误写为丙酮。
- P1 只有选项为官方答案，正文的排除理由、中间计算与干扰项来源为讲解。
- P2 绿色框是合并给分点后的英文作答示范。以下 MS 文字来自题库，表格分栏、上下标、下划线及分值以链接的评分原页为准。s24_22/Q5 的四个小问来自外部 14 页版 MS。
- 历年数据表的数字略有不同（C–H 上限 2950 或 3100，hydroxy O–H 上限 3600 或 3650，旧版 C=O 写 1680–1730），正文以 2025–2027 考纲 p. 90 为准。
- 校正见正文四个 CORRECTED 框：Coursebook p. 361 羧酸 O–H 范围；Coursebook 与 SME 纵轴标 absorbance；两者称最高 m/e 为 M+；SME 把失去的中性分子写成峰。

## Paper 2 分题核对

### 9701/21 M/J 2015 Q1(b)(ii)　[2]　22.2.2

[整卷](../../../化学真题逐题索引/papers/s15_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s15_21/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/s15_21/qp03.png) ／ [评分02](../../../化学真题逐题索引/pages/s15_21/ms02.png)

**题面**　(ii) Use the data in the mass spectrum to calculate the relative atomic mass, Ar, of X. Give your answer to two decimal places and suggest the identity of X. Ar of X … identity of X … [2]

**MS**

~~~text
(ii) [1]
100
= 79.04 (2 d.p.) AND Se [1] [2]
~~~

### 9701/21 M/J 2016 Q5(b)(ii)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s16_21.txt) ／ [题面10](../../../化学真题逐题索引/pages/s16_21/qp10.png) ／ [评分06](../../../化学真题逐题索引/pages/s16_21/ms06.png)

**题面**　(ii) Describe and explain the main difference between the infra-red spectrum of W and that of propanoic acid. … [2]

**MS**

~~~text
(ii) disappearance of peak/dip/trough/absorption at 1680–1730 [1]
due to (loss of) C=O [1]
OR [2]
peak at 3200–3650 [1]
due to (alcohol) O—H (formation) [1]
~~~

### 9701/22 M/J 2016 Q4(c)　[3]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s16_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/s16_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/s16_22/qp09.png) ／ [评分05](../../../化学真题逐题索引/pages/s16_22/ms05.png)

**题面**　(c) The infra-red spectra of one of the esters and of another isomer, X, are shown. X decolourises bromine water and is not an ester or an acid. infra-red spectrum of the ester 100 transmittance 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ infra-red spectrum of X 100 transmittance 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Explain the differences between these two spectra, with particular reference to the peaks with wavenumbers above 1500 cm⁻¹. … [3]

**MS**

~~~text
(c) Peak at 1710–1750 (for ester) due to C(=)O [1]
Peak at 1500–1680 (for X) due to C(=)C/alkene [1]
Peak at 3200–3650 (for X) due to (alcohol) O(–)H [1] [3]
[Total 9]
~~~

### 9701/23 M/J 2016 Q4(c)(i)　[3]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s16_23.txt) ／ [题面08](../../../化学真题逐题索引/pages/s16_23/qp08.png) ／ [评分04](../../../化学真题逐题索引/pages/s16_23/ms04.png)

**题面**　(i) Explain the main features of this spectrum, with reference to the peaks with wavenumbers greater than 1500 cm⁻¹. … [3]

**MS**

~~~text
(c) (i) absorption at 1670–1740 C (=) O [1] [3]
absorption at 2850–3000 C (-) H [1]
absorption at 3200–3650 O (-) H [1]
~~~

### 9701/23 M/J 2016 Q4(c)(ii)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s16_23.txt) ／ [题面08](../../../化学真题逐题索引/pages/s16_23/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/s16_23/qp09.png) ／ [评分05](../../../化学真题逐题索引/pages/s16_23/ms05.png)

**题面**　(ii) State and explain how the infra-red spectrum for diacetyl would differ from the infra-red spectrum for acetoin. … [2]

**MS**

~~~text
(ii) no absorption at 3200–3650 [1] [2]
O-H disappears/no O-H bond in diacetyl [1]
~~~

### 9701/22 F/M 2017 Q3(d)(ii)　[4]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/m17_22.txt) ／ [题面14](../../../化学真题逐题索引/pages/m17_22/qp14.png) ／ [题面15](../../../化学真题逐题索引/pages/m17_22/qp15.png) ／ [评分05](../../../化学真题逐题索引/pages/m17_22/ms05.png)

**题面**　(ii) A student analysed CH₃(CH₂)₃CO₂H, methanol and V using infra-red spectroscopy. The spectra were returned to the student without labels. Identify which of the infra-red spectra, X, Y or Z, corresponds to V. compound CH₃(CH₂)₃CO₂H methanol V spectrum Explain your answer with reference to relevant features of the three spectra in the region above 1500 cm⁻¹. … [4] infra-red spectrum X 100 transmittance 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ infra-red spectrum Y 100 transmittance 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ infra-red spectrum Z 100 transmittance 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹

**MS**

~~~text
3(d)(ii) (compound V is) spectrum X 1
spectra X and Z show a C=O (stretch) at 1730 (cm⁻¹) 1
spectra Y and Z show O–H (stretches) above 2500 (cm⁻¹) 1
V has a C=O (bond) and no O–H (bond) 1
~~~

### 9701/22 M/J 2017 Q4(d)(i)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s17_22.txt) ／ [题面11](../../../化学真题逐题索引/pages/s17_22/qp11.png) ／ [评分08](../../../化学真题逐题索引/pages/s17_22/ms08.png)

**题面**　(i) Identify the bonds responsible for the principal peaks above 1500 cm⁻¹ in each spectrum. spectrum of H … spectrum of I … [2]

**MS**

~~~text
4(d)(i) H C=O (group/bond) AND O–H (group/bond) 〔1〕
I C=O (group/bond) AND C–H (group/bond) 〔1〕
~~~

### 9701/22 M/J 2017 Q4(d)(ii)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s17_22.txt) ／ [题面11](../../../化学真题逐题索引/pages/s17_22/qp11.png) ／ [评分09](../../../化学真题逐题索引/pages/s17_22/ms09.png)

**题面**　(ii) Name H and I. H … I … [2]

**MS**

~~~text
4(d)(ii) H = ethanoic acid 〔1〕
I = methyl methanoate 〔1〕
~~~

### 9701/22 F/M 2018 Q4(c)(ii)　[3]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/m18_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/m18_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/m18_22/qp11.png) ／ [评分07](../../../化学真题逐题索引/pages/m18_22/ms07.png)

**题面**　(ii) Suggest three main differences between the infra-red spectra of cyclohexene and adipic acid. In each case, identify the bond responsible and its characteristic absorption range (in wavenumbers). 1 … 2 … 3 … [3]

**MS**

~~~text
4(c)(ii) cyclohexene would have absorption at 1500–1680 (cm⁻¹) because of C=C (and adipic acid would not) max 3
cyclohexene would have absorption at 3000–3100 (cm⁻¹) because of =C—H/C—H in alkene (and adipic acid would not)
adipic acid would have absorption at 2500–3000 (cm⁻¹) because of O—H/CO2—H (and cyclohexene would not)
adipic acid would have absorption at 1040–1300 (cm⁻¹) because of C—O (and cyclohexene would not)
adipic acid would have absorption at 1640–1750 (cm⁻¹) because of C=O (and cyclohexene would not)
~~~

### 9701/21 O/N 2018 Q4(d)(i)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w18_21.txt) ／ [题面10](../../../化学真题逐题索引/pages/w18_21/qp10.png) ／ [题面12](../../../化学真题逐题索引/pages/w18_21/qp12.png) ／ [评分09](../../../化学真题逐题索引/pages/w18_21/ms09.png)

**题面**　(i) The infra-red spectrum of Y is shown. 100 transmittance 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ State how this spectrum differs from an infra-red spectrum of glycolic acid. Explain your answer with particular reference to the peaks within the range 1500 – 4000 cm⁻¹. … [2]

**MS**

~~~text
4(d)(i) EITHER 〔2〕
Glycolic acid would have:
M1 2500–3000 due to RCO₂−H
M2 range within 3200–3650 due to RO–H
OR
Spectrum Y would NOT have:
M1 2500–3000 due to RCO₂−H
M2 range within 3200–3650 due to RO–H
~~~

### 9701/22 O/N 2018 Q1(d)(i)　[1]　22.2.2

[整卷](../../../化学真题逐题索引/papers/w18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/w18_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/w18_22/qp03.png) ／ [评分04](../../../化学真题逐题索引/pages/w18_22/ms04.png)

**题面**　(i) Calculate the percentage abundance of gold, x, in the sample of tumbaga. x = … % [1]

**MS**

~~~text
1(d)(i) (100 – 56.36 – 25.14) = 18.5(0) 〔1〕
~~~

### 9701/22 O/N 2018 Q1(d)(ii)　[2]　22.2.2

[整卷](../../../化学真题逐题索引/papers/w18_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/w18_22/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/w18_22/qp03.png) ／ [评分04](../../../化学真题逐题索引/pages/w18_22/ms04.png)

**题面**　(ii) Calculate the relative atomic mass, Ar , of the copper present in this sample. Give your answer to two decimal places. Ar (Cu) = … [2]

**MS**

~~~text
1(d)(ii) M1 correct use of ⁶³Cu and ⁶⁵Cu and their % abundance [1] 〔2〕
M2 ÷ (56.36 + 25.14) AND answer correct to two decimal places [1]
~~~

### 9701/22 O/N 2018 Q3(c)(ii)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w18_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/w18_22/qp07.png) ／ [题面09](../../../化学真题逐题索引/pages/w18_22/qp09.png) ／ [评分07](../../../化学真题逐题索引/pages/w18_22/ms07.png)

**题面**　(ii) The conversion of CHCl₃ to carbonyl dichloride can be monitored by infra-red spectroscopy. The infra-red spectrum of carbonyl dichloride is shown. 100 transmittance 50 0 4000 3000 2000 1500 1000 700 wavenumber/cm⁻¹ On the infra-red spectrum of carbonyl dichloride identify with an X the absorption that would not be present in an infra-red spectrum of CHCl₃. Explain your answer. [2]

**MS**

~~~text
3(c)(ii) M1 X marked on peak at 1670–1740 cm⁻¹ [1] 〔2〕
M2 CHCl3 has no C=O [1]
~~~

### 9701/22 O/N 2018 Q3(c)(iii)　[1]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w18_22.txt) ／ [题面07](../../../化学真题逐题索引/pages/w18_22/qp07.png) ／ [题面09](../../../化学真题逐题索引/pages/w18_22/qp09.png) ／ [评分07](../../../化学真题逐题索引/pages/w18_22/ms07.png)

**题面**　(iii) Suggest another difference between the infra-red spectra of CHCl₃ and carbonyl dichloride. … [1]

**MS**

~~~text
3(c)(iii) (It / CHCl3 has a) peak at 2850–2950 (cm⁻¹) 〔1〕
OR
carbonyl dichloride spectrum has no peak 2850–2950 (cm⁻¹)
~~~

### 9701/22 F/M 2019 Q3(d)　[3]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/m19_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/m19_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/m19_22/qp11.png) ／ [评分08](../../../化学真题逐题索引/pages/m19_22/ms08.png)

**题面**　(d) The infra-red spectrum shown corresponds to one of P, Q or R. 100 transmittance 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Deduce which of the compounds, P, Q or R, produces this spectrum. Explain your reasoning. In your answer, identify any relevant absorptions in the infra-red spectrum and the bonds that correspond to these absorptions in the region above 1500 cm⁻¹. compound … explanation … [3]

**MS**

~~~text
3(d) M1 compound P 〔3〕
M2 (absorption at) 2250 cm⁻¹ AND C≡N (stretch)
M3 (absorption at) 3100–3700 cm⁻¹ AND O—H (stretch)
~~~

### 9701/21 O/N 2019 Q3(a)(iv)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w19_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/w19_21/qp06.png) ／ [评分06](../../../化学真题逐题索引/pages/w19_21/ms06.png)

**题面**　(iv) Identify an analytical technique that can be used to monitor the levels of CO in the atmosphere. Outline how this analytical technique may be used to monitor the levels of CO. … [2]

**MS**

~~~text
3(a)(iv) M1: infrared spectroscopy 〔2〕
M2: Compare / measure (characteristic) wavelengths
~~~

### 9701/21 O/N 2019 Q4(c)(v)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w19_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w19_21/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/w19_21/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w19_21/qp11.png) ／ [评分08](../../../化学真题逐题索引/pages/w19_21/ms08.png)

**题面**　(v) Complete the table with the bond responsible for each of the principal absorptions seen in the infra-red spectrum of Z. principal absorptions bond responsible in infra-red spectrum 3200–3600 cm⁻¹ 1630 cm⁻¹ 1050 cm⁻¹ [1]

**MS**

~~~text
4(c)(v) 〔1〕
principal absorptions in bond responsible
the infra-red spectrum
3200–3600 cm⁻¹ RO-H / O-H
1630 cm⁻¹ C=C
1050 cm⁻¹ C—O
~~~

### 9701/22 O/N 2019 Q4(e)(i)　[1]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w19_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w19_22/qp10.png) ／ [题面13](../../../化学真题逐题索引/pages/w19_22/qp13.png) ／ [评分10](../../../化学真题逐题索引/pages/w19_22/ms10.png)

**题面**　(i) The progress of reaction I can be monitored using infra-red spectroscopy. One absorption that can be used to monitor the progress of this reaction is that of C–Cl at 730 cm⁻¹. Identify another absorption that can be used to monitor the progress of this reaction. In your answer, you should refer to the specific bond and its corresponding absorption range in wavenumbers. … [1]

**MS**

~~~text
4(e)(i) 1500–1680 (cm⁻¹) AND C=C 〔1〕
~~~

### 9701/22 F/M 2020 Q3(d)(iii)　[3]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/m20_22.txt) ／ [题面09](../../../化学真题逐题索引/pages/m20_22/qp09.png) ／ [题面12](../../../化学真题逐题索引/pages/m20_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/m20_22/qp13.png) ／ [评分10](../../../化学真题逐题索引/pages/m20_22/ms10.png)

**题面**　(iii) The C–Br bond has an absorption between 500 cm⁻¹ and 600 cm⁻¹ in an infrared spectrum. The infrared spectra for both T and U have absorptions between 2850 cm⁻¹ and 2950 cm⁻¹. These correspond to C–H bonds. Identify: ●● two other absorptions that would be seen in the infrared spectra of both T and U ●● one other absorption that would only be seen in the infrared spectrum of T. For each absorption, give the range of the absorption and the bonds that correspond to these absorptions. absorption 1 present in both spectra … absorption 2 present in both spectra … absorption only present in spectrum of T … [3]

**MS**

~~~text
3(d)(iii) M1 / M2 absorptions seen in both spectra (any two): 〔3〕
(same) both show an absorption at 1680–1730 (cm⁻¹) because of C=O
(same) both show an absorption at 1040–1300 (cm⁻¹) because of C–O
(same) both show an absorption at 2500–3000 (cm⁻¹) because of RCO2–H / O–H in RCO2H / carboxyl(ic acid)
M3 absorption only seen in spectrum of T:
(different) T shows an absorption at 1500–1680 (cm⁻¹) because of C=C
(different) T shows an absorption at 3000–3100 (cm⁻¹) because of (C=)C–H
~~~

### 9701/21 M/J 2020 Q1(a)(ii)　[1]　22.2.2

[整卷](../../../化学真题逐题索引/papers/s20_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/s20_21/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s20_21/ms06.png)

**题面**　(ii) State what further information is needed to calculate the relative atomic mass of gallium. … [1]

**MS**

~~~text
1(a)(ii) the relative abundance / % abundance of (each) the isotopes. 〔1〕
~~~

### 9701/21 M/J 2020 Q6(e)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s20_21.txt) ／ [题面10](../../../化学真题逐题索引/pages/s20_21/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/s20_21/qp11.png) ／ [评分10](../../../化学真题逐题索引/pages/s20_21/ms10.png)

**题面**　(e) The infra-red spectrum of 2-methylbut-1-ene is shown. 1 0.8 0.6 relative transmittance 0.4 0.2 4000 3000 2000 1000 wavenumber/cm⁻¹ Predict two main differences that would be seen between the spectra of Y, CH₃CH₂COCH₃, and of 2-methylbut-1-ene. Give reasons for your predictions. Your answer should refer only to the region of each spectrum above 1500 cm⁻¹. … [2]

**MS**

~~~text
6(e) Predict two differences, with reasons, between spectra of Y, CH3CH2COCH3 and 2-methylbut-1-ene (shown) 〔2〕
first difference
M1 absence of peak/ absorption at 3100 (cm⁻¹) as no longer any =C–H present (in Y)
second difference
M2 peak at 1650 (cm⁻¹)moves to the left to any value / range of values between 1670 and 1740) due to disappearance of
C=C (in Y) and appearance of C=O (in Y)
OR
absence of peak at 1650 (cm⁻¹) as no longer any C=C present (in Y)
AND
appearance of peak (in Y) at (any value / range of values) between 1670-1740(cm⁻¹) due to C=O
~~~

### 9701/22 M/J 2020 Q1(b)　[2]　22.2.2

[整卷](../../../化学真题逐题索引/papers/s20_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/s20_22/qp02.png) ／ [评分06](../../../化学真题逐题索引/pages/s20_22/ms06.png)

**题面**　(b) Calculate the relative atomic mass of gallium in this sample. Give your answer to 4 significant figures. Show your working. relative atomic mass = … [2]

**MS**

~~~text
1(b) M1 60.11/100 x 69 + 39.89/100x71 〔2〕
M2 69.80
~~~

### 9701/23 M/J 2020 Q2(b)　[2]　22.2.2

[整卷](../../../化学真题逐题索引/papers/s20_23.txt) ／ [题面04](../../../化学真题逐题索引/pages/s20_23/qp04.png) ／ [评分07](../../../化学真题逐题索引/pages/s20_23/ms07.png)

**题面**　(b) A sample of copper contains two isotopes, ⁶³Cu and ⁶⁵Cu. The relative atomic mass of the copper in this sample is 63.55. Calculate the percentage abundance of each of these isotopes. Show your working. percentage abundance of ⁶³Cu = … % percentage abundance of ⁶⁵Cu = … % [2]

**MS**

~~~text
2(b) % abundance of ⁶³Cu = 72.5% 〔2〕
% abundance of ⁶⁵Cu = 27.5%
M1 correct algebraic expression AND correct calculation of x for one isotope
% ab of ⁶³Cu = x (x/100 × 63) + ((1- x)/100 × 65) = 63.55 so x =72.5
OR
% ab of ⁶⁵Cu = x (1- x)/100 × 63) + x/100 × 65) = 63.55 so x = 27.5
M2 calculation of abundance of other isotope by 100- x
~~~

### 9701/21 O/N 2020 Q3(c)(v)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w20_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w20_21/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/w20_21/qp09.png) ／ [题面11](../../../化学真题逐题索引/pages/w20_21/qp11.png) ／ [评分09](../../../化学真题逐题索引/pages/w20_21/ms09.png)

**题面**　(v) The infrared spectrum of an organic compound is shown. The organic compound is either S or 2‑hydroxybutanoic acid. 100 transmittance % 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Deduce the identity of the compound. Give two reasons for your answer. In your answer, identify any relevant absorptions above 1500 cm⁻¹ in the spectrum and the bonds that correspond to these absorptions. … [2]

**MS**

~~~text
3(c)(v) Any two of three absorption references: 〔2〕
• absorption 2200–2250 (cm⁻¹) shows presence of C≡N
• lack of absorption at 1680–1730 (cm⁻¹) shows lack of C=O
• lack of absorption at 2500–3000 (cm⁻¹) shows lack of RCO2–H / O–H in RCO2H
~~~

### 9701/22 O/N 2020 Q4(d)(i)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w20_22.txt) ／ [题面09](../../../化学真题逐题索引/pages/w20_22/qp09.png) ／ [题面12](../../../化学真题逐题索引/pages/w20_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w20_22/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/w20_22/ms11.png)

**题面**　(i) Identify the bonds responsible for the absorptions marked X and Z. X … Z … [1] Absorption Y shows that L has a C=C bond present in the R group. The student decided to treat L with hot concentrated acidified potassium manganate(VII). The products of the reaction are shown. O L hot concentrated O O OH acidified KMnO₄ + O O R M CH₃(CH₂)₄COOH

**MS**

~~~text
4(d)(i) X is C=O AND Z is C—O 〔1〕
~~~

### 9701/22 F/M 2021 Q3(c)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/m21_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/m21_22/qp08.png) ／ [题面09](../../../化学真题逐题索引/pages/m21_22/qp09.png) ／ [评分08](../../../化学真题逐题索引/pages/m21_22/ms08.png)

**题面**　(c) P and Q can be detected in the atmosphere by infrared spectroscopy. Identify two absorptions, and the bonds that correspond to these absorptions, that will appear in the infrared spectra of both P and Q. 1 … 2 … [2]

**MS**

~~~text
3(c) M1: 2150–2250 (cm⁻¹)AND C≡C 〔2〕
M2: 2200–2250 (cm⁻¹)AND C≡N
~~~

### 9701/22 M/J 2021 Q5(b)(v)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s21_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/s21_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/s21_22/qp11.png) ／ [评分12](../../../化学真题逐题索引/pages/s21_22/ms12.png)

**题面**　(v) An unlabelled sample contains either S, T or U. The sample produces the infrared spectrum shown. 100 transmittance /% 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Explain how this spectrum confirms that the unknown sample contains U. In your answer identify one relevant absorption in the infrared spectrum and the bond that corresponds to this absorption in the region above 1500 cm⁻¹. … [1]

**MS**

~~~text
5(b)(v) 2200–2250 (cm⁻¹ due to) C≡N / triple bond between C and N. 〔1〕
~~~

### 9701/21 O/N 2021 Q4(b)　[3]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w21_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w21_21/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w21_21/qp13.png) ／ [评分09](../../../化学真题逐题索引/pages/w21_21/ms09.png)

**题面**　(b) Reaction 2 needs to take place in the absence of water to prevent formation of compound C. C O OH HO If C is present in the reaction mixture of reaction 3, a different compound, compound D, will also form. Compound D has two identical functional groups. The infrared spectrum of D shows strong absorptions at 1100 cm⁻¹ and 1720 cm⁻¹, but no absorption due to O–H bonds. Use the Data Booklet to identify the functional group present in D. Explain your answer as fully as you can. … [3]

**MS**

~~~text
4(b) M1 ester 〔3〕
M2 1100 cm⁻¹ linked to C—O AND 1720 cm⁻¹ linked to C=O
M3 No COOH / carboxylic acid and No OH / alcohol in D (but present in C)
OR
COOH / carboxylic acid and OH / alcohol reacted /lost (in C to form D)
~~~

### 9701/22 O/N 2021 Q3(d)(iii)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w21_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w21_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w21_22/qp11.png) ／ [评分10](../../../化学真题逐题索引/pages/w21_22/ms10.png)

**题面**　(iii) The progress of reaction 2 can be monitored by infrared spectroscopy. The absorption caused by O–H bonds is always present because water is used as a solvent. Identify two absorptions, and the bonds responsible for these absorptions, whose appearance will change significantly during the reaction. 1 … 2 … [2]

**MS**

~~~text
3(d)(iii) M1 C—O in range 1040–1300 (cm⁻¹) 〔2〕
M2 C=O in range 1670–1740 (cm⁻¹)
~~~

### 9701/22 F/M 2022 Q4(b)(iii)　[1]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/m22_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/m22_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/m22_22/qp13.png) ／ [评分09](../../../化学真题逐题索引/pages/m22_22/ms09.png)

**题面**　(iii) Use information from Table 4.2 to suggest how the infrared spectra of M and Perspex® would differ. Explain your answer. … [1] Table 4.2 bond functional group containing the bond characteristic infrared absorption range (in wavenumbers) / cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–3100 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
4(b)(iii) Perspex® would not have absorption 1500–1680 cm⁻¹ AND Perspex® does not have C=C 〔1〕
~~~

### 9701/21 M/J 2022 Q4(d)　[3]　22.2.4

[整卷](../../../化学真题逐题索引/papers/s22_21.txt) ／ [题面10](../../../化学真题逐题索引/pages/s22_21/qp10.png) ／ [题面12](../../../化学真题逐题索引/pages/s22_21/qp12.png) ／ [评分10](../../../化学真题逐题索引/pages/s22_21/ms10.png)

**题面**　(d) Fig. 5.1 shows the mass spectrum of ketone Z, C₅H₁₀O. 100 80 60 % abundance 40 20 0 10 15 20 25 30 35 40 45 50 55 60 65 70 75 80 85 90 m/e value Fig. 5.1 Use the information in Fig. 5.1 to suggest the formulae of the fragments with m/e peaks at 29 and 57. Deduce the identity of Z. m/e = 29 … m/e = 57 … identity of Z … [3]

**MS**

~~~text
4(d) 29 C2H5+ 〔3〕
57 COCH2CH3+ OR C3H5O⁺ OR CH2COCH3+
identity of Z pentan-3-one pentan-2-one
/ CH3CH2COCH2CH3 / CH3COCH2CH2CH3
~~~

### 9701/22 M/J 2022 Q6(c)(i)　[1]　22.2.3

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s22_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s22_22/qp13.png) ／ [评分13](../../../化学真题逐题索引/pages/s22_22/ms13.png)

**题面**　(i) Deduce the molecular formula of Z. Explain your answer by referring to the molecular ion peak in Fig. 6.1 and the empirical formula of Z. [1]

**MS**

~~~text
6(c)(i) Look for some reference to 116 as the mass of the molecular ion AND mass of C(1)H(1)O(1) = 29 to conclude molecular 〔1〕
formula is C4H4O4
116 / 29 = 4 so C4H4O4
~~~

### 9701/22 M/J 2022 Q6(c)(ii)　[2]　22.2.4

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s22_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s22_22/qp13.png) ／ [评分13](../../../化学真题逐题索引/pages/s22_22/ms13.png)

**题面**　(ii) Use Fig. 6.1 to suggest the formulae of the fragments with m/e peaks at 45 and at 71. m/e 45 … m/e 71 … [2]

**MS**

~~~text
6(c)(ii) M1 m / e 45: ⁺COOH OR ⁺CHO2 〔2〕
M2 m / e 71: C3H3O2+
~~~

### 9701/22 M/J 2022 Q6(c)(iii)　[1]　22.2.3

[整卷](../../../化学真题逐题索引/papers/s22_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s22_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s22_22/qp13.png) ／ [评分14](../../../化学真题逐题索引/pages/s22_22/ms14.png)

**题面**　(iii) Suggest the structure of Z using relevant information from Table 6.1, (b) and (c). [1]

**MS**

~~~text
6(c)(iii) 〔1〕
OR
~~~

### 9701/23 M/J 2022 Q5(b)(i)　[1]　22.2.5

[整卷](../../../化学真题逐题索引/papers/s22_23.txt) ／ [题面12](../../../化学真题逐题索引/pages/s22_23/qp12.png) ／ [评分12](../../../化学真题逐题索引/pages/s22_23/ms12.png)

**题面**　(i) Deduce the number of carbon atoms present in a molecule of Z using Fig. 5.1. Show your working. … [1]

**MS**

~~~text
5(b)(i) 100 × 2.2 / 1.1 × 100 = 2 〔1〕
~~~

### 9701/23 M/J 2022 Q5(b)(ii)　[1]　22.2.6

[整卷](../../../化学真题逐题索引/papers/s22_23.txt) ／ [题面12](../../../化学真题逐题索引/pages/s22_23/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s22_23/qp13.png) ／ [评分12](../../../化学真题逐题索引/pages/s22_23/ms12.png)

**题面**　(ii) Deduce which halogen is present in Z using Fig. 5.1. Explain your answer. … [1]

**MS**

~~~text
5(b)(ii) chlorine / Cl 〔1〕
AND
peak at M+2 represents the molecular ion with 37–Cl
(rather than 35–Cl as relative abundance of (peaks) M: M+2 is 100:33 / 3:1)
OR
relative abundance of (peaks) M: M+2 is 100:33.3 / 3:1 (so peak at M+2 contains 37–Cl)
~~~

### 9701/23 M/J 2022 Q5(b)(iii)　[3]　22.2.4

[整卷](../../../化学真题逐题索引/papers/s22_23.txt) ／ [题面12](../../../化学真题逐题索引/pages/s22_23/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s22_23/qp13.png) ／ [评分12](../../../化学真题逐题索引/pages/s22_23/ms12.png)

**题面**　(iii) There are also peaks at m/e = 29 and m/e = 49. Suggest the formulae of these fragments. Deduce the name of Z. m/e = 29 … m/e = 49 … name of Z … [3]

**MS**

~~~text
5(b)(iii) m / e = 29: C2H5+ 〔3〕
m / e = 49: CH2Cl⁺
name of Z: chloroethane
~~~

### 9701/21 O/N 2022 Q5(b)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w22_21/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w22_21/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/w22_21/ms11.png)

**题面**　(b) A student monitors the progress of reaction 2 using infrared spectroscopy. Use Table 5.1 to suggest why it is difficult to distinguish between N and 5‑hydroxyhexanoic acid using infrared spectroscopy. … [2] Table 5.1 bond functional group containing the bond characteristic infrared absorption range (in wavenumbers) / cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–3100 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
5(b) 〔1〕
N = ; 5-hh
------------------------------------------------------------------------------------------------------
M1 absorptions will overlap / be similar / the same / indistinguishable
M2 both have some bonds in similar environments owtte 〔1〕
~~~

### 9701/21 O/N 2022 Q5(c)　[2]　22.2.5

[整卷](../../../化学真题逐题索引/papers/w22_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w22_21/qp12.png) ／ [题面14](../../../化学真题逐题索引/pages/w22_21/qp14.png) ／ [评分11](../../../化学真题逐题索引/pages/w22_21/ms11.png)

**题面**　(c) Unknown lactone Q is analysed using mass spectrometry. Table 5.2 shows information from the mass spectrum. Table 5.2 peak m/e abundance M+ 72 95.5 M+1 73 3.15 Use these data to deduce the structure of Q. Show your working. Q [2]

**MS**

~~~text
5(c) 100 / 1.1 ÷ 95.5 / 3.15 = 3 carbon atoms 〔1〕
〔1〕
~~~

### 9701/22 O/N 2022 Q3(c)(i)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w22_22/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/w22_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w22_22/qp11.png) ／ [评分13](../../../化学真题逐题索引/pages/w22_22/ms13.png)

**题面**　(i) Use the two infrared spectra and Table 3.2 to identify the functional group present only in E. Explain your answer, referring only to absorptions at frequencies greater than 1500 cm⁻¹. functional group … explanation … [1]

**MS**

~~~text
3(c)(i) C=C (bond) / alkene 〔1〕
AND (absorption within) 1500–1680 cm⁻¹ (present in E’s IR spectrum only)
~~~

### 9701/22 O/N 2022 Q3(c)(ii)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w22_22/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/w22_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w22_22/qp11.png) ／ [评分13](../../../化学真题逐题索引/pages/w22_22/ms13.png)

**题面**　(ii) Use the infrared spectrum of F to identify the functional group formed when E reacts with cold dilute acidified KMnO₄(aq). Explain your answer, referring only to absorptions at frequencies greater than 1500 cm⁻¹. functional group … explanation … [1]

**MS**

~~~text
3(c)(ii) hydroxyl / alcohol 〔1〕
AND (broad absorption within) 3200–3650 cm⁻¹ (present in F’s IR spectrum only)
~~~

### 9701/22 O/N 2022 Q3(c)(iii)　[1]　22.2.3

[整卷](../../../化学真题逐题索引/papers/w22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w22_22/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/w22_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w22_22/qp11.png) ／ [评分13](../../../化学真题逐题索引/pages/w22_22/ms13.png)

**题面**　(iii) The mass spectrum of E shows a molecular ion peak and an M+2 peak of approximately equal abundance at m/e = 120 and 122. Deduce the relative molecular mass, Mr, of E. Mr = … [1]

**MS**

~~~text
3(c)(iii) 120.9 / 121 〔1〕
~~~

### 9701/22 O/N 2022 Q3(c)(iv)　[1]　22.2.3

[整卷](../../../化学真题逐题索引/papers/w22_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w22_22/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/w22_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w22_22/qp11.png) ／ [题面12](../../../化学真题逐题索引/pages/w22_22/qp12.png) ／ [评分13](../../../化学真题逐题索引/pages/w22_22/ms13.png)

**题面**　(iv) Use the information in 3(c) to suggest a structure for E. [1]

**MS**

~~~text
3(c)(iv) 〔1〕
[答案为图示，见下方 MS 页图。]
~~~

### 9701/22 F/M 2023 Q4(d)(i)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/m23_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/m23_22/qp13.png) ／ [题面14](../../../化学真题逐题索引/pages/m23_22/qp14.png) ／ [评分10](../../../化学真题逐题索引/pages/m23_22/ms10.png)

**题面**　(d) (i) Fig. 4.2 shows the infrared spectrum of one of the compounds D, E, F, G or H. 100 transmittance /% 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Fig. 4.2 Use information from Table 4.1 (on page 14) to identify which of the compounds D, E, F, G or H produces the infrared spectrum in Fig. 4.2. Explain your answer. … [2] Table 4.1 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers)/cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3600

**MS**

~~~text
4(d)(i) G 〔1〕
(absorption at) 2200–2250 (cm⁻¹) AND C≡N 〔1〕
~~~

### 9701/22 F/M 2023 Q4(d)(ii)　[1]　22.2.6

[整卷](../../../化学真题逐题索引/papers/m23_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/m23_22/qp12.png) ／ [题面14](../../../化学真题逐题索引/pages/m23_22/qp14.png) ／ [评分10](../../../化学真题逐题索引/pages/m23_22/ms10.png)

**题面**　(ii) In the mass spectrum of D, the relative abundance of the molecular ion peak is 3.4. Predict the relative abundance of the M+2 peak for D. Explain your answer. … [1]

**MS**

~~~text
4(d)(ii) 3.4 AND relative abundance of ⁷⁹Br:⁸¹Br ≅ 50:50 OR 1:1 〔1〕
~~~

### 9701/21 M/J 2023 Q3(f)　[2]　22.2.6

[整卷](../../../化学真题逐题索引/papers/s23_21.txt) ／ [题面06](../../../化学真题逐题索引/pages/s23_21/qp06.png) ／ [题面07](../../../化学真题逐题索引/pages/s23_21/qp07.png) ／ [评分08](../../../化学真题逐题索引/pages/s23_21/ms08.png)

**题面**　(f) X is a product of the substitution reaction that occurs when CHCl F₂ reacts with Br₂. There is only one naturally occurring isotope of fluorine, ¹⁹F. The mass spectrum of X shows molecular ion peaks at m / e = 164, 166 and 168. Complete Table 3.3 to show all the molecular ions responsible for each peak. Table 3.3 m / e formulae of molecular ions 164 166 168 (CF₂³⁷Cl⁸¹Br)⁺ [2]

**MS**

~~~text
3(f) M1 m/e 164 (CF235Cl⁷⁹Br)⁺ 〔2〕
M2 m/e 166 (CF237Cl⁷⁹Br)⁺ AND (CF235Cl⁸¹Br)⁺
~~~

### 9701/22 M/J 2023 Q5(d)(iv)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s23_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s23_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s23_22/qp13.png) ／ [评分12](../../../化学真题逐题索引/pages/s23_22/ms12.png)

**题面**　(iv) The infrared spectrum of E is shown in Fig. 5.2. 100 transmittance/% 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Fig. 5.2 Table 5.3 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers)/cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3600 Use Fig. 5.2 and Table 5.3 to predict two differences in the absorptions above 1500 cm⁻¹ of the infrared spectrum of D compared to E. Explain your answer. … [2]

**MS**

~~~text
5(d)(iv) Any two of the following differences in spectra D compared to E: 〔2〕
bond functional group value or range of values of
absorbance inclusive (cm⁻¹)
E C=O/C double bond to O (ester) 1710–1750
D C=O (carboxy(l)) 1670–1740
D O-H OR OH bond (carboxy(l)) 2500–3000
D O-H OR OH bond (hydroxy(l) OR alcohol) 3200–3600
~~~

### 9701/23 M/J 2023 Q1(c)　[1]　22.2.1

[整卷](../../../化学真题逐题索引/papers/s23_23.txt) ／ [题面02](../../../化学真题逐题索引/pages/s23_23/qp02.png) ／ [题面03](../../../化学真题逐题索引/pages/s23_23/qp03.png) ／ [评分06](../../../化学真题逐题索引/pages/s23_23/ms06.png)

**题面**　(c) The mass spectrum of a sample of pure copper is shown in Fig. 1.1. 50 46% 40 % abundance 30 23% 21% 20 10% 10 0 31.5 32.5 63 65 m/e Fig. 1.1 Identify the ion with an abundance of 23% in the sample. … [1]

**MS**

~~~text
1(c) ⁶³Cu²⁺ 〔1〕
~~~

### 9701/23 M/J 2023 Q6(b)(iv)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s23_23.txt) ／ [题面12](../../../化学真题逐题索引/pages/s23_23/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s23_23/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/s23_23/ms11.png)

**题面**　(iv) Fig. 6.3 shows the infrared spectrum of W, CH₂=CHCN. 100 transmittance/% 50 S T 0 3000 2000 1000 wavenumber/cm⁻¹ Fig. 6.3 Table 6.1 bond functional groups containing characteristic infrared absorption the bond range (in wavenumbers) / cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3600 Use Table 6.1 to identify the bonds responsible for the absorptions marked S and T on Fig. 6.3. S … T … [1]

**MS**

~~~text
6(b)(iv) S C≡N AND T C=C 〔1〕
~~~

### 9701/21 O/N 2023 Q4(b)　[2]　22.2.5

[整卷](../../../化学真题逐题索引/papers/w23_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w23_21/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w23_21/qp13.png) ／ [评分14](../../../化学真题逐题索引/pages/w23_21/ms14.png)

**题面**　(b) The mass spectrum of C shows a molecular ion peak at m/e = 70. This peak has a relative intensity of 48.7. The relative intensity of the [M+1] peak is 2.7. Show that this information is consistent with the molecular formula of C. [2]

**MS**

~~~text
4(b) 2.7 100 〔1〕
× = 5(.04)
48.7 1.1
Mr = 5 × 12 + 10 × 1 = 70 〔1〕
~~~

### 9701/22 O/N 2023 Q3(c)(iv)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/w23_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w23_22/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/w23_22/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w23_22/qp11.png) ／ [评分07](../../../化学真题逐题索引/pages/w23_22/ms07.png)

**题面**　(iv) Reaction 3 is monitored using infrared spectroscopy. It is not possible to use the O—H absorption frequency to monitor the reaction. Use Table 3.2 to identify a suitable bond whose absorption frequency can be used to monitor the progress of reaction 3. State the change you would see in the infrared spectrum during reaction 3. bond … change in infrared spectrum … [2] Table 3.2 characteristic infrared absorption range bond functional groups containing the bond (in wavenumbers)/cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C–H alkane 2850–2950

**MS**

~~~text
3(c)(iv) C=O 〔1〕
absorption changes to frequency / wavenumber / from 1670–1740 to 1710–1750 cm⁻¹ 〔1〕
~~~

### 9701/22 O/N 2023 Q3(d)(ii)　[3]　22.2.5

[整卷](../../../化学真题逐题索引/papers/w23_22.txt) ／ [题面08](../../../化学真题逐题索引/pages/w23_22/qp08.png) ／ [题面12](../../../化学真题逐题索引/pages/w23_22/qp12.png) ／ [评分08](../../../化学真题逐题索引/pages/w23_22/ms08.png)

**题面**　(ii) Compound T is a simple organophosphate. The mass spectrum of T shows a molecular ion peak at m / e = 182. This peak has a relative intensity of 12.7. The relative intensity of the M +1 peak is 0.84. Deduce the number of carbon atoms in T. Hence suggest the molecular formula of T. Assume that phosphorus and oxygen exist as single isotopes. Show your working. number of carbon atoms in T = … molecular formula of T = … [3]

**MS**

~~~text
3(d)(ii) 0.84 100 〔1〕
× (= 6.013)
12.7 1.1
no. of carbon atoms = 6 〔1〕
molecular formula = C6H15O4P 〔1〕
~~~

### 9701/22 F/M 2024 Q4(c)(i)　[2]　22.2.5

[整卷](../../../化学真题逐题索引/papers/m24_22.txt) ／ [题面11](../../../化学真题逐题索引/pages/m24_22/qp11.png) ／ [题面12](../../../化学真题逐题索引/pages/m24_22/qp12.png) ／ [评分09](../../../化学真题逐题索引/pages/m24_22/ms09.png)

**题面**　(i) Use the data from Table 4.2 to show that U contains 7 carbon atoms. Show your working. [2]

**MS**

~~~text
4(c)(i) n = 100 / 1.1 × 0.55 / 7.2 〔1〕
= 6.94 (so 7 carbon atoms) 〔1〕
~~~

### 9701/22 F/M 2024 Q4(c)(ii)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/m24_22.txt) ／ [题面11](../../../化学真题逐题索引/pages/m24_22/qp11.png) ／ [题面12](../../../化学真题逐题索引/pages/m24_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/m24_22/qp13.png) ／ [评分09](../../../化学真题逐题索引/pages/m24_22/ms09.png)

**题面**　(ii) Fig. 4.2 shows the infrared spectrum of U. 100 80 60 transmittance/% 40 20 0 4000 3000 2000 1500 1000 500 wavenumber /cm⁻¹ Fig. 4.2 Table 4.3 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers) / cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650 Use Fig. 4.2 and Table 4.3 to identify the functional group present in U. Explain your answer fully. functional group … explanation … [2]

**MS**

~~~text
4(c)(ii) FG = ester / (R)COOR(') 〔1〕
(absorption at) 1040–1300 cm⁻¹ indicates C—O (stretch) 〔1〕
AND (absorption at) 1710–1750 cm⁻¹ indicates (C=O stretch)
~~~

### 9701/21 M/J 2024 Q6(c)(i)　[2]　22.2.5

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/s24_21/qp12.png) ／ [评分11](../../../化学真题逐题索引/pages/s24_21/ms11.png)

**题面**　(i) Part of the mass spectrum for Q is shown in Fig. 6.4. Only peaks with m / e greater than 198 are shown. relative 100 abundance x 198 199 200 201 m/e Fig. 6.4 Calculate the relative abundance, x, of the peak at m / e = 201. Show your working. x = … [2]

**MS**

~~~text
6(c)(i) M1 deduce n = 12 (from Y – 1C (in methanol)) 〔2〕
M2 (100 × x) ÷ (1.1 × 100) = 12 (so) x = 13.2
~~~

### 9701/21 M/J 2024 Q6(c)(iv)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s24_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/s24_21/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s24_21/qp13.png) ／ [评分12](../../../化学真题逐题索引/pages/s24_21/ms12.png)

**题面**　(iv) Use Table 6.2 to describe and explain two differences between the infrared spectrum of Y and Q in the region above 1500 cm⁻¹. … [2] Table 6.2 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers)/cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
6(c)(iv) M1 Y will have absorption / peak / trough between 1670–1740 due to C=O (Q will not) 〔2〕
M2 Q will have absorption / peak / trough between 3200–3600 due to O-H (Y will not)
~~~

### 9701/22 M/J 2024 Q5(a)(i)　[1]　22.2.5

[整卷](../../../化学真题逐题索引/papers/s24_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s24_22/qp12.png)

**题面**　(i) Calculate the relative abundance, x, of the peak at m / e = 75 using the information from Table 5.1. x = … [1]

**MS**

~~~text
[中文整理 · 已核对外部 14 页版 MS 第 13 页]
x = 50 × 4 × 1.1/100 = 2.2
~~~

### 9701/22 M/J 2024 Q5(a)(ii)　[2]　22.2.4

[整卷](../../../化学真题逐题索引/papers/s24_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s24_22/qp12.png)

**题面**　(ii) The mass spectrum of W also shows peaks at m / e = 29 and m / e = 59. Suggest the molecular formulae of these fragments. m / e = 29 … m / e = 59 … [2]

**MS**

~~~text
[中文整理 · 已核对外部 14 页版 MS 第 13 页]
m/e 29 可写 C₂H₅⁺。m/e 59 可写 C₃H₇O⁺（M⁺失去 CH₃·）。
~~~

### 9701/22 M/J 2024 Q5(b)(i)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s24_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s24_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s24_22/qp13.png)

**题面**　(i) Absorption A is shown in Fig. 5.1. Absorption B is shown in Fig. 5.2. Complete Table 5.3 using the information given in Fig. 5.1, Fig. 5.2 and Table 5.2. Table 5.3 absorption bond functional group containing the bond A B [1]

**MS**

~~~text
[中文整理 · 已核对外部 14 页版 MS 第 13 页]
A　O–H，hydroxy (alcohol)，约 3350 cm⁻¹。
B　C=O，carbonyl (ketone)，约 1710 cm⁻¹。
~~~

### 9701/22 M/J 2024 Q5(b)(ii)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s24_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s24_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s24_22/qp13.png) ／ [题面14](../../../化学真题逐题索引/pages/s24_22/qp14.png)

**题面**　(ii) Use the information in (a) and (b)(i) to draw the structure of X in the box in Fig. 5.3. X W + acidified K₂Cr₂O₇ C₄H₁₀O Fig. 5.3 [1]

**MS**

~~~text
[中文整理 · 已核对外部 14 页版 MS 第 13 页]
X　CH₃–C(=O)–CH₂–CH₃，butan-2-one。W 为 CH₃CH(OH)CH₂CH₃。完全氧化后 X 有羰基且没有羧酸的 O–H 宽峰。
~~~

### 9701/23 M/J 2024 Q5(c)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s24_23.txt) ／ [题面13](../../../化学真题逐题索引/pages/s24_23/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/s24_23/ms11.png)

**题面**　(c) The infrared spectrum of R is shown in Fig. 5.3. 100 80 transmittance 60 /% 40 20 0 4000 3500 3000 2500 2000 1500 1000 500 wavenumber/cm⁻¹ Fig. 5.3 Table 5.1 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers)/cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650 Use the absorptions in the region above 1500 cm⁻¹ in Table 5.1 when answering this question. • Add F to Fig. 5.3 to identify the peak that is present in an infrared spectrum of both Q and R. Identify the bond that corresponds to the absorption for F. • Add G to Fig. 5.3 to identify the peak that is not present in an infrared spectrum of Q. Identify the bond that corresponds to the absorption for G. [2]

**MS**

~~~text
5(c) 〔2〕
G
F
M1 peak shown around 2850–2950 labelled F AND (corresponds to) C—H
M2 peak shown around 3200–3600 labelled G AND (corresponds to) O—H (in hydroxy(l) / alcohol)
~~~

### 9701/21 O/N 2024 Q4(f)(i)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w24_21/qp12.png) ／ [题面14](../../../化学真题逐题索引/pages/w24_21/qp14.png) ／ [题面15](../../../化学真题逐题索引/pages/w24_21/qp15.png) ／ [评分11](../../../化学真题逐题索引/pages/w24_21/ms11.png)

**题面**　(i) Explain why the absorptions at 2850–2950 cm⁻¹ are not useful to help determine which of the compounds A, B or C produces the infrared spectrum in Fig. 4.3. Use Table 4.1 to answer this question. … [1]

**MS**

~~~text
4(f)(i) All three have a C—H 〔1〕
OR
CH bond
~~~

### 9701/21 O/N 2024 Q4(f)(ii)　[1]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w24_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w24_21/qp12.png) ／ [题面14](../../../化学真题逐题索引/pages/w24_21/qp14.png) ／ [题面15](../../../化学真题逐题索引/pages/w24_21/qp15.png) ／ [评分11](../../../化学真题逐题索引/pages/w24_21/ms11.png)

**题面**　(ii) Identify which of compounds A, B or C produces the infrared spectrum in Fig. 4.3. Explain your answer. compound … explanation … [1]

**MS**

~~~text
4(f)(ii) compound A 〔1〕
AND
absorption at 2200–2250 cm⁻¹ indicates C≡N
~~~

### 9701/22 O/N 2024 Q4(e)(i)　[3]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w24_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w24_22/qp10.png) ／ [题面14](../../../化学真题逐题索引/pages/w24_22/qp14.png) ／ [题面15](../../../化学真题逐题索引/pages/w24_22/qp15.png) ／ [评分11](../../../化学真题逐题索引/pages/w24_22/ms11.png)

**题面**　(i) Use the information in (e), Fig. 4.3 and Table 4.2 to deduce the structure of H. Explain your answer fully. H [3]

**MS**

~~~text
4(e)(i)
M1 identify H =
M2 (broad) absorption within the range 3600–2500 cm⁻¹ so O-H (bond)
O-H (bond) is equivalent to OH bond
M3 pt 1 and pt 2 •✓ OR pt 1 and pt 3 •✓
•pt 1 absorption within the range 1670–1750 cm⁻¹ so C=O (bond)
•pt 2 absorption within the range 1040–1300 cm⁻¹ so C-O (bond)
•pt 3 (M⁺ at m / e = 60 so it has) molecular mass / Mr = 60
~~~

### 9701/22 F/M 2025 Q1(d)(i)　[1]　22.2.6

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/m25_22/qp02.png) ／ [题面04](../../../化学真题逐题索引/pages/m25_22/qp04.png) ／ [评分05](../../../化学真题逐题索引/pages/m25_22/ms05.png)

**题面**　(i) Explain the relative abundance of peaks 1 and 2 in the mass spectrum in Fig. 1.2. … [1]

**MS**

~~~text
1(d)(i) (relative) abundance is 3:1 / 100:33 AND link to two isotopes of Cl 〔1〕
~~~

### 9701/22 F/M 2025 Q1(d)(ii)　[1]　22.2.6

[整卷](../../../化学真题逐题索引/papers/m25_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/m25_22/qp02.png) ／ [题面04](../../../化学真题逐题索引/pages/m25_22/qp04.png) ／ [评分05](../../../化学真题逐题索引/pages/m25_22/ms05.png)

**题面**　(ii) Suggest the structure of D. [1]

**MS**

~~~text
1(d)(ii) D is 〔1〕
~~~

### 9701/21 M/J 2025 Q2(b)(i)　[2]　22.2.2

[整卷](../../../化学真题逐题索引/papers/s25_21.txt) ／ [题面04](../../../化学真题逐题索引/pages/s25_21/qp04.png) ／ [评分08](../../../化学真题逐题索引/pages/s25_21/ms08.png)

**题面**　(i) Use Fig. 2.1 to calculate the relative atomic mass, Ar, of iron to one decimal place. Show your working. Ar of iron = … [2]

**MS**

~~~text
2(b)(i) M1 method showing each abundance multiplied by m/e value 〔2〕
• (5.9 × 54) and (91.9 × 56) and (2.2 × 57)
OR
• (0.59 × 54) and (9.19 × 56) and (0.22 × 57)
M2 the three values from M1 expressed as a percentage and added together correctly with final answer to 1 d.p
5.9 91.9 2.2
×54+ ×56+ ×57 =55.9
100 100 100
~~~

### 9701/21 M/J 2025 Q4(c)　[2]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s25_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/s25_21/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/s25_21/qp10.png) ／ [评分10](../../../化学真题逐题索引/pages/s25_21/ms10.png)

**题面**　(c) Predict two absorptions that will be seen in the infrared spectra of both vitamin C and Q. Describe the relevant bond and the specific functional group that is responsible for each absorption identified. vitamin C Q OH OH HO O O HO O O HO OH O O Fig. 4.3 … [2] Table 4.1 bond functional groups containing characteristic infrared absorption range the bond (in wavenumbers) / cm⁻¹ C−O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C−H alkane 2850–2950 N−H amine, amide 3300–3500 O−H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
4(c) Any two complete rows from: 〔2〕
wavenumber bond functional group
1040 – 1300 C–O ester / hydroxy
3200 – 3650 O–H hydroxy / alcohols
2850 – 2950 C–H alkane
1710 – 1750 C=O ester
~~~

### 9701/22 M/J 2025 Q5(b)(iii)　[1]　22.1.1 比较

[整卷](../../../化学真题逐题索引/papers/s25_22.txt) ／ [题面12](../../../化学真题逐题索引/pages/s25_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s25_22/qp13.png) ／ [评分14](../../../化学真题逐题索引/pages/s25_22/ms14.png)

**题面**　(iii) The progress of the reaction of vitamin C with I₂(aq) to produce M is monitored using infrared spectroscopy. Table 5.1 indicates the presence of some absorptions in the infrared spectrum of vitamin C. Complete Table 5.1 to predict which of these absorptions, if any, are present in the infrared spectrum of M. Table 5.1 absorption / cm–1 present in spectrum present in spectrum of vitamin C of M 1500–1680 ✓ 2850–2950 ✓ 3200–3650 ✓ [1] Table 5.2 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers)/cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
5(b)(iii) –1 〔1〕
absorption / cm present in present in spectrum of M
spectrum of
vitamin C
1500–1680 ✓ ✗ / – / blank
2850–2950 ✓ ✓
3200–3650 ✓ ✓
~~~

### 9701/23 M/J 2025 Q5(b)(v)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/s25_23.txt) ／ [题面09](../../../化学真题逐题索引/pages/s25_23/qp09.png) ／ [题面10](../../../化学真题逐题索引/pages/s25_23/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/s25_23/qp11.png) ／ [评分10](../../../化学真题逐题索引/pages/s25_23/ms10.png)

**题面**　(v) Fig. 5.3 shows the structure of Z. Fig. 5.4 is the infrared spectrum of Z. 100 80 C 60 /% 40 A 20 D B 0 3500 3000 2500 2000 1500 1000 500 wavenumber/cm⁻¹ Fig. 5.4 Identify the bond and functional group responsible for each of the absorptions labelled A, B, C and D in Fig. 5.4. A … B … C … D … [2] Table 5.2 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers)/cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 C=O amide 1640–1690 carbonyl, carboxyl 1670–1740 ester 1710–1750 C≡N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
5(b)(v) • A C–H alkane 〔2〕
• B C=O ester
• C C=C alkene
• D C–O ester
2 points = 1 mark, all 4 points = 2 marks
~~~

### 9701/24 M/J 2025 Q6(c)(i)　[2]　22.2.5

[整卷](../../../化学真题逐题索引/papers/s25_24.txt) ／ [题面12](../../../化学真题逐题索引/pages/s25_24/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s25_24/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/s25_24/ms11.png)

**题面**　(i) Use Fig. 6.1 to deduce the number of carbon atoms in a molecule of R. Show your working. number of carbon atoms = … [2]

**MS**

~~~text
6(c)(i) 100 11 〔2〕
M1 ×
1.1 100
M2 10
~~~

### 9701/24 M/J 2025 Q6(c)(ii)　[1]　22.2.3

[整卷](../../../化学真题逐题索引/papers/s25_24.txt) ／ [题面12](../../../化学真题逐题索引/pages/s25_24/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s25_24/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/s25_24/ms11.png)

**题面**　(ii) Use Fig. 6.1 and your answer to (c)(i) to deduce the molecular formula of R. … [1]

**MS**

~~~text
6(c)(ii) C10H18 〔1〕
~~~

### 9701/24 M/J 2025 Q6(c)(iii)　[1]　22.2.4

[整卷](../../../化学真题逐题索引/papers/s25_24.txt) ／ [题面12](../../../化学真题逐题索引/pages/s25_24/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/s25_24/qp13.png) ／ [评分11](../../../化学真题逐题索引/pages/s25_24/ms11.png)

**题面**　(iii) Suggest the molecular formula of the fragment of R with m / e = 57. … [1]

**MS**

~~~text
6(c)(iii) (C4H9)⁺ 〔1〕
~~~

### 9701/21 O/N 2025 Q1(a)(iii)　[1]　22.2.2

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_21/qp02.png) ／ [评分07](../../../化学真题逐题索引/pages/w25_21/ms07.png)

**题面**　(iii) The relative isotopic masses of the isotopes of Cr can be determined using mass spectrometry. State what other information is needed to calculate the relative atomic mass, Ar , of Cr. … [1]

**MS**

~~~text
1(a)(iii) (relative) abundance (of each isotope) 〔1〕
~~~

### 9701/21 O/N 2025 Q3(e)(ii)　[2]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面08](../../../化学真题逐题索引/pages/w25_21/qp08.png) ／ [题面10](../../../化学真题逐题索引/pages/w25_21/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w25_21/qp11.png) ／ [评分10](../../../化学真题逐题索引/pages/w25_21/ms10.png)

**题面**　(ii) The infrared spectrum of W is shown in Fig. 3.3. 100 transmittance/% 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Fig. 3.3 Identify two absorptions in the infrared spectrum of W that would not be present in the infrared spectrum of cyclopentene. • Write 1 or 2 on Fig. 3.3 against each of these two absorptions. • Complete Table 3.2 to show which bond is responsible for each absorption that you have identified in Fig. 3.3. Table 3.2 absorption 1 2 bond responsible [2] Table 3.3 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers) / cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 amide 1640–1690 C=O carbonyl, carboxyl 1670–1740 ester 1710–1750 C N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
3(e)(ii) M1 absorption labelled at approx. 3000 cm⁻¹ identified as O—H 〔2〕
M2 absorption labelled at approx. 1720 cm⁻¹ identified as C=O
~~~

### 9701/21 O/N 2025 Q4(c)(ii)　[1]　22.2.4

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w25_21/qp12.png) ／ [题面14](../../../化学真题逐题索引/pages/w25_21/qp14.png) ／ [评分12](../../../化学真题逐题索引/pages/w25_21/ms12.png)

**题面**　(ii) Fig. 4.2 shows the mass spectrum of either compound X or compound Y. 100 80 60 relative abundance 40 20 0 10 20 30 40 50 60 70 80 m/e Fig. 4.2 Identify which of X and Y gives this mass spectrum. Give one reason for your answer, referring to the fragmentation pattern. … [1]

**MS**

~~~text
4(c)(ii) (The spectrum is of) X 〔1〕
AND
41 is [CH2=CCH3]⁺ / 41 is C3H5⁺
OR 43 is [CH3CHCH3]⁺ / 43 is C3H7⁺
OR X would NOT have significant peak at 54 / [(CH3)2C=C⁺] / C4H6⁺
OR X would NOT have significant peak at 42 due to [(CH3)2C⁺] / C3H6⁺
~~~

### 9701/21 O/N 2025 Q4(c)(iii)　[1]　22.2.5

[整卷](../../../化学真题逐题索引/papers/w25_21.txt) ／ [题面12](../../../化学真题逐题索引/pages/w25_21/qp12.png) ／ [题面14](../../../化学真题逐题索引/pages/w25_21/qp14.png) ／ [评分12](../../../化学真题逐题索引/pages/w25_21/ms12.png)

**题面**　(iii) The molecular ion peak in the spectrum in Fig. 4.2 has relative abundance 34.7. Calculate the relative abundance of the [M+1]⁺ peak in this spectrum. relative abundance of [M+1]⁺ peak = … [1]

**MS**

~~~text
4(c)(iii) ([M+1]⁺ / 34.7 × 100 / 1.1 = 6) 〔1〕
[M+1]⁺ = 2.29
~~~

### 9701/22 O/N 2025 Q1(a)(iii)　[2]　22.2.2

[整卷](../../../化学真题逐题索引/papers/w25_22.txt) ／ [题面02](../../../化学真题逐题索引/pages/w25_22/qp02.png) ／ [评分07](../../../化学真题逐题索引/pages/w25_22/ms07.png)

**题面**　(iii) A sample of manganese from the Moon is found to contain manganese-53 in addition to manganese-55. State the two pieces of information needed to determine the relative atomic mass, Ar , of manganese in this sample. 1 … 2 … [2]

**MS**

~~~text
1(a)(iii) M1 (relative) isotopic mass. 〔2〕
OR (relative isotopic) mass of Mn-55 and Mn-53
M2 (relative) abundance of each isotope
~~~

### 9701/22 O/N 2025 Q4(d)(ii)　[3]　22.1.1 读谱

[整卷](../../../化学真题逐题索引/papers/w25_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w25_22/qp10.png) ／ [题面12](../../../化学真题逐题索引/pages/w25_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w25_22/qp13.png) ／ [评分10](../../../化学真题逐题索引/pages/w25_22/ms10.png)

**题面**　(ii) The infrared spectrum of S is shown in Fig. 4.2. 100 transmittance/% 50 0 4000 3000 2000 1500 1000 500 wavenumber/cm⁻¹ Fig. 4.2 Three absorptions in the infrared spectrum in Fig. 4.2 confirm that S is an ester and is unsaturated. • Write 1, 2 or 3 on Fig. 4.2 against each of these three absorptions. • Complete Table 4.1 to show which bond is responsible for each absorption that you have identified in Fig. 4.2. Table 4.1 absorption 1 2 3 bond responsible [3] Table 4.2 bond functional groups containing the bond characteristic infrared absorption range (in wavenumbers) / cm⁻¹ C–O hydroxy, ester 1040–1300 C=C aromatic compound, alkene 1500–1680 amide 1640–1690 C=O carbonyl, carboxyl 1670–1740 ester 1710–1750 C N nitrile 2200–2250 C–H alkane 2850–2950 N–H amine, amide 3300–3500 O–H carboxyl 2500–3000 hydroxy 3200–3650

**MS**

~~~text
4(d)(ii) M1 absorption labelled at approx. 1750 cm⁻¹ identified as C=O 〔3〕
M2 absorption labelled at approx. 1650 cm⁻¹ identified as C=C
M3 absorption labelled at approx. 1170 cm⁻¹ identified as C—O
~~~

### 9701/22 O/N 2025 Q4(d)(iii)　[1]　22.2.5

[整卷](../../../化学真题逐题索引/papers/w25_22.txt) ／ [题面10](../../../化学真题逐题索引/pages/w25_22/qp10.png) ／ [题面12](../../../化学真题逐题索引/pages/w25_22/qp12.png) ／ [题面13](../../../化学真题逐题索引/pages/w25_22/qp13.png) ／ [评分10](../../../化学真题逐题索引/pages/w25_22/ms10.png)

**题面**　(iii) The mass spectrum of S shows the following peaks. Table 4.3 peak relative abundance M⁺ 4.7 [M+1]⁺ 0.31 Use Table 4.3 to calculate the number of carbon atoms in S. number of carbon atoms in S = … [1]

**MS**

~~~text
4(d)(iii) (0.31 / 4.7 × 100 / 1.1) = 6 carbon atoms 〔1〕
~~~

### 9701/24 O/N 2025 Q4(a)(vi)　[2]　22.2.6

[整卷](../../../化学真题逐题索引/papers/w25_24.txt) ／ [题面10](../../../化学真题逐题索引/pages/w25_24/qp10.png) ／ [题面11](../../../化学真题逐题索引/pages/w25_24/qp11.png) ／ [评分11](../../../化学真题逐题索引/pages/w25_24/ms11.png)

**题面**　(vi) The mass spectrum of R shows peaks at m / e = 150 and m / e = 152. Suggest structures for the ions responsible for these peaks. peak at m / e = 150 peak at m / e = 152 [2]

**MS**

~~~text
4(a)(vi) 〔2〕
M1
M2
~~~

## Paper 1 官方答案一览

|题号|答案|考纲小条|考法|
|---|---|---|---|
|[9701/13 M/J 2016 Q4](../../../化学真题逐题索引/pages/s16_13/qp03.png)|C|22.2.2|用铜平均原子量反推两同位素峰高比|
|[9701/11 O/N 2016 Q31](../../../化学真题逐题索引/pages/w16_11/qp14.png)|B|22.2.2|硼峰丰度剔除铝杂质后再归一化|
|[9701/11 M/J 2017 Q2](../../../化学真题逐题索引/pages/s17_11/qp02.png)|D|22.2.2|锂同位素丰度加权保留三位有效数字|
|[9701/12 F/M 2018 Q30](../../../化学真题逐题索引/pages/m18_12/qp09.png)|B|22.1.1 读谱|红外羟基和碳氧单键限定四种丁醇|
|[9701/11 M/J 2018 Q30](../../../化学真题逐题索引/pages/s18_11/qp11.png)|C|22.1.1 读谱|三碳物羟基宽峰且无羰基峰锁定正丙醇|
|[9701/12 M/J 2018 Q30](../../../化学真题逐题索引/pages/s18_12/qp09.png)|C|22.1.1 读谱|羰基强峰无羟基宽峰识别丙酮|
|[9701/13 M/J 2018 Q30](../../../化学真题逐题索引/pages/s18_13/qp11.png)|B|22.1.1 读谱|烯烃断裂出现羰基峰无酸宽峰判二酮|
|[9701/11 O/N 2018 Q30](../../../化学真题逐题索引/pages/w18_11/qp12.png)|C|22.1.1 读谱|支链醇回流氧化有羰基无酸宽峰判酮|
|[9701/12 O/N 2018 Q30](../../../化学真题逐题索引/pages/w18_12/qp11.png)|C|22.1.1 读谱|强羟基宽峰无羰基峰辨认甘油|
|[9701/12 F/M 2019 Q30](../../../化学真题逐题索引/pages/m19_12/qp11.png)|C|22.1.1 读谱|三千宽峰配羰基强峰识别丙酸|
|[9701/11 M/J 2019 Q2](../../../化学真题逐题索引/pages/s19_11/qp02.png)|D|22.2.2|质谱丰度归一化求相对原子质量|
|[9701/11 M/J 2019 Q24](../../../化学真题逐题索引/pages/s19_11/qp09.png)|B|22.1.1 读谱|红外三千附近碳氢峰与羰基强峰配对|
|[9701/12 M/J 2019 Q2](../../../化学真题逐题索引/pages/s19_12/qp02.png)|B|22.2.1|氧三同位素组成双原子峰重合后五种|
|[9701/12 M/J 2019 Q30](../../../化学真题逐题索引/pages/s19_12/qp11.png)|C|22.1.1 读谱|红外有羰基强峰无羟基宽峰辨丁酮|
|[9701/13 M/J 2019 Q2](../../../化学真题逐题索引/pages/s19_13/qp03.png)|C|22.2.2|铜金合金仅用两铜峰丰度归一化|
|[9701/13 M/J 2019 Q40](../../../化学真题逐题索引/pages/s19_13/qp15.png)|B|22.1.1 读谱|羰基碳氧单键共存无羟基峰筛五碳酯|
|[9701/11 O/N 2019 Q30](../../../化学真题逐题索引/pages/w19_11/qp12.png)|D|22.1.1 读谱|宽羟基峰且无羰基吸收选异丙醇|
|[9701/12 O/N 2019 Q30](../../../化学真题逐题索引/pages/w19_12/qp12.png)|A|22.1.1 读谱|元素比例结合羟基宽峰选不饱和醇|
|[9701/12 F/M 2020 Q23](../../../化学真题逐题索引/pages/m20_12/qp08.png)|C|22.1.1 读谱|红外有羰基强峰无碳氮三键峰|
|[9701/11 M/J 2020 Q29](../../../化学真题逐题索引/pages/s20_11/qp10.png)|A|22.1.1 读谱|酸羟基宽峰配羰基强峰辨乙酸|
|[9701/12 M/J 2020 Q21](../../../化学真题逐题索引/pages/s20_12/qp08.png)|C|22.1.1 读谱|由分子式找甲酸甲醛羰基强吸收|
|[9701/12 M/J 2020 Q38](../../../化学真题逐题索引/pages/s20_12/qp13.png)|A|22.1.1 读谱|丙醛加氰产物出现腈羟基和碳氧单键峰|
|[9701/13 M/J 2020 Q7](../../../化学真题逐题索引/pages/s20_13/qp03.png)|C|22.2.2|硫质谱加权求原子量保留四位有效数字|
|[9701/13 M/J 2020 Q25](../../../化学真题逐题索引/pages/s20_13/qp08.png)|C|22.1.1 读谱|羧酸宽峰和羰基吸收共同锁定丙酸|
|[9701/11 O/N 2020 Q37](../../../化学真题逐题索引/pages/w20_11/qp12.png)|B|22.1.1 读谱|酮酸两处羰基强峰及羧羟基宽峰|
|[9701/12 O/N 2020 Q30](../../../化学真题逐题索引/pages/w20_12/qp10.png)|C|22.1.1 读谱|羰基强峰无羟基宽峰选丙酮|
|[9701/12 F/M 2021 Q30](../../../化学真题逐题索引/pages/m21_12/qp12.png)|B|22.1.1 读谱|烯烃断裂红外辨丙酮及丙酸|
|[9701/11 M/J 2021 Q26](../../../化学真题逐题索引/pages/s21_11/qp10.png)|A|22.1.1 读谱|实验式配合羰基峰无羟基选乙酸乙酯|
|[9701/12 M/J 2021 Q30](../../../化学真题逐题索引/pages/s21_12/qp12.png)|D|22.1.1 读谱|羟基宽峰伴烯键吸收选不饱和醇|
|[9701/13 M/J 2021 Q30](../../../化学真题逐题索引/pages/s21_13/qp11.png)|D|22.1.1 读谱|缺羟基羰基吸收锁定醚侧链|
|[9701/11 O/N 2021 Q1](../../../化学真题逐题索引/pages/w21_11/qp02.png)|A|22.2.2|氖质谱按峰相对丰度加权平均|
|[9701/11 O/N 2021 Q30](../../../化学真题逐题索引/pages/w21_11/qp11.png)|B|22.1.1 读谱|按羰基及羟基宽峰匹配酮酸醇|
|[9701/12 O/N 2021 Q30](../../../化学真题逐题索引/pages/w21_12/qp11.png)|B|22.1.1 读谱|羟基宽峰无羰基选烯二醇|
|[9701/12 F/M 2022 Q40](../../../化学真题逐题索引/pages/m22_12/qp16.png)|B|22.1.1 读谱|同时含羰基及其他键辨特征吸收|
|[9701/11 M/J 2022 Q40](../../../化学真题逐题索引/pages/s22_11/qp14.png)|A|22.1.1 读谱|红外识别官能团与质谱测质量分工|
|[9701/12 M/J 2022 Q40](../../../化学真题逐题索引/pages/s22_12/qp15.png)|D|22.2.4|对照三种有机物官能团判吸收峰|
|[9701/11 O/N 2022 Q40](../../../化学真题逐题索引/pages/w22_11/qp13.png)|D|22.2.5|质谱同位素峰相对丰度推组成|
|[9701/12 O/N 2022 Q40](../../../化学真题逐题索引/pages/w22_12/qp16.png)|A|22.1.1 读谱|氧化后出现羧酸宽峰反推原料丙醛|
|[9701/12 F/M 2023 Q38](../../../化学真题逐题索引/pages/m23_12/qp14.png)|C|22.1.1 读谱|红外有羰基无羟基定位丙酮|
|[9701/11 M/J 2023 Q40](../../../化学真题逐题索引/pages/s23_11/qp15.png)|C|22.2.6|溴双同位素按丰度推质谱峰比|
|[9701/12 M/J 2023 Q40](../../../化学真题逐题索引/pages/s23_12/qp13.png)|B|22.2.2|铅同位素峰丰度加权求原子量|
|[9701/13 M/J 2023 Q40](../../../化学真题逐题索引/pages/s23_13/qp14.png)|D|22.2.5|分子离子相邻峰比判断碳和卤素|
|[9701/11 O/N 2023 Q39](../../../化学真题逐题索引/pages/w23_11/qp15.png)|C|22.1.1 读谱|羟基宽峰无羰基选甘油|
|[9701/11 O/N 2023 Q40](../../../化学真题逐题索引/pages/w23_11/qp16.png)|A|22.2.5|邻峰比推四碳再由重铬酸盐氧化成酸选丁醛|
|[9701/12 O/N 2023 Q40](../../../化学真题逐题索引/pages/w23_12/qp14.png)|B|22.2.1|氧三种同位素组合合并同质荷比峰|
|[9701/12 F/M 2024 Q40](../../../化学真题逐题索引/pages/m24_12/qp16.png)|C|22.1.1 读谱|羰基碳氧单键强峰无羟基选酯|
|[9701/12 M/J 2024 Q40](../../../化学真题逐题索引/pages/s24_12/qp14.png)|A|22.1.1 读谱|氧化后羧酸宽峰反推伯醇|
|[9701/13 M/J 2024 Q40](../../../化学真题逐题索引/pages/s24_13/qp15.png)|D|22.1.1 读谱|丁烯酸在2500–3000区间宽峰来自羧基中O–H|
|[9701/11 O/N 2024 Q40](../../../化学真题逐题索引/pages/w24_11/qp16.png)|A|22.2.1|氯原子和双原子离子峰分组辨认|
|[9701/12 O/N 2024 Q40](../../../化学真题逐题索引/pages/w24_12/qp14.png)|A|22.2.5|维生素六碳峰比乘分子峰实际丰度|
|[9701/12 F/M 2025 Q40](../../../化学真题逐题索引/pages/m25_12/qp15.png)|D|22.2.5|相邻峰比百分之十一反推十个碳|
|[9701/11 M/J 2025 Q40](../../../化学真题逐题索引/pages/s25_11/qp16.png)|C|22.2.5|相邻峰比得五碳单环烃分子量七十|
|[9701/12 M/J 2025 Q40](../../../化学真题逐题索引/pages/s25_12/qp14.png)|B|22.2.6|氯甲烷按氯同位素辨分子离子峰|
|[9701/13 M/J 2025 Q40](../../../化学真题逐题索引/pages/s25_13/qp17.png)|A|22.2.5|相邻峰比定两碳碎片三十一辨甲酸甲酯|
|[9701/14 M/J 2025 Q40](../../../化学真题逐题索引/pages/s25_14/qp15.png)|B|22.2.1|元素质谱不同峰高按丰度加权|
|[9701/11 O/N 2025 Q40](../../../化学真题逐题索引/pages/w25_11/qp14.png)|D|22.2.2|镁三同位素按丰度求平均原子量|
|[9701/12 O/N 2025 Q40](../../../化学真题逐题索引/pages/w25_12/qp15.png)|D|22.1.1 比较|异丙醇红外无烯键峰表明丙烯耗尽|
|[9701/14 O/N 2025 Q40](../../../化学真题逐题索引/pages/w25_14/qp14.png)|B|22.2.2|镓两同位素按丰度加权求相对原子量|
