import re
import os
S=os.path.dirname(os.path.abspath(__file__))+'/'
t=open(S+'src_v3.txt',encoding='utf-8').read().split('\n')
CSS='''<style>
h1{margin-bottom:6pt}
h2{margin-top:20pt}
h3{border-bottom:none!important;margin:13pt 0 4pt!important;font-size:12.5pt!important}
.lb{color:#c0392b;font-weight:bold;font-size:10.5pt;margin:7pt 0 1pt 22pt;break-after:avoid}
.pt,.eq1,.cn{font-size:11.5pt;line-height:1.92;margin:0 0 0 46pt;color:#111}
.cn{color:#1155cc}
.eq1{color:#111}
.no{font-size:11pt;line-height:1.8;margin:3pt 0 0 46pt;color:#c0392b}
.st{font-size:11.5pt;line-height:1.8;margin:8pt 0 0 22pt;font-weight:bold;color:#0b5394;break-after:avoid}
.zh{font-size:10.5pt;line-height:1.75;margin:3pt 0 2pt 46pt;color:#444}
.und{background:#f5f5f5;border-left:3pt solid #9aa0a6;padding:5pt 12pt 6pt;margin:7pt 0 6pt 46pt;font-size:10.5pt;line-height:1.75;color:#333;break-inside:avoid}
.und p{margin:1pt 0}.und .ut{font-weight:bold;color:#5f6368}
.und table{margin:3pt 0 4pt!important;font-size:10pt;min-width:0;background:#fff}
.und td{padding:3pt 9pt!important}
.und tr td:first-child{font-weight:bold;white-space:nowrap}
.fg{margin:5pt 0 6pt 46pt;break-inside:avoid;break-before:avoid}.fg img{border:.5pt solid #ddd;border-radius:3pt;max-width:100%}
.rw{display:flex;align-items:center;gap:14pt;break-inside:avoid}.rw table{min-width:0!important}.rw img{border:.5pt solid #ddd;border-radius:3pt}
td:first-child{white-space:nowrap}
.tw{break-before:auto;display:flex;gap:14pt;align-items:center;flex-wrap:wrap}
.syl{background:#eaf1fd;border-left:3pt solid #1a73e8;padding:6pt 12pt;margin:8pt 0 4pt;font-size:9.8pt;line-height:1.6;color:#222;break-inside:avoid}
.syl p{margin:1pt 0;padding-left:16pt;text-indent:-16pt}
.syl p.sb{padding-left:34pt}
table{width:auto!important;min-width:62%;margin:4pt 0 6pt 46pt!important;font-size:11pt;break-inside:avoid}
td,th{padding:5pt 12pt!important;line-height:1.6}
.nm{font-size:7pt;color:#b06000;border:.6pt solid #e0a030;border-radius:2pt;padding:0 2pt;vertical-align:3pt;white-space:nowrap}
.k{break-inside:avoid}
.pb{break-after:page}
@media screen and (max-width:600px){.rw{display:block}.und,.fg{margin-left:0}table{display:block;overflow-x:auto;margin-left:0!important}.pt,.eq1,.cn,.no,.zh{margin-left:14pt}.lb,.st{margin-left:0}}
</style>'''
N='<span class="nm">非MS</span>'
f=lambda s:s.replace('[n]',N).replace('__','<span style="letter-spacing:-.5pt">______</span>')
out=[];i=0;block=[]
def flush():
    global block
    if block: out.append('<div class="k">'+''.join(block)+'</div>\n'); block=[]
while i<len(t):
    l=t[i]
    if l.startswith('# '): flush(); out+=[l,'','<hr class="h1rule">','',CSS,'']
    elif l=='@@FL': flush()
    elif l=='@@PB': flush(); out+=['<div class="pb"></div>','']
    elif l.startswith('## ') : flush(); out+=[l,'']
    elif l.startswith('### '): flush(); block.append('<h3>'+l[4:]+'</h3>')
    elif l==':::syl':
        flush(); i+=1; b=[]
        while t[i]!=':::':
            n,_,x=t[i].partition(' '); b.append(f'<p class="sb">{x}</p>' if len(n)>1 else f'<p><b>{n}</b>　{x}</p>'); i+=1
        out+=['<div class="syl">'+''.join(b)+'</div>','']
    elif l.startswith(':::und'):
        b=['<p class="ut">理解　'+l[7:]+'</p>']; i+=1
        while t[i]!=':::':
            if t[i].startswith('|'):
                b.append('<table><tbody>')
                while t[i].startswith('|'): b.append('<tr>'+''.join('<td>'+f(c.strip())+'</td>' for c in t[i].strip().strip('|').split('|'))+'</tr>'); i+=1
                b.append('</tbody></table>'); continue
            if t[i].startswith('! '):
                n,w,a=t[i][2:].split('|'); b.append(f'<img src="figs/{n}.png" width="{w}" alt="{a}" style="border:.5pt solid #ddd;border-radius:3pt;margin:3pt 0;background:#fff">'); i+=1; continue
            b.append('<p>'+f(t[i])+'</p>'); i+=1
        if block and block[-1].startswith('<h3'): block.append('<div class="und">'+''.join(b)+'</div>')
        else: flush(); out+=['<div class="und">'+''.join(b)+'</div>','']
    elif l.startswith('!! '):
        im=[x.strip().split('|') for x in l[3:].split(';;')]
        block.append('<div class="fg tw">'+''.join(f'<img src="figs/{n}.png" width="{w}" alt="{a}">' for n,w,a in im)+'</div>')
    elif l.startswith('!> '):
        n,w,a=l[3:].split('|'); T=block.pop(); assert T.startswith('<table'); block.append(f'<div class="rw">{T}<img src="figs/{n}.png" width="{w}" alt="{a}"></div>')
    elif l.startswith('! '):
        n,w,a=l[2:].split('|'); block.append(f'<div class="fg"><img src="figs/{n}.png" width="{w}" alt="{a}"></div>')
    elif l.startswith('|'):
        r=[]
        while i<len(t) and t[i].startswith('|'): r.append([f(c.strip()) for c in t[i].strip().strip('|').split('|')]); i+=1
        h=''.join(f'<th>{c}</th>' for c in r[0]); b=''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r[2:])
        block.append(f'<table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'); continue
    elif l[:2] in ('@ ','- ','= ','~ ','x ','? ','* '):
        c={'@':'lb','-':'pt','=':'cn','~':'eq1','x':'no','?':'zh','*':'st'}[l[0]]; x=f(l[2:])
        if l[0]=='x': x='✗　'+x
        if l[0]=='*': x='★　'+x
        if l[0]=='@' and block and not block[-1].startswith('<h3') and not block[-1].startswith('<p class="lb"'): flush()
        block.append(f'<p class="{c}">{x}</p>')
    i+=1
flush()
open(S+'chem_topic12_v3.md','w',encoding='utf-8').write('\n'.join(out))
