# 生成 S1_PC_question_types.html：python3 build.py
# 格子图记法：_ 空格；X 普通格；[X] 固定格（底色）；(AB_) 必须相邻的块；^ 可插入的空；{AB•} 一个组
import html, re, os

def cell(c, cls=''):
    c = '' if c == '_' else html.escape(c)
    return f'<i class="{cls}">{c}</i>' if cls else f'<i>{c}</i>'

def slots(spec):
    out = []
    for t in spec.split():
        if t == '^':
            out.append('<span class="g">^</span>')
        elif t.startswith('[') and t.endswith(']'):
            inner = t[1:-1]
            out.append(f'<i class="f w"><small>{html.escape(inner[0])}</small>{html.escape(inner[1:])}</i>' if len(inner) > 1 else cell(inner, 'f'))
        elif t.startswith('(') and t.endswith(')'):
            out.append('<span class="b">' + ''.join(cell(c) for c in t[1:-1]) + '</span>')
        elif t.startswith('{') and t.endswith('}'):
            out.append('<span class="grp">' + html.escape(t[1:-1]) + '</span>')
        else:
            out.append(''.join(cell(c) for c in t) if t != '_' else cell('_'))
    return '<span class="s">' + ''.join(out) + '</span>'

def fig(*rows):
    r = ''.join(f'<div class="row">{slots(a)}<span class="cap">{b}</span></div>' for a, b in rows)
    return f'<div class="fig">{r}</div>'

def sec(n, title, sumrows, body, star=False):
    st = ' <span class="star">★</span>' if star else ''
    sr = ''.join(f'<div class="r"><span class="k">{k}</span><span class="v">{v}</span></div>' for k, v in sumrows)
    return f'<section class="q"><h3>{n}. {title}{st}</h3>\n<div class="sum"><div class="t">速记</div>{sr}</div>\n{body}</section>\n'

def ex(stem):  return f'<p class="ex"><span class="tag">例</span>{stem}</p>'
def sol(t):    return f'<p class="sol">{t}</p>'
def err(t):    return f'<p class="err"><span class="tag r">易错</span>{t}</p>'

P = []

# ---------------- 一、排列 ----------------
P.append('<h2>一、排列</h2>')
P.append(sec(1, '基础排列', [('公式', '<b>n!/(a!·b!·…)</b>，每种相同的各除一次'), ('注意', '只看颜色时同色算相同')],
    ex('CATERPILLAR 全排列') + sol('A、R、L 各 2 个：<b>11!/(2!2!2!) = 4989600</b>')))

P.append(sec(2, '两端固定', [('做法', '先排两端，再排中间（中间照常除重复）'), ('注意', '两端相同字母不乘；两端从一类人里选 → <b>5P2</b>；两端固定后，其他条件只在中间算')],
    ex('SUMMERTIME，两端都是 E') + fig(('[E] _ _ _ _ _ _ _ _ [E]', '中间 S U M M M R T I')) + sol('<b>8!/3! = 6720</b>')))

P.append(sec(3, '相邻 → 捆绑', [('做法', '捆成 1 个单位 → <b>单位数! × 块内排列</b>'), ('注意', '块内相同字母不乘')],
    ex('2 个游泳、3 个骑车、4 个跑步的人排一排，同类站在一起') + fig(('(SS) (CCC) (RRRR)', '3 块排 3!，块内 2!·3!·4!')) + sol('<b>3! × 2! × 3! × 4! = 1728</b>')))

P.append(sec(4, '两个不相邻', [('做法', '<b>总数 − 两个捆在一起</b>，其他条件两项都保留'), ('另解', '插空（第 6 类）')],
    ex('DELIVERED，三个 E 在一起，两个 D 不相邻') +
    fig(('(EEE) D D L I V R', '7 个单位：7!/2! = 2520'), ('(EEE) (DD) L I V R', 'D 也捆：6! = 720')) +
    sol('<b>2520 − 720 = 1800</b>')))

P.append(sec(5, '重复字母 not all together', [('做法', '<b>总数 − 全部连在一起</b>；全连时 block 算 1 个单位，其余重复照除'), ('注意', 'not all together ≠ 互不相邻：两个连、一个分开是允许的')],
    ex('TOMORROW，两端是 R，三个 O 不全在一起') + fig(('[R] _ _ _ _ _ _ [R]', '中间 T O M O O W')) +
    sol('<b>6!/3! − 4! = 120 − 24 = 96</b>（全连：[OOO] T M W 排 4!）')))

