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
P.append(sec(1, '基础排列与指定位置', [
    ('公式', '<b>n!/(a!·b!·…)</b>，每种相同的各除一次；只看颜色时同色算相同'),
    ('指定位置', '先放指定位置，再排其余；两端从一类人里选 → <b>5P2</b>'),
    ('首尾不同', '<b>总数 − 首尾相同的各种情况</b>'),
    ('数字', '先放首位、末位；两者抢同一批数字（如偶数）时分类')],
    ex('SUMMERTIME，两端都是 E') + fig(('[E] _ _ _ _ _ _ _ _ [E]', '中间 S U M M M R T I')) + sol('<b>8!/3! = 6720</b>')))

P.append(sec(2, '相邻', [
    ('做法', '捆成 1 个单位 → <b>单位数! × 块内排列</b>；块内是相同字母不乘'),
    ('限定一排', '这一排里相邻位置的对数 × 2 × 其余全排（4 格的一排有 3 对）')],
    ex('INTELLECT，两个 T 相邻') + fig(('(TT) I N E L L E C', '8 个单位，E、L 各 2 个')) + sol('<b>8!/(2!2!) = 10080</b>')))

P.append(sec(3, '不相邻', [
    ('两个', '<b>总数 − 两个捆在一起</b>，或插空'),
    ('不全在一起', '<b>总数 − 全部捆在一起</b>；≠ 互不相邻（两个连、一个分开是允许的）'),
    ('多个互不相邻', '只能插空：其余 k 个先排，再插进 k+1 个空：相同 <b>(k+1)Cr</b>，不同 <b>(k+1)Pr</b>；两层各除各的重复；交替 ×2')],
    ex('SUMMERTIME，两个 E 不相邻') +
    '<p><b>方法一：总数 − 相邻</b>　10!/(3!2!) − 9!/3! = 302400 − 60480 = <b>241920</b></p>'
    '<p><b>方法二：插空</b>　其余 8 个排 8!/3!，两个 E 放进 9 个空 9C2：6720 × 36 = <b>241920</b></p>' +
    fig(('^ S ^ U ^ M ^ M ^ R ^ T ^ I ^ M ^', '9 个空'))))

P.append(sec(4, '间隔', [
    ('恰好隔 n', '<b>(N − n − 1) × 2 × (N − 2)!</b>：位置数 × 两端互换 × 其余排列'),
    ('至少 / 至多', '每个间隔各算一次再相加；情况多时用补集'),
    ('多人两两隔开', '“任意两人至少隔 k 个”→ 直接列出所有位置')],
    ex('6 人排一排，A、B 之间恰好隔 2 人') +
    fig(('A _ _ B _ _', ''), ('_ A _ _ B _', ''), ('_ _ A _ _ B', '位置数 6 − 2 − 1 = 3')) +
    '<p><b>方法一：位置法</b>　3 × 2 × 4! = <b>144</b></p>'
    '<p><b>方法二：block 法</b>　[A□□B] 中间 4P2，A、B 互换 ×2，和其余 2 人共 3 个单位 3!：4P2 × 2 × 3! = <b>144</b>（不再乘位置数）</p>'
    '<p class="sub">修正规则</p><ul>'
    '<li>两端是相同字母 → 不 ×2</li>'
    '<li>其余有重复字母 → 用位置法，最后整体除</li>'
    '<li>两端已固定 → 只在中间那段数位置；中间指定了某个字母 → 中间格单独排</li>'
    '<li>另有一个必须相邻的 block → 用 block 法，分<b>在里面 / 在外面</b>两种相加；先看 block 塞不塞得进中间、外面放不放得下</li></ul>' +
    fig(('(XBBX) _ _ _', 'BB 在里面'), ('(X__X) (BB) _ _', 'BB 在外面：和其余单位一起排')) +
    err('两端不同漏 ×2；其余有重复漏整体除；有 block 时没分里外（都错过）'), star=True))

# ---------------- 二、选择 ----------------
P.append('<h2>二、选择</h2>')
P.append(sec(5, '选人：按类别', [
    ('做法', '列人数表：<b>行内乘，行间加</b>；行少时用补集'),
    ('必选 / 必不选', '必选的先放进去，必不选的删掉，再从剩下的 nCr'),
    ('注意', '人都不同，不能用 fixed 法')],
    ex('7 男 5 女选 4 人，至少 2 男') +
    sol('(2男,2女) 7C2·5C2 = 210　(3,1) 7C3·5C1 = 175　(4,0) 7C4 = 35　→ <b>420</b>') +
    err('行内写成加（错过）；先放 2 男再任选 2 人会重复计数'), star=True))

