import json,re,collections,os,sys
S0=os.path.dirname(os.path.abspath(__file__))+'/'; R0=S0+'../../'
# 用法：python3 逐题对应.py <questions.jsonl 的路径>；重新生成 主题12_逐题分析.md
src=open(S0+'src_v3.txt',encoding='utf-8').read()
P={}
for l in '''a1|12.1.1|N₂ 的 strong triple bond，断键要很多能量，activation energy 高|very strong triple|
a2|12.1.1|N₂ 是 non-polar|N₂ molecules are non-polar|
a3|12.1.1|和 P₂、CO、O₂、Cl₂ 比活泼性：看键的强弱，看有没有 dipole|P≡P is weaker|改
a4|12.1.1|N≡N 是 1 σ + 2 π，N 是 sp，每个 N 一对 lone pair；dot-and-cross|2 个 π bonds|新
a5|12.1.3|N 和 S 在各种物质里的 oxidation number|HCN|改
b1|12.1.2|NH₃ 作 base：accepts a proton，lone pair 与 H⁺ 成 coordinate bond|forms a coordinate bond with H⁺|改
b2|12.1.2|NH₃ + H₂O ⇌ NH₄⁺ + OH⁻，weak base，H₂O 是 acid，pH > 7|⇌ NH₄⁺(aq) + OH⁻(aq)|
b3|12.1.2|NH₃(aq) 里有 NH₃、NH₄⁺、OH⁻，没有 NH₂⁻|没有 NH₂⁻|新
b4|12.1.2|NH₃ + acid → ammonium salt，acid 给 H⁺，不是 redox|the acid donates a proton|改
b5|12.1.2|铵盐的化学式，如 (NH₄)₂SO₄|写化学式要配平电荷|改
b7|12.1.2|NH₃ 使 damp red litmus 变蓝|damp red litmus paper blue|
b9|12.1.2|NH₃ 被 Cl₂ 氧化成 N₂，被 O₂ 氧化成 NO|2NH₃ + 3Cl₂|新
c1|12.1.2|NH₄⁺：tetrahedral，109.5°|H–N–H bond angles of 109.5°|
c2|12.1.2|NH₄⁺ 的 coordinate bond 和 dot-and-cross|in the fourth pair, both|改
c3|12.1.2|四个 N–H 完全相同|four N–H bonds are identical|
c4|12.1.2|NH₄⁺ 有 11 protons、10 electrons|Protons, electrons|改
c5|12.1.2|N 一直是 sp³，只有 σ bonds，NH₄⁺ 没有 dipole，与 CH₄ 同形|no overall dipole|新
c6|12.1.2|NH₄Cl 里有 ionic、covalent、coordinate 三种键|ionic bonds between NH₄⁺ and Cl⁻|新
c7|12.1.2|NH₄⁺ 是 weak acid：NH₄⁺ + H₂O ⇌ NH₃ + H₃O⁺；铵盐使 pH 降低|H₃O⁺(aq)|改
c8|12.1.2|Mg(OH)₂ 溶于 NH₄Cl(aq)，因为 NH₄⁺ can donate a proton|Mg(OH)₂ dissolve|新
c9|12.1.2|NH₃ 是 pyramidal，107°；变成 NH₄⁺ 键角变大|107°|
d1|12.1.2|NH₄⁺ + OH⁻ → NH₃ + H₂O|NH₄⁺(aq) + OH⁻(aq) → NH₃|
d2|12.1.2|哪些试剂能放出 NH₃：能给 OH⁻ 的 base，加热；acid 不行|a base that gives OH⁻|
d3|12.1.2|为什么放出 NH₃：stronger base 把它从盐里置换出来|displaces NH₃ from its salt|
d4|12.1.2|为什么是 acid–base：NH₄⁺ proton donor，OH⁻ proton acceptor，不是 redox|NH₄⁺ is a proton donor|
d5|12.1.2|用 CaO 干燥 NH₃|through CaO to dry it|
d6|12.1.2|由 HCl、BaCl₂、AgNO₃ 等结果判断是哪一种铵盐|是哪一种铵盐|新
d7|12.1.2|NH₄Cl(s) ⇌ NH₃(g) + HCl(g)|NH₄Cl(s) ⇌|新
d8|12.1.2|(NH₄)₂CO₃ 受热，CO₃²⁻ 作 base|所以 CO₃²⁻ 是 base|新
d9|12.1.2|amine 的盐加 NaOH，放出 amine|CH₃NH₃Cl + NaOH|新
e1|12.1.3|natural source：lightning，提供 activation energy|- lightning|
e2|12.1.3|man-made source：internal combustion engines|- internal combustion engines|
e3|12.1.3|高温使空气里的 N₂ 和 O₂ 反应，断开 N≡N|break the strong triple bond in N₂|
e4|12.1.3|N₂ + O₂ 生成 NO、NO₂ 的方程式|1½O₂|
e5|12.1.3|2NO + 2CO → N₂ + 2CO₂；NO₂ 同理|2NO + 2CO|
e6|12.1.3|converter 除去三种 pollutants：NOₓ 被还原，CO 和 hydrocarbons 被氧化|CO₂ and H₂O|改
e7|12.1.3|converter 不除 CO₂、SO₂；catalyst 是 platinum，不是 iron|removes CO₂ or SO₂|新
e8|12.1.3|converter 里 N 和 C 的 oxidation number 变化|C +2 → +4|
e9|12.1.3|heterogeneous catalyst，surface area 大|heterogeneous catalyst, because|改
e10|12.1.3|NO、NO₂ 有 unpaired electron，是 free radical，polar|unpaired electron|新
e11|12.1.3|N₂ + O₂ → 2NO 是 endothermic|是 endothermic|新
f1|12.1.4|unburned hydrocarbons + NO / NO₂ → PAN|to form peroxyacetyl nitrate|
f2|12.1.4|后果是 photochemical smog|component of photochemical smog|
f3|12.1.4|造成 smog 的两种 primary pollutants|两种 primary pollutants|改
f4|12.1.4|低空 ozone 的生成，NO 和 NO₂ 都是 catalyst|低空的 ozone|新
g1|12.1.5|NO₂ 遇水直接成酸：HNO₂ + HNO₃，或加 O₂ 得 HNO₃|2NO₂ + H₂O → HNO₂ + HNO₃|
g2|12.1.5|NO 先被 O₂ 氧化成 NO₂，再成 HNO₃|NO reacts with oxygen in the air|
g3|12.1.5|NO₂ + H₂O 是 disproportionation|是 disproportionation|新
g4|12.1.5|SO₂ + NO₂ → SO₃ + NO；NO + ½O₂ → NO₂|NO₂ is regenerated|
g5|12.1.5|NO₂ 的角色是 homogeneous catalyst，以及理由|same phase as the reactants|改
g6|12.1.5|NO₂ 被 SO₂ 还原成 NO；SO₃ + H₂O 不是 redox|NO₂ is reduced to NO by SO₂|改
g7|12.1.5|SO₃ + H₂O → H₂SO₄|SO₃ + H₂O → H₂SO₄|
g8|12.1.5|fossil fuels 含 sulfur，燃烧成 SO₂|sulfur impurities|
g9|12.1.5|SO₂ + H₂O → H₂SO₃|H₂SO₃|
g10|12.1.5|SO₂ + 2NaOH → Na₂SO₃ + H₂O；Ca(OH)₂ 得 CaSO₃|Na₂SO₃(aq)|新
g11|12.1.5|acid rain 的危害|aluminium ions|
g12|12.1.5|SO₂、NO、NO₂ 造成 acid rain，CO、CO₂、hydrocarbons 不会|只有 SO₂、NO、NO₂|改
h1|旧内容|ammonium salts 用作 fertiliser|用作 fertiliser|
h2|旧内容|eutrophication 的三步|bacteria decompose them|改
x2|主题 2|计量计算||
x3|主题 3|键、形状与分子间作用力||
x5|主题 5|enthalpy 与 energy profile||
x6|主题 6|氧化数与氧化还原||
x7|主题 7|Haber、Contact process 与平衡||
x8|主题 8|catalyst 的分类与作用||
x9|主题 9|oxides 的酸碱性||
x10|主题 10|第 2 族化合物||
x11|主题 11|halide 的检验与浓 H₂SO₄||
x14|主题 14|hydrocarbons 的燃烧||'''.split('\n'):
    c,s,n,a,z=l.split('|'); P[c]=(s,n,a,z)
