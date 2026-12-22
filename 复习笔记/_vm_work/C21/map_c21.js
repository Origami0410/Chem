// Reaction map for Topic 21 (drawn, not taken from a source). Run: NODE_PATH=$(npm root -g) node map_c21.js
const {chromium}=require('playwright'),path=require('path');
const C={sub:'#1d4ed8',eli:'#b45309',add:'#15803d',ox:'#b91c1c',red:'#7e22ce',hyd:'#0e7490',con:'#92400e'};
const W=1240,H=800,bw=176,bh=54;
const N={alkane:[115,200,'alkane','R–H'],rx:[470,200,'halogenoalkane','R–X'],amine:[470,50,'primary amine','R–NH₂'],rcn:[810,200,'nitrile','R–CN'],
alkene:[115,430,'alkene','C=C'],roh:[470,430,'alcohol','R–OH'],cho:[810,430,'aldehyde','R–CHO'],acid:[1120,430,'carboxylic acid','R–COOH'],
diol:[115,660,'diol','–C(OH)–C(OH)–'],ket:[470,660,'ketone','R–CO–R′'],hn:[810,660,'hydroxynitrile','C(OH)–CN'],ester:[1120,660,'ester','R–COO–R′']};
let e='';
const mk=Object.entries(C).map(([k,c])=>`<marker id="m${k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="${c}"/></marker>`).join('');
function L(x1,y1,x2,y2,k,t,tx,ty,a='middle',w=2.2){e+=`<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${C[k]}" stroke-width="${w}" marker-end="url(#m${k})"/>`;T(t,tx,ty,k,a);}
function T(t,x,y,k,a){t.forEach((s,i)=>{e+=`<text x="${x}" y="${y+i*17}" text-anchor="${a}" class="l" fill="${C[k]}">${s}</text>`;});}
const h=bw/2,v=bh/2;
L(115+h,200,470-h,200,'sub',['X₂, UV light'],292,190);
L(470,200-v,470,50+v,'sub',['NH₃ in ethanol','heat under pressure'],480,118,'start');
L(470+h,200,810-h,200,'sub',['KCN in ethanol','heat　+1 C'],640,174);
L(115,430-v,115,200+v,'add',['H₂, Ni','heat'],125,310,'start');
L(140,430-v,395,200+v,'add',['HX, r.t.'],262,306,'end');
L(445,200+v,190,430-v,'eli',['NaOH in','ethanol, heat'],300,352,'start');
L(480,200+v,480,430-v,'sub',['NaOH(aq)','heat'],470,296,'end');
L(505,430-v,505,200+v,'sub',['PCl₅, SOCl₂, HX(g)','or KBr + conc. H₂SO₄'],515,310,'start');
L(115+h,420,470-h,420,'add',['steam, H₃PO₄'],292,411);
L(470-h,442,115+h,442,'eli',['conc. H₂SO₄ or Al₂O₃','heat'],292,461);
L(115,430+v,115,660-v,'ox',['cold dilute','acidified KMnO₄'],125,542,'start');
L(470+h,420,810-h,420,'ox',['1°　K₂Cr₂O₇/H⁺','distil'],640,394);
L(810-h,442,470+h,442,'red',['NaBH₄'],640,460);
L(810+h,430,1120-h,430,'ox',['K₂Cr₂O₇/H⁺','reflux'],965,404);
L(458,430+v,458,660-v,'ox',['2°　K₂Cr₂O₇/H⁺','heat'],448,542,'end');
L(484,660-v,484,430+v,'red',['NaBH₄'],494,575,'start');
L(810,430+v,810,660-v,'add',['HCN, KCN','heat　+1 C'],820,592,'start');
L(470+h,660,810-h,660,'add',['HCN, KCN'],640,650);T(['heat　+1 C'],640,680,'add','middle');
L(810+h-10,200+v,1090,430-v,'hyd',['H₂SO₄(aq) or HCl(aq)','reflux'],1015,300,'start');
L(1108,430+v,1108,660-v,'con',['R′OH','conc. H₂SO₄','heat'],1098,560,'end');
L(1134,660-v,1134,430+v,'hyd',['H₂SO₄(aq)','heat'],1144,550,'start');
e+=`<path d="M1040 ${430+v} C 980 520, 620 520, 540 ${430+v}" fill="none" stroke="${C.red}" stroke-width="2.2" marker-end="url(#mred)"/>`;T(['LiAlH₄ in dry ether, → 1° alcohol'],655,536,'red','middle');
let n='';for(const [x,y,a,b] of Object.values(N))n+=`<rect x="${x-h}" y="${y-v}" width="${bw}" height="${bh}" rx="9" fill="#f1f6ff" stroke="#0b3d91" stroke-width="1.8"/><text x="${x}" y="${y-4}" text-anchor="middle" class="n">${a}</text><text x="${x}" y="${y+16}" text-anchor="middle" class="f">${b}</text>`;
const LG=[['sub','substitution'],['eli','elimination'],['add','addition'],['ox','oxidation'],['red','reduction'],['hyd','hydrolysis'],['con','condensation']];
let g='';LG.forEach(([k,t],i)=>{const x=60+i*165;g+=`<line x1="${x}" y1="750" x2="${x+34}" y2="750" stroke="${C[k]}" stroke-width="3" marker-end="url(#m${k})"/><text x="${x+42}" y="755" class="g" fill="${C[k]}">${t}</text>`;});
const html=`<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H-20}"><style>text{font-family:"Noto Sans","DejaVu Sans","Noto Sans CJK SC",sans-serif}.n{font-size:16px;font-weight:700;fill:#0b3d91}.f{font-size:14px;fill:#334155}.l{font-size:14px;font-weight:600;paint-order:stroke;stroke:#fff;stroke-width:4px}.g{font-size:15px;font-weight:700}</style><defs>${mk}</defs>${e}${n}${g}</svg></body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:W,height:H-20},deviceScaleFactor:1.6});await p.setContent(html);await p.screenshot({path:path.join(__dirname,'figs','routes.png')});await b.close();})();
