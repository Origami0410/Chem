# 主题 21　Organic Synthesis 有机合成 <span class="sub">CIE AS Chemistry 9701 ｜ 复习笔记 ｜ 考纲 2025–2027 ｜ English-primary, 中文串讲逻辑</span>

<hr class="h1rule">

<style>
.t{display:inline-block;font-size:8.2pt;line-height:1.35;padding:0 4pt;border-radius:3px;border:1px solid;font-weight:bold;white-space:nowrap}
.t.ms{color:#187a36;background:#e6f4ea;border-color:#1e8e3e}
.t.p1{color:#1a67d2;background:#e8f0fe;border-color:#1a73e8}
.t.non{color:#b06000;background:#fef7e0;border-color:#f9ab00}
.t.inf{color:#5f6368;background:#f1f3f4;border-color:#80868b}
@media screen and (max-width:600px){table{display:block;overflow-x:auto}code{white-space:normal;overflow-wrap:anywhere}img{max-width:100%;height:auto}}
</style>

<style>figure img[src*="routes"], figure img[alt^="Reaction map"] { max-width: 100%; border: none; padding: 0; }</style>

<div class="box extension" markdown="1">
<span class="label">HOW TO READ THIS NOTE　怎么读这份笔记</span>

正文以英文为主，definition、standard answer、term、formula 与反应条件保留英文，中文负责串因果链、做横向对比与点破高频陷阱。

- **【SYLLABUS 21.1】**　2025–2027 考纲明确要求的 learning outcomes（1 节、3 条）。
- **【MS 万能背诵方案】**　把 2015–2025 Paper 2 的给分措辞合成一条连贯的英文答案，框内列出全部来源。合成句供背诵，不是某一份 MS 的逐字引文。
- **【CORRECTED】**　SME 不配平或写错的地方，用原子守恒、考纲和 MS 核对后改正。
- **【TIP / COMMON ERROR】**　P1 干扰项和 P2 容易漏掉的字眼。
- **【现象表】**　官能团检验总表，按物质逐行标依据，**非MS** 表示评分标准没有给过这一句。

**只给你 propanal 一种有机原料，怎样得到 propyl propanoate？** [3]

ester 要一个 acid 和一个 alcohol，propanal 正好在两者中间。**分成两份**，一份 NaBH₄ 还原，一份 K₂Cr₂O₇ 氧化，再用 conc. H₂SO₄ 合起来。〔9701/22 O/N 2022 Q3(d)〕

本章没有新反应。每个反应的细节在主题 14–19，这里只练 **怎样接起来**。
</div>

<figure>
<img src="figs/routes.png" width="780" alt="Reaction map linking alkanes alkenes halogenoalkanes alcohols aldehydes ketones acids esters nitriles amines and hydroxynitriles">
<figcaption>Figure 21.1 — AS 全部有机转化的路线图（自绘）。颜色表示 type of reaction。hydroxynitrile 与 nitrile 一样，用 H₂SO₄(aq) 或 HCl(aq) reflux 水解，得 hydroxycarboxylic acid。热浓 KMnO₄ 断开 C=C 没有画在图上，产物见主题 14。</figcaption>
</figure>

<div class="box definition" markdown="1">
<span class="label">MASTER TABLE ｜ 拿到路线题，先问三件事</span>

| 先问 | 看到什么 | 马上想到 |
|---|---|---|
| **1. C 的数目变了吗？** | **+1** | C–X + **KCN in ethanol**，或 C=O + **HCN / KCN** |
| | +2 | 两处 C–X 都换成 CN |
| | 变少 | **hot concentrated acidified KMnO₄** 断 C=C，或 iodoform |
| | 相加 | **ester**，acid 与 alcohol 相连 |
| **2. 官能团在哪个 C 上？** | 从 C1 移到 C2 | **先 elimination 或 dehydration，再 addition** |
| | 相邻两个 C 都有 | 先得 alkene，再 **Br₂** 或 **cold KMnO₄** |
| **3. 别的基团要不要保留？** | 保留 C=C | 不用 H₂/Ni、KMnO₄、HBr |
| | 只还原 C=O，不还原 COOH | **NaBH₄** |
</div>

---

## 21.1　Organic synthesis — 有机合成

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS 21.1 ｜ 全部 3 条</span>

- **21.1.1** for an organic molecule containing **several functional groups**　(a) **identify** organic functional groups using the reactions in the syllabus，(b) **predict** properties and reactions
- **21.1.2** **devise multi-step synthetic routes** for preparing organic molecules using the reactions in the syllabus
- **21.1.3** **analyse** a given synthetic route in terms of **type of reaction** and **reagents** used for each step of it, and **possible by-products**
</div>

### 21.1.1　One molecule, several groups — 谁反应，谁不动

| Reagent | C=C | R–X | R–OH | –CHO | ketone | –COOH | ester | R–CN |
|---|---|---|---|---|---|---|---|---|
| **HBr(g)** | **✓** 加成 | ✗ | **✓** → Br | ✗ | ✗ | ✗ | ✗ | ✗ |
| **Br₂ in the dark** | **✓** | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ | ✗ |
| **H₂ / Ni** | **✓** | ✗ | ✗ | （✓） | （✓） | ✗ | ✗ | A2 |
| **hot K₂Cr₂O₇/H⁺** | ✗ | ✗ | 1° → COOH，2° → C=O，**3° ✗** | **✓** → COOH | ✗ | ✗ | ✗ | ✗ |
| **Tollens' / Fehling's** | ✗ | ✗ | ✗ | **✓** | ✗ | ✗ | ✗ | ✗ |
| **NaBH₄** | ✗ | ✗ | ✗ | **✓** → 1° | **✓** → 2° | ✗ | ✗ | ✗ |
| **LiAlH₄** | ✗ | — | ✗ | **✓** | **✓** | **✓** → 1° | — | — |
| **Na** | ✗ | — | **✓** H₂ | ✗ | ✗ | **✓** H₂ | ✗ | ✗ |
| **Na₂CO₃** | ✗ | ✗ | ✗ | ✗ | ✗ | **✓** CO₂ | ✗ | ✗ |
| **PCl₅ / SOCl₂** | ✗ | ✗ | **✓** → Cl | — | — | — | ✗ | ✗ |
| **HCN / KCN** | ✗ | — | ✗ | **✓** | **✓** | ✗ | ✗ | ✗ |
| **NaOH(aq), heat** | ✗ | **✓** → OH | ✗ | — | — | **✓** salt | **✓** | **✓** |
| **H₂SO₄(aq), heat** | — | ✗ | ✗ | ✗ | ✗ | ✗ | **✓** | **✓** |
| **conc. H₂SO₄, heat** | — | ✗ | **✓** → C=C | — | — | 与 OH 成酯 | — | — |

“—” 表示能否反应不在 AS 考纲内。H₂/Ni 能把 aldehyde 和 ketone 还原成 alcohol，条件比加成 C=C 更剧烈，题目偶尔用到。〔9701/11 M/J 2017 Q30，B；9701/11 O/N 2015 Q27，D〕

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Name the functional groups; choose a selective reagent. [1 each]</span>

**V contains an ester AND a carbonyl / ketone AND a C=C / alkene.** [1]　ester 里的 C=O 不能再报成 ketone。〔9701/21 M/J 2024 Q6(a)(iv)〕

**T reduces C=O AND C=C: it is the reducing agent for both groups.** [1]〔9701/21 M/J 2024 Q6(b)(i)〕

**U reduces only the ketone; C=C and the ester remain, so U is NaBH₄.** [1]〔9701/21 M/J 2024 Q6(b)(ii)〕
</div>

<figure>
<img src="figs/sel.png" width="330" alt="Selective oxidation then reduction of a molecule with aldehyde ketone and alkene groups">
<figcaption>Figure 21.2 — X 先 mild oxidising agent，再 NaBH₄（9701/11 M/J 2019 Q28，A）。第一步 <strong>CHO → CO₂H</strong>。第二步 <strong>COCH₃ → CH(OH)CH₃</strong>，CO₂H 和 C=C 都不动。</figcaption>
</figure>

<figure>
<img src="figs/hbr.png" width="330" alt="Diene alcohol with excess hydrogen bromide">
<figcaption>Figure 21.3 — Excess dry HBr（9701/12 Mar 2020 Q26，C）。三处都反应，<strong>OH 换成 Br</strong>，两个 C=C 各加一个 HBr，<strong>H 加到 H 多的 C 上</strong>，Br 都在 tertiary C。〔9701/12 M/J 2015 Q21，C 同理〕</figcaption>
</figure>

<figure>
<img src="figs/citral.png" width="330" alt="Reaction scheme of citral with hydrogen then hot acidified manganate(VII)">
<figcaption>Figure 21.4 — Citral（9701/11 M/J 2017 Q30，B）。先 excess H₂/Ni，两个 C=C 都饱和，热 KMnO₄ 就 <strong>没有 C=C 可断</strong>，C 链完整，端基氧化成 <strong>CO₂H</strong>。次序反过来会得到 C 和 D 那样的碎片。</figcaption>
</figure>

<figure>
<img src="figs/santonin.png" width="170" alt="Structure of santonin">
<figcaption>Figure 21.5 — Santonin（9701/11 O/N 2022 Q29，D）。warm dilute H₂SO₄ 打开 ester 环，得 <strong>1 COOH + 1 OH</strong>。cold dilute KMnO₄ 把两个 C=C 变成 <strong>4 个 OH</strong>。与 Na 反应的 H 共 <strong>6</strong> 个，ketone 不算。</figcaption>
</figure>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 多官能团分子</span>

| 问法 | 答案与理由 | Source |
|---|---|---|
| strobilurin，H₂SO₄(aq)，再 H₂/Ni | methyl ester → **COOH**，三个 C=C 饱和，**COOH 不被 H₂/Ni 还原** | 9701/11 O/N 2016 Q23，A；9701/12 Mar 2021 Q23，A |
| 环酮醛，excess NaBH₄，再 conc. H₂SO₄，只得一种 C₇H₁₀ | 2 和 3。1 的 ring OH 两侧不等价，得两种 | 9701/11 O/N 2015 Q38，C；9701/12 O/N 2019 Q40，C |
| 2-bromooctane、octan-2-ol、oct-1-ene 加三种试剂 | 见下框 | 9701/22 M/J 2024 Q4(c) |
</div>

<figure>
<img src="figs/c7.png" width="300" alt="Three cyclic keto aldehydes">
<figcaption>Figure 21.6 — 三个 keto-aldehydes（9701/11 O/N 2015 Q38，C）。还原得两个 OH，脱两次水。CH₂OH 那侧只有一种脱法，环上的 OH 要看 <strong>两边是否等价</strong>，2 对称，3 有一侧不能再放 C=C。</figcaption>
</figure>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Complete the table; write × if no reaction occurs. [3]</span>

| Reagent | 2-bromooctane | octan-2-ol | oct-1-ene |
|---|---|---|---|
| **Br₂(l) in the dark** | × | （题目已给 ×） | **orange / brown to colourless** |
| **PCl₅(s)** | （题目已给 ×） | **steamy fumes** | × |
| **AgNO₃(aq)** | **cream / off-white precipitate** | × | （题目已给 ×） |

六格全对 3 分，4–5 格 2 分，2–3 格 1 分。**× 也占分，不能留空。**

来源：〔9701/22 M/J 2024 Q4(c)〕
</div>

### 21.1.2–21.1.3　Changing the functional group — C 数不变的两步路线

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — State reagents, conditions and type for each step. [1–2 each]</span>

| Conversion | Answer in the mark scheme | Source |
|---|---|---|
| CH₃CH₂CO₂H → CH₃CH₂CH₂OH | **reduction** [1]，**LiAlH₄** [1] | 9701/22 O/N 2015 Q4(b)(iv) |
| alkene → dibromide → diol | **Br₂ (in the dark)** [1]，**NaOH(aq) + heat** [1] | 9701/23 M/J 2024 Q5(b)(i) |
| ClCH₂CH₂CH₂Cl → diol → HOOCCH₂COOH | **NaOH(aq) AND heat** [1]，**acidified potassium dichromate(VI) AND heat under reflux** [1] | 9701/21 M/J 2025 Q5(d)(i) |
| propanal → propan-1-ol → 1-iodopropane，NaBH₄，再 red P + I₂ | **reduction** [1]，**substitution** [1] | 9701/21 O/N 2021 Q3(c)(ii) |
| benzene → cyclohexane | **H₂ / hydrogen** [1] | 9701/22 O/N 2025 Q3(e)(i) |

一格只值 1 分时，reagent 与 conditions **两个都要写**，少一个就是 0 分。
</div>

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — 移动或增加一个基团，都先经过 alkene</span>

| Start → Target | Step 1 | Step 2 | Source |
|---|---|---|---|
| propan-1-ol → **propan-2-ol** | conc. H₂SO₄, heat | **steam + H₃PO₄** | 9701/13 M/J 2023 Q29，C |
| propan-2-ol → **2-chloropropane** | conc. H₃PO₄ | **HCl** | 9701/12 Mar 2025 Q33，C |
| propan-1-ol → **CH₃CHBrCH₂Br** | hot Al₂O₃ | **Br₂** | 9701/12 M/J 2025 Q36，D |
| 2-bromopropane → **1,2-dibromopropane** | **ethanolic NaOH**, reflux | **Br₂(l)**, r.t. | 9701/11 M/J 2024 Q31，D |
| 1-bromopropane → 1,2-dibromopropane | **elimination** | **addition** | 9701/13 M/J 2020 Q27，B |
| cyclohexanol → **cyclohexane-1,2-diol** | Al₂O₃, heat；**dehydration** | cold dilute KMnO₄/H₂SO₄；**oxidation** | 9701/13 M/J 2023 Q38，A；9701/14 O/N 2025 Q33，A |
| propene → propan-2-ol | HI，**addition** | KOH(aq)，**substitution** | 9701/11 O/N 2018 Q23，B |
| 1-methylcyclohexene → 1-methylcyclohexanol | HBr | **aqueous NaOH**，不是 ethanolic | 9701/12 O/N 2024 Q29，A |
| citric acid → tricarballylic acid | **conc. H₂SO₄** | **H₂ / Ni**。LiAlH₄ 会还原 COOH | 9701/11 O/N 2017 Q25，A；9701/12 Mar 2023 Q33，A |
| propanoic acid → propene | **LiAlH₄** | **conc. H₂SO₄** | 9701/12 O/N 2023 Q33，A |
| 1-bromopropane → propanoic acid | NaOH(aq)，nucleophilic **substitution** | **oxidation** | 9701/11 O/N 2022 Q30，A |
| HOCH₂CH=CHCH₂OH → HO₂CCOCH₂CO₂H | **steam + conc. H₂SO₄** | hot acidified KMnO₄ | 9701/12 Mar 2016 Q23，C |

最后一行的次序不能换。先氧化会断开 C=C，或者没有第三个 OH 可以变成 C=O。
</div>

propanoic acid → propan-1-ol → propene，再加 steam/H₃PO₄，主产物是 **propan-2-ol**，回不到 propan-1-ol。〔9701/12 Mar 2024 Q28，D〕

### 21.1.2–21.1.3　Adding one carbon — KCN 或 HCN

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — 先看起始物是 C–X 还是 C=O</span>

| Start → Target | Route | Source |
|---|---|---|
| CH₃CH₂CH₂Br → **butanoic acid** | **KCN in ethanol** → butanenitrile → **HCl(aq)** | 9701/11 M/J 2017 Q26，C；9701/12 O/N 2024 Q30，C；9701/13 M/J 2017 Q29，A；9701/13 M/J 2020 Q23，A；9701/13 M/J 2018 Q28，D；9701/11 M/J 2021 Q30，D |
| 同一条路线，types | nucleophilic **substitution**，**hydrolysis** | 9701/12 O/N 2021 Q24，C |
| CH₃CH₂I、CH₃CH₂Br → **propanoic acid** | KCN in ethanol → **H₂SO₄(aq)** 或 HCl(aq) | 9701/11 O/N 2015 Q25，D；9701/11 O/N 2023 Q32，D；9701/12 Mar 2024 Q37，D |
| BrCH₂CH₂Br → **butanedioic acid** | KCN(alcoholic) → H₂SO₄(aq)，**C +2** | 9701/12 M/J 2015 Q23，C |
| methylbut-2-ene → **2,2-dimethylbutanoic acid** | HBr → KCN in ethanol → acid | 9701/13 M/J 2023 Q35，A |
| ethanol → bromoethane → **propanenitrile** | 两步都是 nucleophilic substitution | 9701/11 M/J 2022 Q26，C |
| ethanol → **CH₃CH(OH)CO₂H** | 氧化并 **distil** → HCN/KCN → 水解 | 9701/11 M/J 2016 Q39，B |
| propan-1-ol → **CH₃CH₂CH(OH)CN** | K₂Cr₂O₇/H⁺，immediately **distil** → HCN/KCN | 9701/14 M/J 2025 Q34，C |
| propanone → **(CH₃)₂C(OH)COOH** | HCN → acid hydrolysis | 9701/11 M/J 2024 Q36，D |
| ethanal → 环状二酯，C₃H₄O₂ | HCN/NaCN → H₂SO₄(aq) → conc. H₂SO₄ | 9701/12 M/J 2018 Q28，B |
| propanenitrile → **propan-1-ol** | HCl(aq) → **LiAlH₄**，C 数不变 | 9701/12 M/J 2021 Q29，B |
| (CH₃)₃CCN → **dimethylpropan-1-ol** | H⁺(aq) → LiAlH₄，**primary** | 9701/11 O/N 2024 Q38，C |
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Two syntheses of pyruvic acid, CH₃COCOOH [4]</span>

| | From propene | From ethanal |
|---|---|---|
| first step | Br₂（题目给出） | **HCN and KCN, or NaCN with H₂SO₄** [1] |
| second step | **NaOH(aq)** [1]，得 CH₃CH(OH)CH₂OH | **dilute HCl or H₂SO₄** [1]，得 lactic acid |
| third step | **acidified K₂Cr₂O₇** | **acidified K₂Cr₂O₇**，两格合给 [1] |

来源：〔9701/22 O/N 2023 Q4(b)(iii)〕

从 propene 出发 C 数不变，靠 **相邻两个 C 各得一个 OH**。从 ethanal 出发要多一个 C，靠 **HCN**。
</div>

### 21.1.2–21.1.3　Making and breaking esters

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Devise a route to propyl propanoate from propanal only. [3]</span>

1. **One portion of propanal: NaBH₄, giving propan-1-ol.** [1]
2. **A second portion: acidified K₂Cr₂O₇ (heat under reflux), giving propanoic acid.** [1]
3. **Heat the two products with a concentrated H₂SO₄ catalyst.** [1]

来源：〔9701/22 O/N 2022 Q3(d)〕 每一步都要写 **reagent AND product**。
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — An ester from one alkene [3]</span>

**C, (CH₃)₂CHCH=CH₂**，一份加 HBr，再 **NaOH(aq)** [1] 得 secondary alcohol J。另一份用 **hot concentrated acidified KMnO₄** [1] 断开 C=C，得 methylpropanoic acid G 与 CO₂。J + G，**conc. H₂SO₄ catalyst** [1]。

来源：〔9701/21 O/N 2023 Q4(d)〕

**S, C₄H₉COOH + T → U**　T 是 **ethanol** [1]，U 是 **ethyl 2-methylbutanoate** [1]。〔9701/22 Mar 2024 Q4(c)(iii)〕
</div>

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 酯的路线</span>

| 问法 | 答案与理由 | Source |
|---|---|---|
| butanal 分两份，NaBH₄ 与 Cr₂O₇²⁻/H⁺，再成酯 | **CH₃(CH₂)₂CO₂(CH₂)₃CH₃**，两侧都是 4 个 C | 9701/13 M/J 2016 Q22，B |
| C₂H₅CO₂CH₂CH₂CH₃，只用一种原料 Z | propan-1-ol 或 propanal。propanone 不行 | 9701/12 M/J 2018 Q40，B |
| propanenitrile → X → Y，X + Y → propyl propanoate | **HCl(aq)** 得 acid，**LiAlH₄** 得 alcohol | 9701/12 O/N 2022 Q37，B |
| C₅H₁₂O → Y，+ butan-2-ol | Y 是 pentanoic acid，**CH₃(CH₂)₃CO₂CH(CH₃)CH₂CH₃** | 9701/13 M/J 2015 Q25，A |
| propanoic acid → P，+ methanoic acid → Q | P propan-1-ol，Q **propyl methanoate** | 9701/12 M/J 2025 Q34，B |
| ethyl propanoate + NaOH(aq)，取 alcohol，+ methylpropanoic acid | **ethyl methylpropanoate** | 9701/11 M/J 2018 Q27，A |
| ethyl butanoate 水解，再 hot KMnO₄ | butanoic acid 与 **ethanoic acid**，ethanol 被氧化 | 9701/11 O/N 2017 Q30，C |
</div>

### 21.1.2　Working backwards — 从产物倒推

<figure>
<img src="figs/oxo.png" width="260" alt="Two-step synthesis of 3-oxobutanoic acid with three possible starting materials">
<figcaption>Figure 21.7 — 3-Oxobutanoic acid 的 X（9701/11 O/N 2018 Q39，A，三个都行）。倒推一步，Y 是 <strong>CH₃CH(OH)CH₂–</strong> 连 COOH、CHO 或 CH₂OH。再倒推，C2 上的 OH 来自 <strong>C=C + steam</strong> 或 <strong>C–X + NaOH(aq)</strong>。</figcaption>
</figure>

- **1-Bromo-1-methylcyclohexane 的来源**　1-methylcyclohexanol、1-methylcyclohexene、methylidenecyclohexane + HBr，**三个都行**。〔9701/11 M/J 2015 Q39，A〕
- **2-Hydroxybutanenitrile**　拆掉 HCN 得 propanal，再拆掉氧化得 **propan-1-ol**。〔9701/12 O/N 2016 Q27，C〕
- **C₃H₆O₃ 氧化得 HO₂CCOCO₂H，NaBH₄ 还原得 glycerol**　HOCH₂CH(OH)CHO 与 HOCH₂COCH₂OH。3-hydroxypropanoic acid 不被 NaBH₄ 还原。〔9701/12 Mar 2016 Q40，C〕
- **Coniine**　把环上两根 C–N 换回 C–Br，**1,5-dibromooctane**。〔9701/11 M/J 2015 Q24，D〕

<div class="box tip" markdown="1">
<span class="label">COMMON ERROR — P1 哪几条路线能得到指定产物</span>

| Target | 可行 | 不可行 | Source |
|---|---|---|---|
| propanoic acid | CH₃CH₂CO₂Na + dilute H₂SO₄ | but-2-ene + 热浓 KMnO₄ 与 ethanol + Cr₂O₇²⁻ 都得 **ethanoic acid** | 9701/11 O/N 2015 Q39，D |
| propanoic acid | **(CH₃)₂C=CHCH₂CH₃** + 热浓 KMnO₄ | propyl propanoate + NaOH 得 **salt** | 9701/12 Mar 2020 Q27，A |
| propanoic acid，一步 | propanenitrile，ethyl propanoate | ethanenitrile，propyl ethanoate | 9701/11 O/N 2022 Q38，B |
| pentanoic acid | methyl pentanoate + HCl(aq)，C₄H₉CN + H₂SO₄(aq) | pentan-2-ol 得 ketone | 9701/12 O/N 2020 Q40，C |
| 2-chloro-2-methylpropane | methylpropene + HCl，2-methylpropan-2-ol + SOCl₂，methylpropane + Cl₂/UV | 三条都行，第三条是 **混合物之一** | 9701/12 O/N 2024 Q31，A |
</div>

### 21.1.3　Analysing a route — 顺着推，别漏产物

<div class="box example" markdown="1">
<span class="label">WORKED EXAMPLE — 一步一步写出中间体</span>

**C₄H₁₀ + Cl₂/sunlight 只得两种 C₄H₉Cl，都用 ethanolic KOH 得同一种 alkene Y**　X 是 methylpropane，Y 是 methylpropene，热浓 KMnO₄ 得 **CO₂ 与 CH₃COCH₃**。〔9701/13 M/J 2015 Q26，B〕

**Carbonyl + NaBH₄，再 Al₂O₃，计入 stereoisomers，哪个产物最多？**　butanone → butan-2-ol → but-1-ene、*cis*、*trans*-but-2-ene，**3 种**。〔9701/11 M/J 2017 Q20，B〕

**(CH₃)₂C=C(CH₃)CH₂CH₃ + cold KMnO₄，再 excess conc. H₂SO₄**　diol 脱两次水得 C₇H₁₂，其中一种是 ***cis*-2,3-dimethylpenta-1,3-diene**。〔9701/12 O/N 2017 Q24，B〕

**Ethene + steam，再 reflux with K₂Cr₂O₇**，与 but-2-ene + 热浓 KMnO₄，得到的都是 **ethanoic acid**。〔9701/11 O/N 2017 Q29，D〕
</div>

<div class="box standard" markdown="1">
<span class="label">MS 万能背诵方案 — Draw or name the intermediate. [1–2]</span>

- alkene P + HBr → Q，再 KCN 得 2-methylbutanenitrile。**Q is CH₃CHBrCH₂CH₃.** [1]〔9701/22 Mar 2024 Q4(b)(i)〕
- 1,2-dibromoethane + NaOH(aq) 得 **HOCH₂CH₂OH** [1]。+ NaOH in ethanol，消去一次得 **bromoethene** [1]。〔9701/22 O/N 2024 Q4(c)(i)〕
- Wittig 路线，G **C₂H₅CH₂OH** [1]，H **C₂H₅CH=CHC₂H₅** [1]。题目给出 Wittig 反应的规则，照样套用。〔9701/21 O/N 2021 Q3(c)(iii)〕
</div>

### 21.1.3　Possible by-products — 考纲点名的一项

| Step | By-product | 为什么 | 怎样减少 |
|---|---|---|---|
| alkane + X₂, UV | 多取代产物、异构体、少量更长的 alkane | **free-radical reactions are uncontrolled / further substitution occurs** [1]〔9701/22 Mar 2019 Q4(b)(iii)〕 | excess alkane，或改走 alcohol + SOCl₂ |
| alkene + HX | 少量 **minor isomer** | primary carbocation 也能形成，只是不稳定 | 选对称 alkene |
| RX + NaOH(aq) | alkene | OH⁻ 也是 base | aqueous，不用 ethanol |
| RX + ethanolic NaOH | alcohol；异构 alkenes | 同上；两侧都有 H | 高浓度、加热 |
| RX + NH₃ | secondary amine 等 | RNH₂ 也是 nucleophile | **excess NH₃** |
| 1° alcohol → aldehyde | carboxylic acid | aldehyde 继续被氧化 | **distil** as it forms |
| 2° alcohol 脱水 | 三种 alkenes | 两侧 H 都能失去，还有 *cis–trans* | — |
| acid + alcohol | 剩余的 acid 与 alcohol | **reversible** | excess 一种反应物 |
| SOCl₂、PCl₅ + ROH | SO₂、HCl；POCl₃ | 见主题 16 方程式 | SOCl₂ 的副产物都是 **gases**，容易分离 |
| C=O + HCN | 两种 optical isomers | planar C=O，两面进攻 | — |

最后一行在 P2 常单独问，两种 optical isomers **等量生成** 的答案见主题 17。

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ①／3 — SME 路线题的水解方程式不配平</span>

SME《Synthetic Routes》p. 2 对二腈的水解写 *+ 4H₂O + H₂SO₄ → … + 2(NH₄)₂SO₄*。左边只有 2 个 N、1 个 S，右边却有 4 个 N、2 个 S。应为 **一个 (NH₄)₂SO₄**。

**`NC–CH(OH)CH₂CH(OH)–CN + 4H₂O + H₂SO₄ → HO₂C–CH(OH)CH₂CH(OH)–CO₂H + (NH₄)₂SO₄`**

同页又说用 *concentrated hydrochloric acid* 水解 nitrile。考纲 19.2.3 是 **dilute acid**，MS 写 **HCl(aq)**。
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ②／3 — pressure 是 NH₃ 的条件，不是 KCN 的</span>

SME《Organic Synthesis》p. 3 说 nitrile 由 halogenoalkane *heated under pressure with KCN (ethanol)* 制得。**KCN in ethanol 只要 heat under reflux**，heated under pressure 是 **NH₃ in ethanol**，因为 NH₃ 是气体。同表把 nucleophile 举例为 *HCN*，应为 **CN⁻**。〔9701/22 M/J 2021 Q5(b)(iii)；9701/22 Mar 2021 Q3(d)(iv)〕
</div>

<div class="box corrected" markdown="1">
<span class="label">CORRECTED ③／3 — phosphoric(V) acid</span>

SME《Organic Synthesis》p. 2 把水合的催化剂写成 *phosphoric(VI) acid*。H₃PO₄ 中 P 是 +5，应为 **phosphoric(V) acid**。
</div>

### Ten years of P2 route questions — 路线图汇编

这些题的标签在别的主题，但考的就是路线分析。遮住右栏，自己写一遍。

| Route | Reagents and conditions in the mark scheme | Source |
|---|---|---|
| 1-bromobutane 出发的六步 | NaOH(aq)；ethanolic NaOH；KCN in ethanol；dilute H₂SO₄；K₂Cr₂O₇/H⁺ distil；K₂Cr₂O₇/H⁺ | 9701/21 O/N 2017 Q3(a) |
| 2-methylpropan-2-ol 与 bromide、alkene 互换 | conc. H₂SO₄ + NaBr；NaOH(aq)；conc. H₂SO₄；HBr | 9701/22 O/N 2017 Q4(a) |
| propan-1-ol → propene；→ 1-bromopropane | conc. H₂SO₄ 或 Al₂O₃, heat；KBr + conc. H₂SO₄, heat | 9701/22 M/J 2016 Q5(b) |
| ethanal → lactic acid；diol → lactic acid | HCN + NaCN；K₂Cr₂O₇/H⁺ reflux | 9701/22 Mar 2018 Q3(d)(ii) |
| ethene → ethanol → ethanal；RCl → RNH₂ | steam + conc. H₃PO₄；K₂Cr₂O₇/H⁺ warm, **distil**；NH₃, sealed tube | 9701/22 M/J 2020 Q5(a) |
| 1,3-dichloropropanone → citric acid | HCN + KCN；dilute H₂SO₄；**KCN in ethanol**；dilute H₂SO₄ | 9701/23 M/J 2021 Q4(c) |
| propanone → methacrylic acid | HCN/KCN；H₂SO₄(aq)；Al₂O₃ | 9701/22 Mar 2022 Q4(b)(iv) |
| 2-bromopropane 的三个反应 | NaOH(aq)；NH₃ in ethanol, pressure；NaOH in ethanol, heat | 9701/22 M/J 2022 Q5(a) |
| CH₃OH → CH₃Cl → CH₃CN | PCl₅ / SOCl₂ / PCl₃ + heat；**KCN in ethanol, heat** | 9701/24 M/J 2025 Q4(d)(iii) |
| propan-1-ol → 1-chloropropane → propene，再直接一步 | PCl₅ / SOCl₂；NaOH in **ethanol**, heat；conc. H₂SO₄ 或 Al₂O₃, heat | 9701/21 O/N 2025 Q4(a)(ii)；9701/21 O/N 2025 Q4(a)(iii)；9701/21 O/N 2025 Q4(a)(iv) |

---

## Observations — 官能团检验总表

<div class="box extension" markdown="1">
<span class="label">OBSERVATION TABLES ｜ 现象表怎么读</span>

21.1.1(a) 要求用反应鉴定官能团。每一行写一种官能团，最后一列标明依据。更细的逐物质清单在主题 14–19。

- <span class="t ms">MS</span> P2 评分标准给过分，后面是题号。
- <span class="t p1">P1</span> P1 官方答案涉及。　<span class="t p1">题干</span> 题目自己写出的现象。
- <span class="t non">非MS</span> 十年真题没有给过评分标准，取自 Coursebook 或 SME。
- <span class="t inf">非MS 推导</span> 资料没有直接写，由反应物和产物的颜色、状态推出。
</div>

#### Observations — hydrocarbons and halogenoalkanes

| Group | Test | What is seen | 依据 |
|---|---|---|---|
| **C=C** | Br₂(aq) 或 Br₂ in the dark | **orange / brown → colourless** | <span class="t ms">MS</span> 9701/22 M/J 2024 Q4(c)；9701/21 O/N 2022 Q4(a) |
| **C=C** | cold dilute acidified KMnO₄ | **pale purple → colourless** | <span class="t non">非MS</span> 教材 p. 314 |
| alkane | Br₂(aq) | **no change** | <span class="t ms">MS</span> 9701/21 M/J 2016 Q4(d) |
| **C–Cl** | AgNO₃(aq) in ethanol, warm | **white precipitate**，慢 | <span class="t ms">MS</span> 9701/21 O/N 2024 Q2(c)(iv) CHCl₃ |
| **C–Br** | 同上 | **cream / off-white precipitate** | <span class="t ms">MS</span> 9701/22 M/J 2024 Q4(c)；9701/22 Mar 2023 Q4(b)(i) |
| **C–I** | 同上 | **yellow precipitate**，最快 | <span class="t p1">题干</span> 9701/23 M/J 2022 Q4(b)(ii) |

#### Observations — oxygen compounds

| Group | Test | What is seen | 依据 |
|---|---|---|---|
| **–OH** | PCl₅(s) | **steamy fumes** | <span class="t ms">MS</span> 9701/22 M/J 2024 Q4(c) |
| **–OH** | Na(s) | **effervescence** | <span class="t ms">MS</span> 9701/21 M/J 2019 Q4(d)(ii) |
| **1°、2° alcohol** | acidified K₂Cr₂O₇, warm | **orange → green** | <span class="t ms">MS</span> 9701/23 M/J 2019 Q6(b)(iii) |
| **3° alcohol** | 同上 | **remains orange** | <span class="t ms">MS</span> 9701/23 M/J 2019 Q6(b)(iii) |
| **CH₃CH(OH)–，CH₃CO–** | alkaline I₂(aq), warm | **yellow precipitate** | <span class="t ms">MS</span> 9701/22 Mar 2025 Q4(a) |
| **–CHO，ketone** | 2,4-DNPH | **orange precipitate** | <span class="t ms">MS</span> 9701/21 M/J 2025 Q6(b) |
| **–CHO** | Tollens', warm | **silver mirror** | <span class="t ms">MS</span> 9701/22 Mar 2024 Q1(d)(iii) |
| **–CHO** | Fehling's, warm | **brick-red precipitate** | <span class="t ms">MS</span> 9701/22 M/J 2015 Q4(b)(i) |
| ketone | Tollens', warm | **no reaction** | <span class="t ms">MS</span> 9701/22 Mar 2024 Q1(d)(iii) |
| **–COOH** | Na₂CO₃(aq) | **effervescence** | <span class="t ms">MS</span> 9701/21 M/J 2022 Q4(b)(i) |
| ester | Na(s) | **no visible change** | <span class="t ms">MS</span> 9701/22 M/J 2019 Q5(c)(ii) |
| ester | 闻气味 | **sweet, fruity smell** | <span class="t non">非MS</span> SME p. 3；<span class="t p1">题干</span> 9701/22 Mar 2017 Q3(d)(i) |

#### Observations — nitrogen compounds

| Group | Test | What is seen | 依据 |
|---|---|---|---|
| **R–NH₂** | damp red litmus paper | red → **blue** | <span class="t non">非MS</span> SME p. 3 |
| **R–CN** | 没有简单的试管试验 | 看 IR，**2200–2250 cm⁻¹** | <span class="t non">非MS</span> SME p. 3 写 no official test；IR 见主题 22 |
| **R–CN** | NaOH(aq), boil | 放出 NH₃，damp red litmus → blue | <span class="t inf">非MS 推导</span> 产物见主题 19 |

---

## 常考考点／题型／套路 — Paper 1 + Paper 2 {.examhead}

<div class="box exam" markdown="1">
<span class="label">EXAM MAP ｜ 2015–2025 真题怎么分布（去整卷重复，63 道 P1、15 个 P2 小问共 31 分）</span>

| Main skill | P1 questions | P2 parts | P2 marks |
|---|---|---|---|
| +1 C, KCN or HCN routes | **19** | 1 | 4 |
| changing the functional group, two steps | **15** | 5 | **9** |
| selectivity and identification, 21.1.1 | 9 | 3 | 5 |
| ester routes | 7 | 3 | **8** |
| working backwards | 5 | 0 | 0 |
| following a given route | 4 | 3 | 5 |
| comparing single-step routes | 4 | 0 | 0 |

只统计标签含 21.1 的题。P2 里大量路线题挂在主题 15–19，汇编见上表。**增一个碳占 P1 的三成。**

**原题会重考**　63 道 P1 中有 4 组跨年重复，涉及 8 题。
</div>

<div class="box exam" markdown="1">
<span class="label">PAPER 1 MCQ TRAPS ｜ 2015–2025 真题变式与干扰项（按官方答案键核对）</span>

**1. 试剂对了，溶剂错了**

- NaOH**(aq)** 得 alcohol，**ethanolic** NaOH 得 alkene。
- **HCN** 不用于 C–X，**KCN in ethanol** 才对。

**2. 第二步得到盐**

- nitrile 或 ester 用 NaOH(aq)，得 RCOO⁻。目标写 *acid* 就选 HCl(aq)。

**3. 还原剂选错**

- COOH 只有 LiAlH₄。H₂/Ni 只管 C=C。

**4. 次序**

- 先断 C=C 还是先饱和，产物完全不同。

**5. 数碳**

- 每一步写一次 C 的数目，选项常只差一个 C。
</div>

<div class="box exam" markdown="1">
<span class="label">PAPER 2 ROUTINES ｜ 看到问法立刻套（核心英文得分句见上方各绿框）</span>

**A. Devise a route**

- 分点写，每步 **reagent, conditions, product**。
- 只给一种原料又要 ester，**split into two portions**。

**B. Reagents and conditions for step n**

- 先判断 type，再写 reagent，最后写 **heat / reflux / distil / in ethanol / under pressure**。

**C. Type of reaction**

- substitution、elimination、addition、oxidation、reduction、hydrolysis、condensation，七选一。

**D. Suggest why the yield is low**

- further substitution，reversible，mixture of isomers。
</div>

<div class="box tip" markdown="1">
<span class="label">LAST-MINUTE NON-NEGOTIABLES ｜ 本章考前必查 12 句</span>

1. +1 C　**C–X + KCN in ethanol**，**C=O + HCN/KCN**。
2. CN → COOH　**dilute acid, reflux**，hydrolysis。
3. OH → C=C　**conc. H₂SO₄ 或 Al₂O₃, heat**。
4. X → C=C　**NaOH in ethanol, heat**。
5. X → OH　**NaOH(aq), heat**。
6. C1 → C2　**先 alkene，再 addition**。
7. 相邻二醇　alkene + **cold dilute acidified KMnO₄**。
8. COOH → CH₂OH　**LiAlH₄** only。
9. CHO 停住　**distil**；COOH　**reflux**。
10. 单一原料制 ester　**two portions**。
11. NH₃　**in ethanol, heat under pressure**, excess。
12. 每步写 **reagent + conditions + product**。
</div>

<div class="box syllabus" markdown="1">
<span class="label">SYLLABUS COVERAGE SELF-CHECK ｜ 考纲 3/3 覆盖核对</span>

- ✅ **21.1.1(a)** 官能团检验总表，**(b)** 反应矩阵（Figures 21.2–21.6）
- ✅ **21.1.2** 两步互换、增碳、酯、倒推（Figures 21.1、21.7）
- ✅ **21.1.3** type、reagents、by-products
</div>

<div class="box extension" markdown="1">
<span class="label">SOURCE AUDIT ｜ 资料与核对范围</span>

考纲 CAIE 9701 2025–2027 p. 38。Coursebook 没有单独的 AS 合成章节，反应条件取自第 15–18 章。SME Topic 21 三篇全部阅读，《Organic Synthesis》pp. 8–9 的例题答案图在本地 PDF 中缺失。真题按 topics 含 21.1 提取，原始 95 条，合并相同整卷后 78 条，逐题读题面、选项与评分点，结构式题核对原页。路线汇编另引标签在主题 15–19 的题。路线图由 `map_c21.js` 绘制。逐题归类见 `C21_questions.tsv`，P2 评分原文见 `C21_ms_harvest.md`。P1 只有选项来自官方答案，排除理由为讲解。
</div>