bad=[c for c,v in P.items() if v[2] and v[2] not in src]; print('锚点不在笔记里:',bad)
T='''s20_21/Q4(b)=h1 x10;w24_22/Q3(a)(iv)=x10;m16_22/Q4(c)=g8;m19_22/Q1(a)=a1;m19_22/Q1(c)(i)=h1;m19_22/Q1(c)(ii)=d3;m21_22/Q3(a)(ii)=a1;m22_22/Q2(d)(i)=g4;m22_22/Q2(d)(ii)=f1;m24_22/Q3(a)=a1 a2;m24_22/Q3(b)(i)=e4;m24_22/Q3(b)(ii)=g1;m24_22/Q3(b)(iii)=f2;s15_21/Q2(c)(i)=a1;s15_21/Q2(c)(ii)=e3;s15_21/Q2(c)(iii)=e5;s15_21/Q2(c)(iv)=g1;s15_21/Q2(c)(v)=g4;s16_23/Q2(a)=b4;s16_23/Q2(c)=b9 x6;s16_23/Q3(c)(i)=e3;s16_23/Q3(c)(ii)=e5;s16_23/Q3(c)(iii)=g4 g7;s16_23/Q3(c)(iv)=g11;s17_22/Q2(a)=a1 a2;s17_22/Q2(b)(i)=e3;s17_22/Q2(b)(ii)=e5 e6;s17_22/Q2(b)(iii)=g5 g4 g7;s17_22/Q2(b)(iv)=g1;s18_22/Q3(c)(iii)=f2;s18_22/Q3(d)(i)=g11;s18_22/Q3(d)(ii)=g4 g7;s19_23/Q4(a)=g8;s19_23/Q4(b)(ii)=e3;s19_23/Q4(b)(iii)=e1;s19_23/Q4(b)(iv)=g5;s20_21/Q3(c)=a1;s20_21/Q3(d)=e1;s20_21/Q3(e)(ii)=g4;s20_22/Q2(a)=b9;s20_22/Q2(d)=g2;s20_22/Q2(f)=h1;s22_21/Q2(b)(i)=f1;s22_21/Q2(c)=d2;s23_21/Q5(b)(i)=e3 e4;s23_21/Q5(b)(ii)=g5 g4 g7;s23_21/Q5(b)(iii)=f2;s24_23/Q1(a)(i)=a1 a2;s24_23/Q2(d)(i)=g5 g4 g7;s24_23/Q2(d)(ii)=f1;s25_23/Q3(a)(ii)=f1;s25_23/Q4(a)(v)=g9;w15_21/Q2(b)(ii)=x7;w15_21/Q2(d)(ii)=g1 g4;w15_22/Q3(c)=g8 g9;w18_21/Q1(c)(i)=g11;w18_21/Q2(a)(i)=a1 a2;w18_21/Q2(b)(i)=e1;w18_21/Q2(b)(ii)=g2;w18_21/Q2(d)(ii)=d3;w18_22/Q2(e)=g11;w19_22/Q1(c)(ii)=g11;w19_22/Q3(b)(iii)=h1;w20_21/Q2(b)(ii)=g9;w20_21/Q2(b)(iii)=g5;w21_21/Q1(d)(ii)=g12;w21_21/Q1(d)(iii)=g10;w23_22/Q2(d)=e1 e2;w23_22/Q2(e)(ii)=g4;w23_22/Q2(e)(iii)=g7;w24_22/Q3(a)(i)=e1 e2;w24_22/Q3(a)(ii)=g1;w24_22/Q3(a)(iii)=f1;w24_22/Q3(f)(ii)=a3;m24_22/Q3(c)(i)=x5;w24_22/Q3(b)(ii)=x6;s24_23/Q2(a)=x7;s24_23/Q2(b)(i)=x7;s24_21/Q2(c)(iii)=b2;s24_23/Q4(b)(i)=d4;s24_23/Q4(b)(ii)=d1;w24_21/Q3(b)(iii)=d4
m16_12/Q17=c7 x2;m17_12/Q13=d2;m18_12/Q18=a5;m18_12/Q36=a5;m19_12/Q19=a1 a4 a5;m20_12/Q15=d2 d4 b7;m20_12/Q19=e5 a1 b5;m21_12/Q36=g1 g7;m22_12/Q24=b4 x7;m22_12/Q25=c4 c9;m23_12/Q17=g4;m25_12/Q21=x10;m25_12/Q24=d2 d4;s15_11/Q18=d6 b7;s15_11/Q35=x7;s15_12/Q18=g6;s15_13/Q16=x7;s15_13/Q35=g6;s16_11/Q18=d1 b1 c7;s16_11/Q19=e5 g4 g7;s16_12/Q15=d6;s16_13/Q19=g11;s16_13/Q36=c9 b2 d2;s17_11/Q16=e5 a1 b5;s17_11/Q36=a5 e10;s17_12/Q36=g12 g5 g11;s17_13/Q19=e5 x2;s17_13/Q36=g6 g11;s18_11/Q17=e1 e2;s18_11/Q36=g2 g4 f1;s18_12/Q19=g4;s18_13/Q18=x7 x8;s18_13/Q19=b9 d5;s19_12/Q18=c7 x2;s19_12/Q19=g12;s19_13/Q18=d1 c1 c5 c7;s19_13/Q19=e5 x2;s19_13/Q36=g9 g1 b2;s20_11/Q13=d1 b5 x2;s20_12/Q35=g6;s20_13/Q12=d6 b7;s20_13/Q16=e8 e9;s21_11/Q13=b9 d5;s21_11/Q18=g12;s21_12/Q18=h2;s21_13/Q13=b3;s21_13/Q14=h2 c7;s21_13/Q34=g8 g4 g7;s22_11/Q22=d6 d7;s22_12/Q25=d2;s22_13/Q24=c7 b7 x3;s23_11/Q20=g12 g11;s23_11/Q8=x7;s23_12/Q23=c7 x2;s23_13/Q26=e1 e5 g6;s24_11/Q23=g5 e6 f1;s24_12/Q22=c3 c1 c7 d2;s24_13/Q23=d1 d4 c9;s25_12/Q24=g5 g7;s25_13/Q16=b4 d1;w15_12/Q19=d1 b5 x2;w16_11/Q17=d6 b7 b4;w16_12/Q23=e7 f3;w16_12/Q36=e2 g8 g12;w17_11/Q36=a1 a2;w17_12/Q18=a1 e3;w17_12/Q36=e6 e9;w18_11/Q19=x7;w18_12/Q18=b4 x7;w19_11/Q18=d4;w19_11/Q19=g12 e6;w19_11/Q36=a1 a3;w19_12/Q18=g12 g11;w19_12/Q36=c9 b2 d2;w20_11/Q19=g10;w20_12/Q18=d2;w21_11/Q19=h2 f3;w21_12/Q11=f4;w21_12/Q18=e1 e2;w21_12/Q36=d1 x11;w22_11/Q23=c4 c1 d2;w22_11/Q24=g4;w22_12/Q23=d6 b5;w23_12/Q26=c7 b2 b7;w24_11/Q24=c7 c9 c2;w24_12/Q24=g5 a1 f1;w25_11/Q23=b3 c7 a1;w25_11/Q24=b4 c9;w25_12/Q16=f1 g1 g2;w25_12/Q24=d2;w25_14/Q23=g1 g5 f1;w25_14/Q24=d2
s21_13/Q3=c4;s24_13/Q3=c4;s18_12/Q36=d2 d6;s21_12/Q14=c7 x10;w24_11/Q20=f1 x10;s22_11/Q25=d2 x11;s23_12/Q22=d6 b7;m19_12/Q22=e6 x14;m21_12/Q18=e6;m23_12/Q30=e6;m24_12/Q24=e5;m25_12/Q22=f3;s16_12/Q17=e6;s20_11/Q35=e6;s20_12/Q19=e6 e7;s22_11/Q29=g6;s22_12/Q24=e6;s23_12/Q24=e7 f3;s24_12/Q23=g12 e6;s25_11/Q17=e6;s25_13/Q21=f1 e10;w16_11/Q36=e6;w20_12/Q28=f1 e7;w22_12/Q24=f3;w25_11/Q29=e6;m17_12/Q19=d9;m21_12/Q19=d9;s24_12/Q1=b5;s22_11/Q24=e5 x2;s24_13/Q24=e5 x2;w24_11/Q23=e5 x2;w24_12/Q4=e5;s22_11/Q11=b9 x2;s25_14/Q12=c6;m19_12/Q36=c6;s15_12/Q17=c3 c1 d1;s17_12/Q18=c5 c7 c9;s18_12/Q18=c2;s19_11/Q19=c6 c1;w23_12/Q5=c5 c9;w25_11/Q6=c6 x3;m16_12/Q15=c1 c5 c9;m19_12/Q4=c5 x3;s15_13/Q4=c5 x3;s17_13/Q4=c9;s23_13/Q5=c1;s24_11/Q24=c1;s25_11/Q15=c5 a4;s25_14/Q3=c9 x3;w15_12/Q36=c4 c1;w19_11/Q3=c9 x3;w20_11/Q17=c5 c7 c2;w21_11/Q18=c1 c5 c9;s21_12/Q19=d6;w15_11/Q4=a2 x3;w23_11/Q8=a2 x3;s25_14/Q17=a4 c2;w25_12/Q5=a4;s15_13/Q32=a4;m22_12/Q9=e11 x5;s24_13/Q10=e11 x5;s17_12/Q7=e11 x5;m18_12/Q33=b9;s18_13/Q33=b9;w15_12/Q34=b9;m23_12/Q1=g3;s24_12/Q11=g3;w21_12/Q10=e8;w22_11/Q11=a5;w15_11/Q19=a5;s21_12/Q33=d7;s20_11/Q11=d7 x2;w21_12/Q9=d7 x5;m18_12/Q34=b3 x7;s17_13/Q18=b3;s18_11/Q15=b1;s20_12/Q15=d8;s25_11/Q16=d4 b2 c9;s25_12/Q21=d4 c7;s25_14/Q20=d8 c7;s25_14/Q25=c7 c3 c1;w16_12/Q19=b2 c5 c9;w20_12/Q15=b2 c5 c9;w17_11/Q34=d4;w18_11/Q18=c8;w21_12/Q19=c8;w19_12/Q19=b4 c9;m19_12/Q34=e9 x8;s19_12/Q11=g5 x8;s17_12/Q34=e9 x7;s21_13/Q11=b9 x7;m20_12/Q17=g1 x10;w21_11/Q34=e10;m18_12/Q10=g6;s15_12/Q34=g6 x6;s17_12/Q8=g6 x6;w19_11/Q6=a5;m16_12/Q35=h2;m16_12/Q6=c9 x3;w16_12/Q7=c9 x3
w22_22/Q1(b)=c4;w22_22/Q1(c)(i)=c7;w22_22/Q1(c)(ii)=d1;s18_22/Q3(c)(i)=e6;s18_22/Q3(c)(ii)=e5;s22_21/Q2(b)(ii)=e5;w15_21/Q3(b)(iii)=f2;s21_21/Q2(a)(i)=a4 x3;s21_21/Q2(b)=a3;s16_23/Q2(d)(i)=c2;s16_23/Q2(d)(ii)=c1;s18_22/Q2(b)(i)=c2;s18_22/Q2(b)(ii)=c1;w19_22/Q3(b)(ii)=c1;s24_23/Q4(a)=c6 c2;s18_22/Q2(c)(i)=c7;s18_22/Q2(c)(ii)=c7;s20_21/Q4(a)=b1;w19_22/Q3(b)(i)=b1;w24_22/Q3(b)(iii)=b1;s22_21/Q2(d)(ii)=b2;w15_21/Q2(c)(i)=b4 b5;w15_21/Q2(c)(ii)=b4;m23_22/Q1(d)(i)=g9;m23_22/Q1(d)(ii)=g10;s20_22/Q2(c)(i)=a5;s20_22/Q2(c)(ii)=g3;s16_23/Q2(e)=h2;s17_22/Q2(c)=h2;w15_21/Q2(d)(i)=h2;w18_21/Q2(c)=h2;w18_21/Q2(a)(ii)=a4;s22_21/Q2(a)=a4;s24_23/Q1(a)(ii)=a4;w23_22/Q2(e)(i)=e10;m19_22/Q1(d)(i)=a5;m19_22/Q1(d)(ii)=e4 x10;w24_22/Q3(b)(i)=a5;s18_22/Q3(d)(iii)=g5 g4;s20_21/Q3(e)(i)=g5;w24_22/Q2(a)(i)=g8 x9;s20_21/Q4(c)=c9 x3;s20_22/Q2(b)=c9 x3;m16_22/Q3(a)(i)=c9 x3'''
M={}
for x in re.split(r'[;\n]',T):
    q,c=x.split('='); q=q.strip(); assert q not in M,q; M[q]=c.split(); assert all(k in P for k in M[q]),(q,c)