P.append(sec(6, '互不相邻（多个）/ 交替 → 插空', [('做法', '先排其余 k 个，再插进 k+1 个空：相同 <b>(k+1)Cr</b>，不同 <b>(k+1)Pr</b>'), ('注意', '两层各除各的重复；交替排列 ×2（两种开头）；“任意两人至少隔 k 个”→ 直接数位置')],
    ex('AMALGAMATE，两端是 M，四个 A 互不相邻') + fig(('[M] ^ L ^ G ^ T ^ E ^ [M]', '4 个 A 放进 5 个空')) +
    sol('<b>4! × 5C4 = 120</b>')))

P.append(sec(7, '恰好隔 n 个', [('公式', '<b>(N − n − 1) × 2 × (N − 2)!</b>：位置数 × 两端互换 × 其余排列')],
    ex('6 人排一排，A、B 之间恰好隔 2 人') +
    fig(('A _ _ B _ _', ''), ('_ A _ _ B _', ''), ('_ _ A _ _ B', '位置数 6 − 2 − 1 = 3')) +
    '<p><b>方法一：位置法</b>　3 × 2 × 4! = <b>144</b></p>'
    '<p><b>方法二：block 法</b>　[A□□B] 中间 4P2，A、B 互换 ×2，和其余 2 人共 3 个单位 3!：4P2 × 2 × 3! = <b>144</b>（不再乘位置数）</p>'
    '<p class="sub">修正规则</p><ul>'
    '<li>两端是相同字母 → 不 ×2</li>'
    '<li>其余有重复字母 → 用位置法，最后整体除</li>'
    '<li>还有别的必须相邻的 block → 用 block 法（第 9 类）</li>'
    '<li>两端已固定 → 只在中间那段数位置；中间指定了某个字母 → 中间格单独排</li></ul>' +
    err('两端不同漏 ×2；其余有重复漏整体除（都错过）')))

P.append(sec(8, '至少 / 至多隔 n 个', [('做法', '每个间隔 m 用第 7 类算一遍再<b>相加</b>，位置数 N − m − 1'), ('注意', '情况多时用补集')],
    ex('ALGEBRAIC，两个 A 之间至多隔 2 个字母') +
    fig(('(AA)', '隔 0：8 × 7!'), ('(A_A)', '隔 1：7 × 7!'), ('(A__A)', '隔 2：6 × 7!')) +
    sol('两个 A 相同不 ×2：<b>7!(8 + 7 + 6) = 105840</b>')))

P.append(sec(9, '间隔 + 另一个 block → 分里外', [('做法', '[X□□X] 当 1 个单位；另一个 block 分<b>在里面 / 在外面</b>，两种相加'), ('注意', '先看 block 塞不塞得进中间；排的是单位，不会跨边界')],
    ex('HAPPINESS，两个 P 相邻，两个 S 之间恰好 2 个字母') +
    fig(('(SPPS) H A I N E', '在里面：6 个单位 6! = 720'), ('(S__S) (PP) _ _ _', '在外面：中间 5P2，5 个单位 5!：2400')) +
    sol('<b>720 + 2400 = 3120</b>') +
    err('block 占 2 格：[A□□□□□□A] 外面只剩 1 格时，LL 只能在里面，不能用 6! 把它排到外面（错过）')))

P.append(sec(10, '两排', [('公式', '相邻一对在这一排的位置数 × 2 × 其余的人全排')],
    ex('10 人前排 4、后排 6，O、P 在前排相邻') +
    fig(('(OP) _ _', ''), ('_ (OP) _', ''), ('_ _ (OP)', '前排 3 种')) +
    sol('<b>3 × 2 × 8! = 241920</b>')))

P.append(sec(11, '首尾不同 → 补集', [('公式', '<b>总数 − 首尾是同一个重复字母的各种情况</b>')],
    ex('HAPPINESS，首尾字母不同') +
    fig(('[P] _ _ _ _ _ _ _ [P]', '7!/2!'), ('[S] _ _ _ _ _ _ _ [S]', '7!/2!')) +
    sol('<b>90720 − 2520 − 2520 = 85680</b>')))