P.append(sec(6, '选字母：有重复字母', [
    ('列表法', '按每种重复字母各取几个列表，其余从不重复的字母里选；条件是个数关系时也直接列'),
    ('Fixed', '固定的是相同字母，且固定后池子无重复 → 直接 <b>nCr</b>'),
    ('扩展', '池子只剩一种重复 → 按它再拿 0/1/2 个分；“至多一个”→ 先拿掉一个')],
    ex('ALGEBRAIC 选 4 个字母，至少 1 个 A') +
    sol('<b>列表法</b>：1 个 A 7C3 = 35，2 个 A 7C2 = 21 → <b>56</b>') +
    sol('<b>Fixed</b>：放入一个 A，池子 A L G E B R I C 无重复 → 8C3 = <b>56</b>') +
    err('固定后池子还有重复却直接 nCr：按种类算会漏，按个数算会重（错过）'), star=True))

# ---------------- 三、分组 ----------------
P.append('<h2>三、分组</h2>')
P.append(sec(7, '要不要除', [
    ('不除', '组大小不同，或组有名字（去不同城镇等）→ <b>nCa × (n−a)Cb × …</b>'),
    ('÷k!', '大小相同、又没有名字的 k 个组')],
    ex('12 人分成 3 组，每组 4 人') +
    sol('去 3 个不同城镇：12C4 × 8C4 × 4C4 = <b>34650</b>；不区分组：34650 ÷ 3! = <b>5775</b>')))

P.append(sec(8, '指定的几个同组', [
    ('做法', '按它们在哪一组分类，补满其余，<b>相加</b>；有两个 block 时列表'),
    ('概率', '分母 = 无限制分组数；字母一律当 distinct')],
    ex('RECORDERS 随机分成 5、4 两组，三个 R 同组的概率') +
    fig(('{RRR••} {••••}', '6C2 = 15'), ('{•••••} {RRR•}', '6C1 = 6')) +
    sol('<b>21 / 9C5 = 21/126 = 1/6</b>')))

P.append(sec(9, '每组至少… → 补集', [
    ('做法', '总数 − 坏情况；“哪一组是坏组”×3，剩下两组用 8C4 已分好，<b>不再 ×2</b>'),
    ('注意', '有两种坏情况时，要加回同时发生的')],
    ex('7 男 5 女分成 3 队各 4 人去不同城镇，每队至少 1 男 1 女') +
    sol('全男队 3 × 7C4 × 8C4 = 7350；全女队 3 × 5C4 × 8C4 = 1050；同时 3 × 2 × 7C4 × 5C4 = 1050') +
    sol('<b>34650 − 7350 − 1050 + 1050 = 27300</b>') +
    err('×6 得 18900（错过）')))

# ---------------- 四、概率 ----------------
P.append('<h2>四、概率</h2>')
P.append(sec(10, '概率里的字母', [
    ('做法', '字母、数字都当 distinct，分母 <b>nCr</b> 或 <b>n!</b>；排列型也可以分子分母都除重复，口径一致即可'),
    ('注意', '选 4 个写 9C4 不写 9C5；看清问的是选法、概率还是百分比')],
    ex('INTELLECT 随机选 4 个字母，恰好 1 个 T') +
    sol('T₁、T₂ 选一个 2C1，其余 7 个选 3：<b>2 × 7C3 / 9C4 = 70/126 = 5/9</b>') +
    err('按字母种类数选法；先选种类再随便选（都错过）'), star=True))

TOP = """<div class="box fix"><div class="t">原笔记更正</div><ul>
<li>CROCODILE 分三组各 3 个、两个 C 不同组：MS 答案 <b>80</b>（按 O 的位置分：10 + 30 + 30 + 10），不是 210</li>
<li>darts 每队至少 1 男 1 女：<b>27300</b>，不是 18900（第 9 类）</li>
<li>ANDROMEDA 插空：辅音写 <b>5!/2!</b>，不是 5P4/2!（5 个辅音填满 5 个空）</li>
<li>Fixed 法可以扩展（第 6 类）</li></ul></div>
<div class="box gen"><div class="t">通用规则</div><ul>
<li>人永远不同；只看颜色时同色相同，但从书里“选”时每本都不同</li>
<li>排列组合写精确整数；概率写最简分数或 3 位有效数字</li>
<li>分情况时每行写清是哪种情况，答案错也能拿 M、B 分</li></ul></div>"""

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