R={r['id']:r for r in map(json.loads,open(sys.argv[1],encoding='utf-8-sig')) if r['id']==r['canonical_id'] and r['answer_kind']!='withdrawn'}
t12={i for i,r in R.items() if any(t.split('.')[0]=='12' for t in r['topics'])}
print('不存在',[q for q in M if q not in R],'标12漏',sorted(t12-set(M)),'总',len(M),'未标12',len(set(M)-t12))
isp2=lambda q:q[4]=='2'
yr=lambda q:2000+int(q[1:3]); ses={'m':'Mar','s':'M/J','w':'O/N'}
ref=lambda q:f"9701/{q[4:6]} {ses[q[0]]} {yr(q)} {q.split('/')[1]}"
t12={i for i in M if any(t.split('.')[0]=='12' for t in R[i]['topics'])}
new=[c for c,v in P.items() if v[3]=='新']; upd=[c for c,v in P.items() if v[3]=='改']
hitn=[q for q in M if any(c in new for c in M[q])]
print('新点',len(new),'改点',len(upd),'本章点',sum(1 for c in P if c[0]!='x'),'受新点影响题',len(hitn),'P1',sum(not isp2(q) for q in hitn),'P2',sum(isp2(q) for q in hitn),'P2分',sum(R[q]['marks'] or 0 for q in hitn if isp2(q)),'其中标12',sum(q in t12 for q in hitn))
cnt={c:([q for q in M if c in M[q]]) for c in P}
onlyx=[q for q in M if all(c[0]=='x' for c in M[q])]; print('只靠别的主题',len(onlyx))
def row(c):
    qs=cnt[c]; return f"{sum(not isp2(q) for q in qs)} | {sum(isp2(q) for q in qs)} | {max(map(yr,qs)) if qs else '—'}"