P.append(sec(12, '组成数字', [('做法', '先放受限制的首位、末位，再放中间'), ('注意', '首位和末位抢同一批数字时要分类')],
    ex('用 1–7 组成大于 200 的三位偶数，数字不重复') +
    fig(('[百3] [十5] [个2]', '百位偶数（2/4/6）：30'), ('[百3] [十5] [个3]', '百位奇数（3/5/7）：45')) +
    sol('<b>30 + 45 = 75</b>') +
    err('把“数字是几”和“有几个”搞混')))

# ---------------- 二、选择 ----------------
P.append('<h2>二、选择</h2>')
P.append(sec(13, '必选 / 必不选', [('做法', '必选的先放进去，必不选的删掉，再从剩下的 <b>nCr</b>')],
    ex('40 人中 5 人坐车，S 必须坐车，R 不能坐车') + sol('<b>38C4 = 73815</b>')))

P.append(sec(14, '按类别人数：恰好 / 至少 / 至多', [('做法', '列人数表：<b>行内乘，行间加</b>'), ('注意', '人都不同，不能用 fixed 法；行少时可用补集')],
    ex('6 男 4 女选 5 人，至少 2 男、至少 1 女') +
    sol('(4,1) 6C4·4C1 = 60　(3,2) 6C3·4C2 = 120　(2,3) 6C2·4C3 = 60　→ <b>240</b>') +
    err('行内写成加（错过）；先放 2 男 1 女再任选 2 人会重复计数'), star=True))

P.append(sec(15, '从有重复字母的单词里选', [
    ('列表法', '按每种重复字母各取几个列表，其余从不重复的字母里选'),
    ('Fixed', '固定的是相同字母，且固定后池子无重复 → 直接 <b>nCr</b>'),
    ('扩展', '池子只剩一种重复 → 按它再拿 0/1/2 个分；“至多一个”→ 先拿掉一个')],
    ex('SUMMERTIME 选 4 个字母，至少 1 个 M，恰好 1 个 E') +
    sol('<b>列表法</b>：M 取 1/2/3 个，其余从 S U R T I 补：5C2 + 5C1 + 1 = <b>16</b>') +
    sol('<b>Fixed 扩展</b>：放入 M、E，删掉另一个 E；池子 M M S U R T I 只剩 M 重复：6C2 + 1（MM）= <b>16</b>') +
    err('固定后池子还有重复却直接 nCr：按种类算会漏，按个数算会重（错过）'), star=True))

P.append(sec(16, '个数关系条件 → 正面列表', [('做法', '直接列出每种个数组合；补集还要多列一次表，更麻烦')],
    ex('CROCODILE 选 4 个，C 的个数 ≠ O 的个数') +
    sol('(C,O) = (0,1) 10　(0,2) 10　(1,0) 10　(1,2) 5　(2,0) 10　(2,1) 5　→ <b>50</b>')))

# ---------------- 三、分组 ----------------
P.append('<h2>三、分组</h2>')
P.append(sec(17, '大小不同的组', [('公式', '<b>nCa × (n−a)Cb × …</b>，不除')],
    ex('13 人分成 6、4、3 三组') + sol('<b>13C6 × 7C4 × 3C3 = 60060</b>')))

P.append(sec(18, '组有名字 + 补集', [('做法', '组有名字不除；“每组至少…”用补集：哪一组 ×3，剩下两组用 8C4 已分好，不再 ×2'), ('注意', '容斥：减去两种坏情况，再加回同时发生的')],
    ex('7 男 5 女分成 3 队各 4 人去不同城镇，每队至少 1 男 1 女') +
    sol('总数 12C4 × 8C4 = 34650；有全男队 3 × 7C4 × 8C4 = 7350；有全女队 3 × 5C4 × 8C4 = 1050；同时 3 × 2 × 7C4 × 5C4 = 1050') +
    sol('<b>34650 − 7350 − 1050 + 1050 = 27300</b>') +
    err('×6 得 18900（错过）')))

