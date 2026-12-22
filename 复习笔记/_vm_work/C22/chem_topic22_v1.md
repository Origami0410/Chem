# 主题 22　Analytical Techniques 分析技术 <span class="sub">CIE AS Chemistry 9701 ｜ 复习笔记 ｜ 考纲 2025–2027 ｜ English-primary, 中文串讲逻辑</span>

<hr class="h1rule">

<style>
.t{display:inline-block;font-size:8.2pt;line-height:1.35;padding:0 4pt;border-radius:3px;border:1px solid;font-weight:bold;white-space:nowrap}
.t.ms{color:#187a36;background:#e6f4ea;border-color:#1e8e3e}
.t.p1{color:#1a67d2;background:#e8f0fe;border-color:#1a73e8}
.t.non{color:#b06000;background:#fef7e0;border-color:#f9ab00}
.t.inf{color:#5f6368;background:#f1f3f4;border-color:#80868b}
@media screen and (max-width:600px){table{display:block;overflow-x:auto}code{white-space:normal;overflow-wrap:anywhere}img{max-width:100%;height:auto}}
</style>

<div class="box extension" markdown="1">
<span class="label">HOW TO READ THIS NOTE　怎么读这份笔记</span>

正文以英文为主，definition、standard answer、term、formula 与数值范围保留英文，中文负责串因果链、做横向对比与点破高频陷阱。

- **【SYLLABUS 22.1】【SYLLABUS 22.2】**　2025–2027 考纲明确要求的 learning outcomes（2 节、7 条）。
- **【MS 万能背诵方案】**　把 2015–2025 Paper 2 的给分措辞合成一条连贯的英文答案，框内列出全部来源。合成句供背诵，不是某一份 MS 的逐字引文。
- **【CORRECTED】**　教材或 SME 说得不准确的地方，用考纲、数据表和 MS 核对后改正。
- **【TIP / COMMON ERROR】**　P1 干扰项和 P2 容易漏掉的字眼。
- **【谱图表】**　本章没有试管现象，改成按物质列出谱图上看到什么，逐行标依据，**非MS** 表示评分标准没有给过这一句。

**某化合物 M : M+1 = 15 : 1，M 与 M+2 等高。它是谁？** 不用任何化学试剂，就能数出 **6 个 C、1 个 Br**，四个选项里只剩 3-bromo-2,2-dimethylbutane。〔9701/13 M/J 2023 Q40，D〕

IR 回答 **有哪些键**，mass spectrum 回答 **多重、几个 C、有没有 Cl 或 Br、断成哪几块**。〔9701/11 M/J 2022 Q40，A〕
</div>

<div class="box definition" markdown="1">
<span class="label">MASTER TABLE ｜ 两种谱，各回答什么</span>

| | Infrared spectroscopy | Mass spectrometry |
|---|---|---|
| 横轴 | wavenumber / cm⁻¹，**从左到右变小** | ***m/e*** |
| 纵轴 | transmittance / %，**向下的 dip 才是吸收** | relative abundance |
| 看出 | **functional groups** | Aᵣ、Mᵣ、碳数、Cl/Br、结构碎片 |
| 粒子变化 | 键振动加剧，分子不变 | 失去一个 e⁻ 成 **M⁺**，再断裂 |
| 必写 | **range AND bond** | 离子的 **+ charge** |

| 峰 | 来自 | 公式或比例 |
|---|---|---|
| **M⁺** | 完整分子失去一个 e⁻ | *m/e* = **Mᵣ** |
| **[M+1]⁺** | 含一个 **¹³C** | **n = 100 × [M+1]⁺ ÷ (1.1 × M⁺)** |
| **[M+2]⁺** | 含 **³⁷Cl** 或 **⁸¹Br** | Cl **3 : 1**；Br **1 : 1** |
| 更小的峰 | **fragment ions** | 丢掉的质量 = Mᵣ − *m/e* |
</div>

---

## 22.1　Infrared spectroscopy — 红外光谱

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 22.1 ｜ 唯一 1 条</span>

- **22.1.1** analyse an **infrared spectrum of a simple molecule** to **identify functional groups**（see the Data section for the functional groups required）
</div>

**原理一句话**　每种 covalent bond 有自己的 natural frequency。照射的 infrared 频率与它相同，键吸收能量，振动加剧，透过的光变少，谱上出现一个向下的 dip（Coursebook p. 360）。

<div class="box definition" markdown="1">
<span class="label">THE DATA TABLE ｜ 考纲 p. 90，考场会给</span>

| Bond | Functional groups | Range / cm⁻¹ | 形状与位置 |
|---|---|---|---|
| **O–H** | hydroxy | **3200–3600** | **broad**，圆滑的大 U 形 |
| N–H | amine, amide | 3300–3500 | 比 O–H 窄 |
| **O–H** | carboxyl | **2500–3000** | **very broad**，把 C–H 吞没 |
| C–H | alkane | 2850–2950 | 几乎所有有机物都有，**没有区分度** |
| **C≡N** | nitrile | **2200–2250** | 细而尖，周围没有别的峰 |
| **C=O** | ester | 1710–1750 | **strong, sharp**，全谱最醒目 |
| **C=O** | carbonyl, carboxyl | **1670–1740** | 同上 |
| C=O | amide | 1640–1690 | 同上 |
| **C=C** | alkene, aromatic compound | **1500–1680** | 弱到中等，比 C=O 细小 |
| C–O | hydroxy, ester | 1040–1300 | 落在 fingerprint region，要与别的证据合用 |

**数据表的数字历年略有不同。** 2022 年 C–H 写到 3100，hydroxy O–H 有时写到 3650。**照抄本卷给的那张表**。
</div>

<figure>
<img src="figs/three.png" width="300" alt="Infrared spectra of propanone, propanoic acid and propan-2-ol">
<figcaption>Figure 22.1 — 三张谱，三种 O–H 情形（9701/11 O/N 2021 Q30，B）。1 是 <strong>propanone</strong>，有 C=O，3000 以上没有大峰。2 是 <strong>propanoic acid</strong>，2500–3300 一整片加 C=O。3 是 <strong>propan-2-ol</strong>，3350 的 U 形，没有 C=O。</figcaption>
</figure>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — 读谱四步，10 秒定官能团</span>

1. **1700 附近** 有没有直插到底的尖峰？有就是 **C=O**。
2. **3350 附近** 有没有圆滑大 U？有就是 **alcohol O–H**。
3. **3000 附近** 是不是从 3300 一直塌到 2500？是就是 **acid O–H**，这时第 1 步必须也有。
4. **2200** 有没有细针？有就是 **C≡N**。1650 有没有小峰？有就是 **C=C**。

| C=O | O–H | 结论 |
|---|---|---|
| ✓ | 无 | aldehyde、ketone 或 ester。看 1040–1300 有没有强峰，再看题目信息 |
| ✓ | 2500–3000 | carboxylic acid |
| ✓ | 3200–3600 | hydroxy + carbonyl |
| 无 | 3200–3600 | alcohol |
| 无 | 无 | alkane、alkene、halogenoalkane、nitrile |
</div>

<figure>
<img src="figs/four.png" width="330" alt="Four infrared spectra labelled A to D">
<figcaption>Figure 22.2 — 哪一张同时有 C=O 和 O–H？（9701/12 Mar 2022 Q40，B）。A 有 C=O、无 O–H。<strong>B 是 acid</strong>。C 只有 C–H。D 是 alcohol，没有 C=O。</figcaption>
</figure>

<figure>
<img src="figs/abcd.png" width="330" alt="Infrared spectrum of methyl 2-methylpropenoate with four labelled absorptions">
<figcaption>Figure 22.3 — Methyl 2-methylpropenoate（9701/23 M/J 2025 Q5(b)(v)）。A <strong>C–H alkane</strong>，B <strong>C=O ester</strong>，C <strong>C=C alkene</strong>，D <strong>C–O ester</strong>。C=C 明显比 C=O 浅。</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Identify the bond or compound from the spectrum. [1 per absorption]</span>

**There is an absorption at [range] cm⁻¹ due to the [bond] bond, so the compound contains a [functional group].**

| Compound or feature | Scoring points | Source |
|---|---|---|
| alkene → diol | **C=C AND 1500–1680**；**O–H, hydroxyl AND broad 3200–3650** | 9701/22 O/N 2022 Q3(c)(i)；9701/22 O/N 2022 Q3(c)(ii) |
| hydroxynitrile | **2200–2250 AND C≡N**；**3100–3700 AND O–H** | 9701/22 Mar 2019 Q3(d)；9701/21 O/N 2020 Q3(c)(v)；9701/21 O/N 2024 Q4(f)(ii) |
| nitrile | **2200–2250 AND C≡N** | 9701/22 Mar 2023 Q4(d)(i)；9701/22 M/J 2021 Q5(b)(v) |
| propenenitrile | S **C≡N** AND T **C=C** | 9701/23 M/J 2023 Q6(b)(iv) |
| C≡C 与 C≡N | **2150–2250 AND C≡C**；2200–2250 AND C≡N | 9701/22 Mar 2021 Q3(c) |
| hydroxyketone | 1670–1740 **C=O**；2850–3000 **C–H**；3200–3650 **O–H** | 9701/23 M/J 2016 Q4(c)(i) |
| unsaturated alcohol | O–H；1630 **C=C**；1050 **C–O** | 9701/21 O/N 2019 Q4(c)(v) |
| carboxylic acid | **~3000 O–H**；**~1720 C=O** | 9701/21 O/N 2025 Q3(e)(ii)；9701/22 M/J 2017 Q4(d)(i) |
| unsaturated ester | **~1750 C=O**；**~1650 C=C**；**~1170 C–O** | 9701/22 O/N 2025 Q4(d)(ii)；9701/22 O/N 2020 Q4(d)(i)；9701/23 M/J 2025 Q5(b)(v) |
| diol, new peak | F 2850–2950 **C–H**；G 3200–3600 **O–H** | 9701/23 M/J 2024 Q5(c) |
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Why is it an ester? Why ethanoic acid? [2–4]</span>

**Ester. The absorption at 1040–1300 cm⁻¹ shows C–O AND the absorption at 1710–1750 cm⁻¹ shows C=O.** [2] 只写 C=O 不够。〔9701/22 Mar 2024 Q4(c)(ii)〕

**There is no absorption due to O–H, so no COOH and no alcohol is present.** [1]〔9701/21 O/N 2021 Q4(b)〕

**V is spectrum X. X and Z show C=O at 1730; Y and Z show O–H above 2500; V has C=O and no O–H.** [4]〔9701/22 Mar 2017 Q3(d)(ii)〕

**H is ethanoic acid. Broad absorption within 2500–3600, so O–H; 1670–1750, so C=O; M⁺ at *m/e* = 60, so Mᵣ = 60.** [3]〔9701/22 O/N 2024 Q4(e)(i)〕同分异构体 methyl methanoate 有 C=O、C–H，没有 O–H。〔9701/22 M/J 2017 Q4(d)(ii)〕

**W is butan-2-ol: A is O–H, hydroxy; B is C=O, carbonyl. The product X has C=O but no acid O–H, so X is butanone.** [2]〔9701/22 M/J 2024 Q5(b)(i)；9701/22 M/J 2024 Q5(b)(ii)〕
</div>

<figure>
<img src="figs/hn.png" width="300" alt="Infrared spectrum of a hydroxynitrile">
<figcaption>Figure 22.4 — Hydroxynitrile（9701/22 Mar 2019 Q3(d)）。<strong>3400 的 U 形 O–H，2250 的细针 C≡N</strong>，1700 处没有强峰，所以排除 ketone 和 aldehyde。</figcaption>
</figure>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 由谱定化合物，有 C=O 的</span>

| 谱图特征 | 答案 | 干扰项为什么错 | Source |
|---|---|---|---|
| C=O，无 O–H | **propanone** | acid、alcohol、CH₃COCH₂OH 都有 O–H | 9701/12 M/J 2018 Q30，C；9701/12 Mar 2023 Q38，C |
| C=O，无 O–H | **butanone** | 3-hydroxybutanal 有 O–H | 9701/12 M/J 2019 Q30，C |
| C=O，无 O–H | **methyl ethanoate** | CH₃COCH₂OH、acid 有 O–H；but-2-ene 无 C=O | 9701/12 O/N 2020 Q30，C |
| C=O，无 O–H，C₂H₄O | **ethyl ethanoate** | 五元 lactone 是 C₂H₃O | 9701/11 M/J 2021 Q26，A |
| 3000 的 X，1740 的 Y | **C–H，C=O** | 3000 处的窄峰不是 O–H | 9701/11 M/J 2019 Q24，B |
| C=O 与 C–O 强，无 O–H | **ester** | alcohol、acid、nitrile | 9701/12 Mar 2024 Q40，C |
| 1250、1720 强，3100 以上无强峰 | ethyl propanoate，methyl butanoate | hydroxyketone 有 O–H | 9701/13 M/J 2019 Q40，B |
| 有 C=O，2200 无峰 | **C=O 有，C≡N 无** | | 9701/12 Mar 2020 Q23，C |
| 3000 宽，1710 强 | **propanoic acid** | | 9701/12 Mar 2019 Q30，C；9701/13 M/J 2020 Q25，C |
| 同上 | **ethanoic acid** | | 9701/11 M/J 2020 Q29，A |
| 2500–3000 宽，来自哪根键 | **O–H** | | 9701/13 M/J 2024 Q40，D |
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 由谱定化合物，没有 C=O 的</span>

| 谱图特征 | 答案 | 干扰项为什么错 | Source |
|---|---|---|---|
| O–H，无 C=O | **propan-1-ol** | aldehyde、acid、ester 都有 C=O | 9701/11 M/J 2018 Q30，C |
| O–H，无 C=O | **propan-2-ol** | 同上 | 9701/11 O/N 2019 Q30，D |
| O–H，无 C=O | **glycerol** | 其余三个都含 C=O | 9701/12 O/N 2018 Q30，C；9701/11 O/N 2023 Q39，C |
| O–H，无 C=O，C₃H₆O | **cyclohexane-1,4-diol** | hexane-1,6-diol 是 C₆H₁₄O₂ | 9701/12 O/N 2019 Q30，A |
| O–H 与 1650 的 C=C，C₄H₈O | **but-3-en-1-ol** | cyclobutanol 没有 C=C | 9701/12 M/J 2021 Q30，D |
| O–H，无 C=O | **CH₂(OH)CH=CHCH₂OH** | | 9701/12 O/N 2021 Q30，B |
| 无 O–H，无 C=O | **两侧都是 CH₂OCH₃ 的那个** | 其余有 CHO 或 COOH | 9701/13 M/J 2021 Q30，D |
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 不给谱，要你预测</span>

| 问法 | 答案与理由 | Source |
|---|---|---|
| CH₄O、CH₂O₂、CH₂O，谁有 C=O 吸收 | **后两个**，HCOOH 与 HCHO | 9701/12 M/J 2020 Q21，C |
| C₄H₁₀O 中有几种在 1200 与 3400 都吸收 | **4 种 alcohols**，ethers 没有 O–H | 9701/12 Mar 2018 Q30，B |
| propanal + HCN 的产物 | **C≡N、O–H、C–O** 三个都有 | 9701/12 M/J 2020 Q38，A |
| 3-methyl-2-oxobutanoic acid | Mᵣ 116，两个 C=O。2500–3000 处是 **broad**，不是 sharp | 9701/11 O/N 2020 Q37，B |
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 反应加红外</span>

| 问法 | 答案与理由 | Source |
|---|---|---|
| S + 热浓 KMnO₄ → T，T 有 1720，2500–3000 无宽峰 | T 是 **diketone**，不是 acid | 9701/13 M/J 2018 Q30，B |
| 支链 C₅H₁₂O，excess Cr₂O₇²⁻ reflux，产物有 C=O 无酸 O–H | **secondary**，CH₃CH(CH₃)CH(OH)CH₃ → ketone | 9701/11 O/N 2018 Q30，C |
| X → Y（C=O）+ Z（acid） | **2-methylpent-2-ene → propanone + propanoic acid** | 9701/12 Mar 2021 Q30，B |
| P 有 1720，氧化后出现 2800 宽峰 | P 是 **propanal**。propanone 不被氧化，alcohols 没有 1720 | 9701/12 O/N 2022 Q40，A |
| X + K₂Cr₂O₇ → Y，Y 是 acid | X 是 **propan-1-ol** | 9701/12 M/J 2024 Q40，A |
| propan-2-ol 产品中没有 propene 残留 | **1550 附近没有吸收**，即没有 C=C | 9701/12 O/N 2025 Q40，D |
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ①／4 — 羧酸的 O–H 不在 3200–3600</span>

Coursebook p. 361 说 Figures 18.8 和 18.9 的 **broad bands between 3200 and 3600 cm⁻¹** 来自 alcohol **and carboxylic acid** 的 O–H。前一页的 Table 18.3 已写明 carboxyl O–H 是 **2500–3000**，Figure 18.9 的宽峰中心也在 3000。答题时 acid 一律写 **2500–3000**。〔9701/21 O/N 2018 Q4(d)(i)〕
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ②／4 — 纵轴方向</span>

Coursebook 与 SME 的红外图纵轴标 **absorbance**，0 在顶端。试卷用 **transmittance**，100 在顶端。图形一样，**向下的才是吸收**。MS 接受 *peak*、*dip*、*trough*、*absorption* 四种说法。〔9701/21 M/J 2016 Q5(b)(ii)；9701/21 M/J 2024 Q6(c)(iv)〕
</div>

### Comparing two spectra — P2 分数最多的问法

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Predict the differences between two spectra. [1 per difference]</span>

**The spectrum of A shows an absorption at [range] because of [bond]; the spectrum of B does not, because B has no [bond].** 两半都写，bond 与 range 都写。

| Pair | Scoring points | Source |
|---|---|---|
| acid → 1° alcohol, LiAlH₄ | **1680–1730 disappears, loss of C=O**；或 3200–3650 appears, alcohol O–H | 9701/21 M/J 2016 Q5(b)(ii) |
| ester 与 unsaturated alcohol | ester 1710–1750 C=O；X 1500–1680 C=C；X 3200–3650 O–H | 9701/22 M/J 2016 Q4(c) |
| hydroxyketone → diketone | **no absorption at 3200–3650, no O–H bond** | 9701/23 M/J 2016 Q4(c)(ii) |
| cyclohexene 与 hexanedioic acid | C=C 1500–1680，=C–H 3000–3100；acid 的 O–H 2500–3000，C=O，C–O | 9701/22 Mar 2018 Q4(c)(ii) |
| hydroxyacid → 环状二酯 | 酯 **没有** 2500–3000 的 RCO₂–H，也没有 3200–3650 的 RO–H | 9701/21 O/N 2018 Q4(d)(i) |
| CHCl₃ → COCl₂ | COCl₂ 有 **1670–1740 C=O**；CHCl₃ 有 **2850–2950 C–H** | 9701/22 O/N 2018 Q3(c)(ii)；9701/22 O/N 2018 Q3(c)(iii) |
| unsaturated acid → saturated acid | 两者都有 C=O、C–O、acid O–H；**只有前者有 C=C** 1500–1680 | 9701/22 Mar 2020 Q3(d)(iii) |
| 2-methylbut-1-ene → butanone | **3100 的 =C–H 消失**；1650 的 C=C 换成 1670–1740 的 C=O | 9701/21 M/J 2020 Q6(e) |
| monomer → Perspex® | polymer **没有** 1500–1680，因为 no C=C | 9701/22 Mar 2022 Q4(b)(iii) |
| hydroxyacid → lactone | C=O 从 1670–1740 移到 1710–1750；两种 O–H 都消失 | 9701/22 M/J 2023 Q5(d)(iv) |
| ketoester → diol | Y 1670–1740 C=O；Q 3200–3600 O–H | 9701/21 M/J 2024 Q6(c)(iv) |
| vitamin C → 氧化产物 | 1500–1680 **消失**；2850–2950、3200–3650 仍在 | 9701/22 M/J 2025 Q5(b)(iii) |
| vitamin C 与氧化产物的共有峰 | C–O ester，O–H hydroxy，C–H alkane，C=O ester，任写两条 | 9701/21 M/J 2025 Q4(c) |
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Monitoring a reaction by IR [1–2]</span>

**选一个反应前后会消失、出现或移动的吸收，写 range 和 bond。**

- methylpropene + HCl　**C=C, 1500–1680** disappears. [1]〔9701/22 O/N 2019 Q4(e)(i)〕
- diol → ketone，水作 solvent　**C–O 1040–1300** 与 **C=O 1670–1740**. [2] O–H 不能用，水一直有。〔9701/22 O/N 2021 Q3(d)(iii)〕
- ethanoic acid → ester　**C=O** [1]，**moves from 1670–1740 to 1710–1750 cm⁻¹** [1]。〔9701/22 O/N 2023 Q3(c)(iv)〕

**Monitoring CO in the atmosphere: infrared spectroscopy** [1]**; compare or measure the characteristic wavelengths.** [1]〔9701/21 O/N 2019 Q3(a)(iv)〕
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Why is this absorption not useful? [1–2]</span>

**All three compounds have a C–H bond.** [1]〔9701/21 O/N 2024 Q4(f)(i)〕

**The absorptions overlap / are similar** [1] **because both molecules have some bonds in similar environments.** [1] 5-oxohexanoic acid 与 5-hydroxyhexanoic acid 都有 COOH，O–H 和 C=O 互相盖住。〔9701/21 O/N 2022 Q5(b)〕
</div>

---

## 22.2　Mass spectrometry — 质谱

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 22.2 ｜ 全部 6 条</span>

- **22.2.1** analyse mass spectra in terms of ***m/e* values** and **isotopic abundances**（仪器怎样工作不要求）
- **22.2.2** calculate the **relative atomic mass** of an element given the relative abundances of its isotopes, or its mass spectrum
- **22.2.3** deduce the **molecular mass** of an organic molecule from the **molecular ion peak**
- **22.2.4** suggest the **identity of molecules** formed by simple **fragmentation** in a given mass spectrum
- **22.2.5** deduce the **number of carbon atoms, *n***, using the **[M+1]⁺** peak and the formula
- **22.2.6** deduce the presence of **bromine and chlorine** atoms using the **[M+2]⁺** peak
</div>

### 22.2.1　*m/e* and isotopes — 每一根峰是一种离子

<div class="box definition" markdown="1">
<span class="label">Definitions（Coursebook pp. 41–43）</span>

- **Relative isotopic abundance**　the proportion of one particular isotope in a mixture of isotopes, usually expressed as a percentage.
- **Molecular ion, M⁺**　the ion that is formed by the **loss of an electron from the original complete molecule**.
- **Fragmentation**　the breaking up of a covalent compound during mass spectrometry into **smaller positively charged species**.
</div>

***m/e* = 质量数 ÷ 电荷数。** 电荷通常是 +1，所以 *m/e* 就等于质量。电荷变成 2+，位置减半。

<figure>
<img src="figs/cu.png" width="220" alt="Mass spectrum of pure copper with four peaks">
<figcaption>Figure 22.5 — Pure copper（9701/23 M/J 2023 Q1(c)）。63、65 是 ⁶³Cu⁺、⁶⁵Cu⁺。31.5、32.5 不是新同位素，是 <strong>2+ 离子</strong>。23 % 的峰写 <strong>⁶³Cu²⁺</strong> [1]。</figcaption>
</figure>

<figure>
<img src="figs/cl2.png" width="230" alt="Mass spectrum of chlorine with peaks V W X Y Z">
<figcaption>Figure 22.6 — Chlorine, Cl₂（9701/11 O/N 2024 Q40，A）。V、W 是 <strong>Cl⁺</strong>（35、37），高度 3 : 1。X、Y、Z 是 <strong>Cl₂⁺</strong>（70、72、74），高度 9 : 6 : 1。前两根能算 <strong>Aᵣ</strong>，后三根能算 <strong>Mᵣ</strong>。</figcaption>
</figure>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — 数同位素组合</span>

**O₂⁺ with ¹⁶O, ¹⁷O, ¹⁸O.** 质量只能是 32、33、34、35、36，**5 根**。组合有 6 种，16+18 与 17+17 重合在 34。〔9701/12 M/J 2019 Q2，B；9701/12 O/N 2023 Q40，B〕

**CHBr₃ with ⁷⁹Br, ⁸¹Br.** 含 0、1、2、3 个 ⁸¹Br，**4 根**。n 个相同的双同位素原子总是 n + 1 根。〔9701/11 M/J 2023 Q40，C〕

**元素 Z 的峰在 35、37、70、72、74。** 两组峰，前者是原子，后者是双原子分子，Z 是 **chlorine**。〔9701/14 M/J 2025 Q40，B〕
</div>

### 22.2.2　Relative atomic mass from abundances

<div class="box definition" markdown="1">
<span class="label">FORMULA ｜ 除以丰度的总和</span>

**`Aᵣ = Σ(isotopic mass × abundance) ÷ Σ(abundance)`**

abundance 是百分数且加起来等于 100，才除以 100。以最高峰为 100 的图，加起来 **不是 100**。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Calculate Aᵣ. Show your working. [2]</span>

**M1: each isotopic mass × its abundance.** [1]　**M2: add, divide by the total abundance, and give the answer to the stated precision.** [1]

| Sample | Working | Answer | Source |
|---|---|---|---|
| gallium | 69 × 0.6011 + 71 × 0.3989 | **69.80**，4 s.f. | 9701/22 M/J 2020 Q1(b) |
| iron | (54 × 5.9 + 56 × 91.9 + 57 × 2.2) ÷ 100 | **55.9**，1 d.p. | 9701/21 M/J 2025 Q2(b)(i) |
| element X，六种同位素 | 逐根相乘再相加 | **79.04, Se**，2 d.p. | 9701/21 M/J 2015 Q1(b)(ii) |
| gold in tumbaga | 100 − 56.36 − 25.14 | **18.5 %** | 9701/22 O/N 2018 Q1(d)(i) |
| copper in tumbaga | (56.36 × 63 + 25.14 × 65) ÷ **(56.36 + 25.14)** | **63.62** | 9701/22 O/N 2018 Q1(d)(ii) |

**State what other information is needed.** 已知同位素质量时写 **the relative abundance of each isotope** [1]。〔9701/21 M/J 2020 Q1(a)(ii)；9701/21 O/N 2025 Q1(a)(iii)〕两条都要写时，**relative isotopic mass** [1] **and relative abundance of each isotope** [1]。〔9701/22 O/N 2025 Q1(a)(iii)〕
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Work backwards to the abundance. [2]</span>

**Let the % of ⁶³Cu be *x*:　63*x*/100 + 65(100 − *x*)/100 = 63.55, so *x* = 72.5 %.** [1]　**⁶⁵Cu = 100 − 72.5 = 27.5 %.** [1]

来源：〔9701/23 M/J 2020 Q2(b)〕

同类题还考过求 **第三或第四种同位素的质量或丰度**，先用 100 减出丰度，再解方程。〔9701/21 M/J 2022 Q1(e)(ii)；9701/22 Mar 2017 Q1(c)(iii)；9701/22 O/N 2019 Q1(b)(i)；9701/22 M/J 2025 Q2(a)(ii)〕定义题见主题 2。
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 Aᵣ 计算</span>

| 问法 | 答案 | 关键 | Source |
|---|---|---|---|
| Li，7.42 % 与 92.58 % | **6.93** | 6.90 是有效数字写错 | 9701/11 M/J 2017 Q2，D |
| Ne，100 : 0.3 : 8 | **20.15** | 除以 **108.3**，不是 100 | 9701/11 O/N 2021 Q1，A |
| S，四种同位素 | **32.09** | 每根都要算进去 | 9701/13 M/J 2020 Q7，C |
| X，112、114、115 | **114.4** | 横轴有空位，113 没有峰 | 9701/11 M/J 2019 Q2，D |
| Pb，207 没有峰 | **207.25** | 206 占 50 %，208、209 各 25 % | 9701/12 M/J 2023 Q40，B |
| Ga，中子数 38 与 40 | **69.8** | 质量数 = 31 + 中子数 | 9701/14 O/N 2025 Q40，B |
| Mg，²⁵Mg 与 ²⁶Mg 等量，Aᵣ 24.3 | ²⁴Mg **80 %** | 后两种平均 25.5 | 9701/11 O/N 2025 Q40，D |
| Cu 63.5，选图 | 63 占 **74 %**，65 占 **26 %** | 轻的必须更多 | 9701/13 M/J 2016 Q4，C |
| Cu–Au 合金 | 只用 **两根 Cu 峰**，除以两者之和 | 不能算进 197 | 9701/13 M/J 2019 Q2，C |
| B 中混有 Al | B 的 Aᵣ **10.83** | 除以 90.00。¹⁰B 与 ¹¹B proton 数相同 | 9701/11 O/N 2016 Q31，B |
</div>

### 22.2.3　The molecular ion

**`CH₃COCH₃ + e⁻ → CH₃COCH₃⁺ + 2e⁻`**　分子只丢一个 electron，质量不变，所以 M⁺ 的 *m/e* 就是 **Mᵣ**。

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Use M⁺ to find the molecular formula. [1]</span>

**The molecular ion peak is at *m/e* = 116 AND CHO has a mass of 29; 116 ÷ 29 = 4, so the molecular formula is C₄H₄O₄.** [1]〔9701/22 M/J 2022 Q6(c)(i)〕 两个数都要出现。

**It is butenedioic acid, HOOCCH=CHCOOH, *cis* or *trans*.** [1]〔9701/22 M/J 2022 Q6(c)(iii)〕

**M⁺ at 138 with 10 C: 138 − 120 = 18, so C₁₀H₁₈.** [1]〔9701/24 M/J 2025 Q6(c)(ii)〕

**M and M+2 of equal height at 120 and 122: Mᵣ = 121** [1]。取两种同位素的平均。含 C=C 又有 3 个 C，所以是 **CH₂=CHCH₂Br** [1]。〔9701/22 O/N 2022 Q3(c)(iii)；9701/22 O/N 2022 Q3(c)(iv)〕
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ③／4 — 最右边那根不一定是 M⁺</span>

SME《Molecular Ion Peak》p. 1 与 Coursebook p. 43 都说 *the peak with the highest m/e* 是 molecular ion。真正的谱上右边还有 **[M+1]⁺**，含 Cl、Br 时还有 **[M+2]⁺**。考题里 M⁺ 是 64，谱上有 65 和 66。M⁺ 应当是 **最右边那一组中，由 ³⁵Cl、⁷⁹Br、¹²C 组成的那根**。〔9701/23 M/J 2022 Q5(b)(i)〕
</div>

### 22.2.4　Fragments — 一定写正号

<figure>
<img src="figs/propanone.png" width="250" alt="Fragmentation of propanone into two positive ions">
<figcaption>Figure 22.7 — Propanone 的断裂（Coursebook Figure 3.8, p. 44）。同一根 C–C 断开，<strong>哪一半带 + 就记录哪一半</strong>，15 是 ⁺CH₃，43 是 CH₃CO⁺。不带电的 radical 不出峰。</figcaption>
</figure>

<figure>
<img src="figs/ethanol.png" width="230" alt="Mass spectrum of ethanol with labelled fragment ions">
<figcaption>Figure 22.8 — Ethanol（Coursebook Figure 3.10, p. 45）。最高峰是 <strong>[CH₂OH]⁺, 31</strong>，M⁺ 46 反而不高。47 是 [M+1]⁺。</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Suggest the formula of the fragment ion. [1 each]</span>

| *m/e* | Ion | From | Source |
|---|---|---|---|
| 29 | **C₂H₅⁺** | pentan-3-one；chloroethane；butan-2-ol | 9701/21 M/J 2022 Q4(d)；9701/23 M/J 2022 Q5(b)(iii)；9701/22 M/J 2024 Q5(a)(ii) |
| 41 | **C₃H₅⁺** | 2,3-dimethylbut-1-ene | 9701/21 O/N 2025 Q4(c)(ii) |
| 43 | **C₃H₇⁺** | 同上 | 9701/21 O/N 2025 Q4(c)(ii) |
| 45 | **⁺COOH / CHO₂⁺** | butenedioic acid | 9701/22 M/J 2022 Q6(c)(ii) |
| 49 | **CH₂Cl⁺** | chloroethane | 9701/23 M/J 2022 Q5(b)(iii) |
| 57 | **C₄H₉⁺** | hydrocarbon C₁₀H₁₈ | 9701/24 M/J 2025 Q6(c)(iii) |
| 57 | **C₂H₅CO⁺ / C₃H₅O⁺** | pentan-3-one | 9701/21 M/J 2022 Q4(d) |
| 59 | **C₃H₇O⁺** | butan-2-ol 失去 CH₃ | 9701/22 M/J 2024 Q5(a)(ii) |
| 71 | **C₃H₃O₂⁺** | butenedioic acid 失去 COOH | 9701/22 M/J 2022 Q6(c)(ii) |

**Z, C₅H₁₀O, 29 与 57 → pentan-3-one.** [3] 57 若写 CH₂COCH₃⁺，MS 也接受 pentan-2-one。〔9701/21 M/J 2022 Q4(d)〕**64、29、49 → chloroethane.** [3]〔9701/23 M/J 2022 Q5(b)(iii)〕
</div>

<figure>
<img src="figs/xy.png" width="270" alt="Mass spectrum with structures of two isomeric alkenes X and Y">
<figcaption>Figure 22.9 — X 还是 Y？（9701/21 O/N 2025 Q4(c)(ii)）。谱上有 41 和 43。<strong>X，CH₂=C(CH₃)–CH(CH₃)₂</strong>，断中间的 C–C 得 41 <strong>[CH₂=CCH₃]⁺</strong> 与 43 <strong>[CH₃CHCH₃]⁺</strong>。Y 断 C=C 只会给 42。</figcaption>
</figure>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ④／4 — 丢掉的小分子不出峰</span>

SME《Molecular Ion Peak》p. 2 写 *loss of small molecules gives rise to **peaks at 18 (H₂O), 28 (CO), and 44 (CO₂)***。丢掉的是中性分子，仪器不记录。峰出现在 **M − 18、M − 28、M − 44**。同一份讲义 p. 4 讲 propan-1-ol 时写对了，*18 below the molecular ion*，60 − 18 = 42。
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 碎片</span>

| 问法 | 答案与理由 | Source |
|---|---|---|
| ethanal、propan-1-ol、propan-2-ol，谁有 43 | **三个都有**。CH₃CO⁺ 是 43，C₃H₇⁺ 也是 43 | 9701/12 M/J 2022 Q40，D |
| M = 60，M+1 为 2.2 %，无 17，有 31 | 2 个 C，没有 OH⁺，31 是 CH₃O⁺，**methyl methanoate** | 9701/13 M/J 2025 Q40，A |
</div>

### 22.2.5　[M+1]⁺ — 数碳

¹³C 占 **1.1 %**。分子里 C 越多，碰上一个 ¹³C 的机会越大，[M+1]⁺ 越高。

**`n = (100 ÷ 1.1) × (abundance of [M+1]⁺ ÷ abundance of M⁺)`**

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Deduce the number of carbon atoms. Show your working. [1–3]</span>

| Data, M⁺ 与 [M+1]⁺ | Working | Answer | Source |
|---|---|---|---|
| 100，2.2 | 100 × 2.2 ÷ (1.1 × 100) | **2** | 9701/23 M/J 2022 Q5(b)(i) |
| 95.5，3.15 | 100/1.1 × 3.15/95.5 | **3**，lactone C₃H₄O₂ | 9701/21 O/N 2022 Q5(c) |
| 48.7，2.7 | 2.7/48.7 × 100/1.1 = 5.04 | **5**，再验 5 × 12 + 10 = 70 | 9701/21 O/N 2023 Q4(b) |
| 12.7，0.84 | 0.84/12.7 × 100/1.1 = 6.01 | **6**，**C₆H₁₅O₄P** | 9701/22 O/N 2023 Q3(d)(ii) |
| 7.2，0.55 | 100/1.1 × 0.55/7.2 = 6.94 | **7** | 9701/22 Mar 2024 Q4(c)(i) |
| 4.7，0.31 | 0.31/4.7 × 100/1.1 | **6** | 9701/22 O/N 2025 Q4(d)(iii) |
| 100，11.0 | 11/100 × 100/1.1 | **10** | 9701/24 M/J 2025 Q6(c)(i) |

**算到的数不会刚好是整数，写出算式再取最近的整数。** *Show that* 题写出 6.94 才有第二分。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Calculate the abundance of [M+1]⁺. [1–2]</span>

**abundance of [M+1]⁺ = M⁺ × n × 1.1 ÷ 100**

- C₆H₁₂，M⁺ 34.7　34.7 × 6 × 0.011 = **2.29** [1]〔9701/21 O/N 2025 Q4(c)(iii)〕
- C₄H₁₀O，M⁺ 50　50 × 4 × 0.011 = **2.2** [1]〔9701/22 M/J 2024 Q5(a)(i)〕
- Q，M⁺ 100　先由反应推出 **n = 12**（Y 有 13 个 C，丢掉 CH₃OH）[1]，再得 **13.2** [1]〔9701/21 M/J 2024 Q6(c)(i)〕
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 [M+1] 计算</span>

| 数据 | n | 答案 | Source |
|---|---|---|---|
| M : M+1 = 13 : 1 | 7 | 3,3-dimethylpentan-1-ol | 9701/11 O/N 2022 Q40，D |
| M : M+1 = 15 : 1，M = M+2 | 6，且 1 个 Br | 3-bromo-2,2-dimethylbutane | 9701/13 M/J 2023 Q40，D |
| M+1 : M = 4 : 91，能氧化成 acid | 4 | **butanal**。butanone 不被氧化 | 9701/11 O/N 2023 Q40，A |
| vitamin C, C₆H₈O₆，M⁺ 7.0 % | 6 | 7.0 × 0.066 = **0.462 %** | 9701/12 O/N 2024 Q40，A |
| 128 处 50，129 处 5.5 | **10** | | 9701/12 Mar 2025 Q40，D |
| 峰高 14 mm 与 0.77 mm，单环饱和烃 | 5 | C₅H₁₀，**70**。72 是没有环的 C₅H₁₂ | 9701/11 M/J 2025 Q40，C |

峰高用 mm、% 或任意单位都行，**只看比值**。
</div>

### 22.2.6　[M+2]⁺ — 认 Cl 与 Br

<div class="box definition" markdown="1">
<span class="label">PATTERNS ｜ M : M+2 : M+4</span>

| 分子中含 | 比例 | 来由 |
|---|---|---|
| **1 个 Cl** | **3 : 1** | ³⁵Cl 75 %，³⁷Cl 25 % |
| **1 个 Br** | **1 : 1** | ⁷⁹Br 50 %，⁸¹Br 50 % |
| 2 个 Cl | 9 : 6 : 1 | 3 : 1 与 3 : 1 相乘 |
| 2 个 Br | 1 : 2 : 1 | 1 : 1 与 1 : 1 相乘 |
| 1 个 Cl、1 个 Br | 3 : 4 : 1 | 3 : 1 与 1 : 1 相乘 |

教材注明 [M+4] 不在考纲内（Coursebook p. 45），但 P2 直接问过 **CF₂ClBr 的三根峰**，见下框。
</div>

<figure>
<img src="figs/dcl.png" width="270" alt="Mass spectrum of compound D with peaks 1 and 2">
<figcaption>Figure 22.10 — D 只含 C、H、Cl（9701/22 Mar 2025 Q1(d)）。60 与 62 的高度 <strong>3 : 1</strong>，有一个 Cl。60 − 35 = 25，只能是 C₂H，<strong>H–C≡C–Cl</strong>。</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Explain the M and M+2 peaks. [1]</span>

**The relative abundance of M : M+2 is 3 : 1 (100 : 33), because chlorine has two isotopes, ³⁵Cl and ³⁷Cl; the M+2 peak is the molecular ion containing ³⁷Cl.** [1] 比例 **和** 同位素都要写。

来源：〔9701/23 M/J 2022 Q5(b)(ii)；9701/22 Mar 2025 Q1(d)(i)〕

**The abundance of M+2 is also 3.4, because ⁷⁹Br : ⁸¹Br is about 1 : 1.** [1]〔9701/22 Mar 2023 Q4(d)(ii)〕

**D is H–C≡C–Cl.** [1]〔9701/22 Mar 2025 Q1(d)(ii)〕
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Give the formulae of the molecular ions. [2]</span>

| Peak | Ions |
|---|---|
| CF₂ClBr, 164 | **(CF₂³⁵Cl⁷⁹Br)⁺** [1] |
| 166 | **(CF₂³⁷Cl⁷⁹Br)⁺ AND (CF₂³⁵Cl⁸¹Br)⁺** [1] |
| 168 | (CF₂³⁷Cl⁸¹Br)⁺，题目给出 |

来源：〔9701/21 M/J 2023 Q3(f)〕中间的峰有 **两种** 离子，漏一种就没有这一分。

**2-Bromo-3-methylbutane, 150 and 152**　画两遍完整结构，一个标 **⁷⁹Br** [1]，一个标 **⁸¹Br** [1]，都加括号和 **+**。〔9701/24 O/N 2025 Q4(a)(vi)〕
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 [M+2]</span>

**CH₃Cl，M⁺ 50，18.0 %，问 52。** 18.0 ÷ 3 = **6.0 %**。4.5 % 是误用 25 % 乘出来的，18.0 % 是 Br 的情形。〔9701/12 M/J 2025 Q40，B〕
</div>

---

## What the spectra show — 每类物质看到什么

<div class="box extension" markdown="1">
<span class="label">SPECTRUM TABLES ｜ 谱图表怎么读</span>

别的主题按物质列试管现象，本章按物质列谱图特征。最后一列标明依据。

- <span class="t ms">MS</span> P2 评分标准给过分，后面是题号。
- <span class="t p1">P1</span> P1 官方答案涉及。　<span class="t p1">题干</span> 题目自己给出的数据。
- <span class="t non">非MS</span> 十年真题没有给过评分标准，取自 Coursebook 或 SME。
- <span class="t inf">非MS 推导</span> 资料没有直接写，由数据表或原子质量推出。
</div>

#### Infrared — each class of compound

| Compound | Absorptions / cm⁻¹ | 依据 |
|---|---|---|
| alkane | 2850–2950 C–H，此外 1500 以上没有别的 | <span class="t non">非MS</span> 数据表；<span class="t p1">P1</span> 9701/12 Mar 2022 Q40，B 的 C |
| alkene | 1500–1680 C=C；3000–3100 =C–H | <span class="t ms">MS</span> 9701/22 Mar 2018 Q4(c)(ii)；9701/22 Mar 2020 Q3(d)(iii) |
| 含 C≡C 的分子 | 2150–2250 C≡C | <span class="t ms">MS</span> 9701/22 Mar 2021 Q3(c) |
| halogenoalkane | C–Cl 约 730；C–Br 500–600 | <span class="t p1">题干</span> 9701/22 O/N 2019 Q4(e)(i)；9701/22 Mar 2020 Q3(d)(iii) |
| alcohol | **broad** 3200–3600 O–H；1040–1300 C–O | <span class="t ms">MS</span> 9701/23 M/J 2024 Q5(c)；9701/21 O/N 2019 Q4(c)(v) |
| aldehyde、ketone | **strong, sharp** 1670–1740 C=O，无 O–H | <span class="t ms">MS</span> 9701/21 M/J 2020 Q6(e)；<span class="t p1">P1</span> 9701/12 M/J 2018 Q30，C |
| carboxylic acid | **very broad** 2500–3000 O–H；1670–1740 C=O；C–O | <span class="t ms">MS</span> 9701/21 O/N 2025 Q3(e)(ii)；9701/22 Mar 2020 Q3(d)(iii) |
| ester | 1710–1750 C=O；1040–1300 C–O，无 O–H | <span class="t ms">MS</span> 9701/22 Mar 2024 Q4(c)(ii) |
| nitrile | **sharp** 2200–2250 C≡N | <span class="t ms">MS</span> 9701/22 Mar 2023 Q4(d)(i) |
| hydroxynitrile | C≡N 加 broad O–H | <span class="t ms">MS</span> 9701/22 Mar 2019 Q3(d) |
| primary amine | 3300–3500 N–H | <span class="t non">非MS</span> Coursebook Figure 18.7, p. 360 |
| amide | 1640–1690 C=O；3300–3500 N–H | <span class="t non">非MS</span> 数据表，十年没有考过谱图 |
| carbonyl dichloride | 1670–1740 C=O，无 C–H | <span class="t ms">MS</span> 9701/22 O/N 2018 Q3(c)(ii)；9701/22 O/N 2018 Q3(c)(iii) |

#### Mass spectrum — ions worth knowing

| *m/e* | Ion | 说明 | 依据 |
|---|---|---|---|
| 15 | CH₃⁺ | 断开末端 methyl | <span class="t non">非MS</span> Coursebook Table 3.2 |
| 17 | OH⁺ | 含 –OH 时可能出现 | <span class="t p1">P1</span> 9701/13 M/J 2025 Q40，A |
| 28 | CO⁺ 或 C₂H₄⁺ | | <span class="t non">非MS</span> Coursebook Table 3.2 |
| 29 | C₂H₅⁺ | aldehyde 也可能给 CHO⁺ | <span class="t ms">MS</span> 9701/21 M/J 2022 Q4(d)；CHO⁺ <span class="t inf">非MS 推导</span> |
| 31 | CH₂OH⁺ 或 CH₃O⁺ | primary alcohol；methyl ester | <span class="t non">非MS</span> SME p. 4；<span class="t p1">P1</span> 9701/13 M/J 2025 Q40，A |
| 43 | C₃H₇⁺ 或 CH₃CO⁺ | propyl；methyl ketone | <span class="t ms">MS</span> 9701/21 O/N 2025 Q4(c)(ii)；<span class="t p1">P1</span> 9701/12 M/J 2022 Q40，D |
| 45 | COOH⁺ | carboxylic acid | <span class="t ms">MS</span> 9701/22 M/J 2022 Q6(c)(ii) |
| 57 | C₄H₉⁺ 或 C₂H₅CO⁺ | butyl；ethyl ketone | <span class="t ms">MS</span> 9701/24 M/J 2025 Q6(c)(iii)；9701/21 M/J 2022 Q4(d) |
| 71，85 | C₅H₁₁⁺，C₆H₁₃⁺ | alkane 每隔 14 一根 | <span class="t non">非MS</span> SME p. 3 |
| 79，81 | ⁷⁹Br⁺，⁸¹Br⁺ | 等高 | <span class="t non">非MS</span> SME《M+1 & M+2》p. 5 |
| M−15 | 失去 CH₃ | 74 − 15 = 59 | <span class="t ms">MS</span> 9701/22 M/J 2024 Q5(a)(ii) |
| M−18 | 失去 H₂O | alcohols | <span class="t non">非MS</span> SME p. 4 |
| M−45 | 失去 COOH | 116 − 45 = 71 | <span class="t ms">MS</span> 9701/22 M/J 2022 Q6(c)(ii) |

---

## 常考考点／题型／套路 — Paper 1 + Paper 2 {.examhead}

<div class="box exam" markdown="1">
<span class="label">EXAM MAP ｜ 2015–2025 真题怎么分布（去整卷重复，58 道 P1、81 个 P2 小问共 142 分）</span>

| Main skill | P1 questions | P2 parts | P2 marks |
|---|---|---|---|
| 22.1.1 read a spectrum | **33** | **25** | **47** |
| 22.1.1 compare two spectra, monitor | 1 | 19 | 37 |
| 22.2.5 [M+1]⁺ and carbon number | 7 | 10 | 17 |
| 22.2.2 relative atomic mass | 10 | 9 | 15 |
| 22.2.4 fragments | 1 | 6 | 12 |
| 22.2.6 [M+2]⁺, Cl and Br | 2 | 6 | 8 |
| 22.2.3 molecular ion | 0 | 5 | 5 |
| 22.2.1 *m/e* and isotopes | 4 | 1 | 1 |

按每题的主要考法归类，跨小条的题只计一次。**红外占 P2 的 59 %。** 2022 年起，几乎每份 P1 的最后一题都来自本章。

**原题会重考**　58 道 P1 中有 3 组跨年重复，涉及 6 题：9701/12 M/J 2018 Q30，C 与 9701/12 Mar 2023 Q38，C，9701/12 O/N 2018 Q30，C 与 9701/11 O/N 2023 Q39，C，9701/12 M/J 2019 Q2，B 与 9701/12 O/N 2023 Q40，B。
</div>

<div class="box exam" markdown="1">
<span class="label">PAPER 1 MCQ TRAPS ｜ 2015–2025 真题变式与干扰项（按官方答案键核对）</span>

**1. 3000 附近的峰**

- 窄而尖是 **C–H**，宽到 2500 是 **acid O–H**。

**2. 先排除**

- 没有 1700 的尖峰，aldehyde、ketone、acid、ester 一次全部排除。

**3. 除以 100 还是总和**

- 先把丰度加一遍。不是 100 就除以总和。

**4. 合金与杂质**

- 只用目标元素自己的峰。

**5. [M+1] 与 [M+2]**

- [M+1] 数 **C**，[M+2] 认 **halogen**。
</div>

<div class="box exam" markdown="1">
<span class="label">PAPER 2 ROUTINES ｜ 看到问法立刻套（核心英文得分句见上方各绿框）</span>

**A. Identify the compound from its IR spectrum**

- **range + bond + 有或没有**，再写 compound。

**B. Two differences between the spectra**

- 一条写消失，一条写出现，各带 range 与 bond。只写 1500 以上的，除非题目没有限制。

**C. Number of carbon atoms**

- 公式、代入、小数、取整，四行写全。

**D. Suggest the formula of the fragment**

- 化学式加 **+**。写完把相对原子质量加一遍。

**E. Explain the M+2 peak**

- 比例，两种同位素，哪根含哪种。
</div>

<div class="box tip" markdown="1">
<span class="label">LAST-MINUTE NON-NEGOTIABLES ｜ 本章考前必查 12 句</span>

1. C=O **1700**，strong, sharp。
2. Alcohol O–H **3200–3600**，broad；acid O–H **2500–3000**，very broad。
3. C≡N **2200–2250**；C=C **1500–1680**。
4. Ester　**C=O AND C–O**，无 O–H。
5. 写 range，也写 bond。
6. Aᵣ = Σ(mass × abundance) ÷ **Σ(abundance)**。
7. M⁺ 的 *m/e* = **Mᵣ**。
8. n = 100 × [M+1] ÷ **(1.1 × M)**。
9. Cl **3 : 1**，Br **1 : 1**。
10. Fragment ion 必须带 **+**。
11. 2+ 离子的 *m/e* 减半。
12. 丢掉的中性部分 **不出峰**。
</div>

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS COVERAGE SELF-CHECK ｜ 考纲 7/7 覆盖核对</span>

- ✅ **22.1.1** functional groups from IR（Figures 22.1–22.4）
- ✅ **22.2.1** *m/e* and isotopes（Figures 22.5、22.6）　✅ **22.2.2** Aᵣ
- ✅ **22.2.3** molecular ion　✅ **22.2.4** fragments（Figures 22.7–22.9）
- ✅ **22.2.5** [M+1]⁺　✅ **22.2.6** [M+2]⁺（Figure 22.10）
</div>

<div class="box extension" markdown="1">
<span class="label">SOURCE AUDIT ｜ 资料与核对范围</span>

考纲 2025–2027 p. 38、p. 90。Coursebook pp. 41–46、360–361。SME Topic 22 五篇。真题按 topics 含 22.1 或 22.2 提取，合并相同整卷后 139 条，逐题读题面、选项与评分点，谱图核对原页。9701/22 M/J 2024 Q5(a)(i) 等 4 个小问的 MS 文字来自题库收录的外部版评分标准。记录见 `C22_questions.tsv`、`C22_ms_harvest.md`。P1 只有选项来自官方答案，理由为讲解。
</div>