o=['# 主题 12 逐题分析 <span class="sub">每道题要背什么，要会什么 ｜ 2015–2025 Paper 1 与 Paper 2</span>','','<hr class="h1rule">','','<style>td,th{padding:3pt 8pt!important;font-size:9.6pt;line-height:1.5}h3{margin-top:12pt}table{width:100%}td:nth-child(1){white-space:nowrap}</style>','',
'## 1　结论','',
f'- 上一版只看了题库里标着主题 12 的 174 道题。这次搜了全题库，又找到 **{len(M)-len(t12&set(M))} 道**要用本章知识、却标在主题 3、6、7、14 等下面的题，一共 **{len(M)} 道**。',
f'- 逐题写出需要的知识以后，发现上一版有 **{len(new)} 个知识点**完全没写，另有 **{len(upd)} 个**写得不完整。完全没写的那些，有 **{len(hitn)} 道题**会用到。现在都已写进笔记。',
f'- 影响最大的两处：NH₄⁺ 是 weak acid（{len(cnt["c7"])} 道题用到，上一版只有一句灰字，没有要背的方程式），catalytic converter 除去三种 pollutants（{len(cnt["e6"])} 道，上一版没写 hydrocarbons）。',
'- 这份文件只用来查题，不用背。要背的都在《主题12_氮与硫》里。','',
'“考过几次”按题数算。一道题要用两个知识点，两边各算一次。去掉了整卷重复的题。','',
'## 2　这次补进笔记的知识点','','### 上一版没有','','| 知识点 | 节 | P1 | P2 | 最近一次 |','|---|---|---|---|---|']
o+=[f'| {P[c][1]} | {P[c][0]} | {row(c)} |' for c in sorted(new,key=lambda c:-len(cnt[c]))]
o+=['','### 上一版写得不完整','','| 知识点 | 节 | P1 | P2 | 最近一次 |','|---|---|---|---|---|']+[f'| {P[c][1]} | {P[c][0]} | {row(c)} |' for c in sorted(upd,key=lambda c:-len(cnt[c]))]
o+=['','## 3　上一版已有的知识点考过几次','','| 知识点 | 节 | P1 | P2 | 最近一次 |','|---|---|---|---|---|']+[f'| {P[c][1]} | {P[c][0]} | {row(c)} |' for c in sorted([c for c in P if c[0]!='x' and not P[c][3]],key=lambda c:-len(cnt[c]))]
def nm(c): return P[c][1] if c[0]!='x' else f'{P[c][1]}（{P[c][0]}）'
order=lambda q:(-yr(q),'wsm'.index(q[0]),q[4:6],[int(x) if x.isdigit() else x for x in re.findall(r'\d+|[a-z]+',q.split('/')[1])].__str__())
o+=['','## 4　Paper 2 逐题','','| 题号 | 分 | 要背、要会的 |','|---|---|---|']+[f"| {ref(q)} | {R[q]['marks']} | {'；'.join(nm(c) for c in M[q])} |" for q in sorted([q for q in M if isp2(q)],key=order)]
o+=['','## 5　Paper 1 逐题','','| 题号 | 要背、要会的 |','|---|---|']+[f"| {ref(q)} | {'；'.join(nm(c) for c in M[q])} |" for q in sorted([q for q in M if not isp2(q)],key=order)]
o+=['','## 6　没有写进主题 12 的','','下面这些题出现在氮或硫的题目里，但要用的是别的主题的知识。','','| 要用的知识 | 归哪里 | 题数 |','|---|---|---|']+[f'| {P[c][1]} | {P[c][0]} | {len(cnt[c])} |' for c in sorted([c for c in P if c[0]=='x'],key=lambda c:-len(cnt[c]))]
o+=['','## 7　怎么查的，查到什么程度','',
'- 标着主题 12 的 174 道题，每道都读了题面和评分标准。',
'- 没标主题 12 的题，先用关键词在全题库搜出 780 道。其中 358 道读了题面和答案，上面那 144 道就出自这里。',
'- 另外 187 道提到氮或硫的物质，只快速看过题面开头和答案，全部是别的主题的题：硝酸盐分解、AgX 加氨水、Haber process 的计算、卤代烷加 NH₃ 等。',
'- 剩下 235 道，题面和答案都没有提到氮或硫的物质，没有细读。',
'- 知识点怎么对应到题，是我读题面和评分标准后判断的。Paper 1 官方只给选项字母，没有给理由。']
open(R0+'主题12_逐题分析.md','w',encoding='utf-8').write('\n'.join(o)+'\n')
print({c:len(cnt[c]) for c in sorted(P,key=lambda c:-len(cnt[c])) if c[0]!='x'})