P.append(sec(19, '大小相同且无名 → ÷k!；字母分组', [('做法', '分人：连乘后 <b>÷k!</b>；分字母：相同字母不区分，按特殊字母在哪组分情况')],
    ex('CROCODILE 分成三组各 3 个字母，两个 C 不同组') +
    '<table><tr><th>情况（其余 R D I L E）</th><th>算式</th><th>数目</th></tr>'
    '<tr><td>两个 O 和同一个 C 一组</td><td>5C2</td><td>10</td></tr>'
    '<tr><td>两个 O 在没有 C 的组</td><td>5C2 × 3C2</td><td>30</td></tr>'
    '<tr><td>一个 O 在 C 组，另一个不在</td><td>5C1 × 4C2</td><td>30</td></tr>'
    '<tr><td>两个 C 组各一个 O</td><td>5C1 × 4C1 ÷ 2!</td><td>10</td></tr>'
    '<tr><td colspan="2"><b>MS 答案</b></td><td><b>80</b></td></tr></table>'
    '<p class="note">注：逐个枚举其实只有 65 种（第二行多算了一倍），考试按 MS 写 80。</p>'))

P.append(sec(20, '字母分组 + 必须在一起', [('做法', '按每个 block 在哪一组列表，其余不同的字母补满')],
    ex('CANADIANS 分成 4、3、2 三组，AAA 同组，NN 同组（其余 C D I S）') +
    fig(('{AAA•} {NN•} {••}', '4C1 × 3C1 = 12'), ('{AAA•} {•••} {NN}', '4C1 = 4'),
        ('{NN••} {AAA} {••}', '4C2 = 6'), ('{••••} {AAA} {NN}', '1')) +
    sol('<b>12 + 4 + 6 + 1 = 23</b>')))

P.append(sec(21, '随机分组的概率', [('做法', '分母 = 无限制分组数；分子 = 指定的几个放进每个可能的组再补满，<b>相加</b>'), ('注意', '字母一律当 distinct')],
    ex('RECORDERS 随机分成 5、4 两组，三个 R 同组') +
    fig(('{RRR••} {••••}', '6C2 = 15'), ('{•••••} {RRR•}', '6C1 = 6')) +
    sol('<b>21 / 9C5 = 21/126 = 1/6</b>')))

# ---------------- 四、概率 ----------------
P.append('<h2>四、概率里的排列组合</h2>')
P.append(sec(22, '选择型概率', [('做法', '每个字母、数字都当成不同的；按每种取几个列表，分母 <b>nCr</b>'), ('注意', '选 4 个写 9C4 不写 9C5；看清问的是选法、概率还是百分比')],
    ex('INTELLECT 随机选 4 个字母，至少 1 个 E、恰好 1 个 T') +
    sol('T E _ _：2 × 2 × 5C2 = 40　T E E _：2 × 1 × 5C1 = 10　→ <b>50/126 = 39.7%</b>') +
    err('按字母种类数选法；先选种类再随便选（都错过）'), star=True))

P.append(sec(23, '排列型概率', [('做法', '分子分母<b>同一口径</b>：都当 distinct（分母 n!），或都除重复'), ('注意', '概率是随机抽，不是在不同的 arrangement 里抽')],
    ex('DELIVERED 随机排，两个 D 之间恰好 4 个字母') + sol('全当 distinct：<b>4 × 2 × 7! / 9! = 1/9</b>')))

TOP = '''<div class="box fix"><div class="t">原笔记更正</div><ul>
<li>CROCODILE 等大分组：MS 答案 <b>80</b>，不是 210（第 19 类）</li>
<li>darts 每队至少 1 男 1 女：<b>27300</b>，不是 18900（第 18 类）</li>
<li>ANDROMEDA 插空：辅音写 <b>5!/2!</b>，不是 5P4/2!（5 个辅音填满 5 个空）</li>
<li>Fixed 法可以扩展（第 15 类）</li></ul></div>
<div class="box gen"><div class="t">通用规则</div><ul>
<li>人永远不同；只看颜色时同色相同，但从书里“选”时每本都不同；概率题里字母、数字一律当 distinct</li>
<li>排列组合写精确整数；概率写最简分数或 3 位有效数字</li>
<li>分情况时每行写清是哪种情况，答案错也能拿 M、B 分</li></ul></div>'''

CSS = open(os.path.join(os.path.dirname(__file__), 'style.css'), encoding='utf-8').read()
doc = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>S1 排列组合题型整理</title>
<!-- FONTS --><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@500;700&family=Noto+Serif+SC:wght@400;700&display=swap"><!-- /FONTS -->
<style>
{CSS}
</style>
</head>
<body>
<h1>S1 排列组合题型整理</h1>
{TOP}
{''.join(P)}
</body>
</html>
'''
open(os.path.join(os.path.dirname(__file__), 'S1_PC_question_types.html'), 'w', encoding='utf-8').write(doc)
print('ok')
