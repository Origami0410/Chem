import json, pypdfium2 as pdfium, numpy as np, pdfplumber
m=json.load(open("qp_build.json"))
A=pdfium.PdfDocument("src.pdf"); B=pdfium.PdfDocument("../out/qp.pdf")
S=1.5
bad=[]; maxout=0
for op,npg in m["map"]:
    a=np.asarray(A[op-1].render(scale=S).to_pil().convert("L"),dtype=np.int16)
    b=np.asarray(B[npg-1].render(scale=S).to_pil().convert("L"),dtype=np.int16)
    assert a.shape==b.shape,(op,npg,a.shape,b.shape)
    d=np.abs(a-b)>24
    ys,xs=np.nonzero(d)
    # header number zone (pdf x 549..575, top 8..23)
    inzone=(xs>=550.5*S)&(xs<=567.5*S)&(ys>=10*S)&(ys<=21.5*S)
    out=int((~inzone).sum()); maxout=max(maxout,out)
    if out>0: bad.append((op,npg,out, (int(xs[~inzone].min()/S),int(ys[~inzone].min()/S),int(xs[~inzone].max()/S),int(ys[~inzone].max()/S)) ))
print("pages",len(m["map"]),"pages with diffs outside header number:",len(bad)); print(bad[:10])
# hidden text check
with pdfplumber.open("../out/qp.pdf") as pdf:
    off=0; de=[]
    for i,p in enumerate(pdf.pages):
        H=p.height
        off+=sum(1 for c in p.chars if c['top']<-1 or c['top']>H+1)
        t=(p.extract_text() or "").lower()
        if "differential" in t: de.append(i+1)
    print("chars outside page:",off,"pages mentioning 'differential':",de)
