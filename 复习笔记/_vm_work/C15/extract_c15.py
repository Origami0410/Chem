# -*- coding: utf-8 -*-
"""主题 15 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C15/extract_c15.py
资料不在本仓库时，用环境变量 CHEM_REPO 指向 caie-9701-chemistry 的根目录。自绘图需要 rdkit。
box 单位为 PDF 点，页码从 1 开始。多个 box 上下拼接。
"""
import io, os
from pathlib import Path
import pymupdf
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("CHEM_REPO", HERE.parents[2]))
OUT = HERE / "figs"
SME = ROOT / "SME_Chem_Notes" / "15-halogen-compounds"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "making": (SME / "producing-halogenoalkanes.pdf", 5, [(40, 16, 562, 424)], 1.9),
    "reflux": (ROOT / "教材" / "16_p324-334.pdf", 5, [(84, 106, 302, 332)], 2.4),
    "sn2": (PP / "9701_w17_ms_21.pdf", 5, [(118, 322, 424, 402)], 3.0),
    "cn": (PP / "9701_s22_ms_22.pdf", 12, [(126, 317, 306, 420)], 2.8),
    "sn1": (PP / "9701_s24_ms_22.pdf", 11, [(129, 80, 734, 186)], 2.2),
    "profile": (PP / "9701_s24_ms_23.pdf", 10, [(128, 80, 306, 198)], 2.8),
    "hump": (PP / "9701_s15_qp_13.pdf", 12, [(172, 90, 428, 286)], 2.4),
    "ts": (PP / "9701_w19_qp_12.pdf", 9, [(116, 122, 474, 362)], 2.2),
    "quick": (PP / "9701_s15_qp_11.pdf", 9, [(76, 602, 520, 712)], 2.4),
    "base": (PP / "9701_w21_qp_11.pdf", 7, [(98, 478, 530, 580)], 2.4),
    "first": (PP / "9701_w25_qp_11.pdf", 11, [(236, 122, 352, 224)], 2.6),
    "jj": (PP / "9701_s22_qp_13.pdf", 13, [(44, 98, 554, 326)], 2.0),
}



def crop():
    for name, (src, page, boxes, z) in FIGS.items():
        with pymupdf.open(src) as doc:
            pg, parts = doc[page - 1], []
            for b in boxes:
                p = pg.get_pixmap(matrix=pymupdf.Matrix(z, z), clip=pymupdf.Rect(b) & pg.rect)
                parts.append(Image.frombytes("RGB", (p.width, p.height), p.samples))
        im = Image.new("RGB", (max(p.width for p in parts), sum(p.height for p in parts)), "white"); y = 0
        for p in parts: im.paste(p, (0, y)); y += p.height
        im.save(OUT / f"{name}.png"); print(f"{name:10} {im.size}  {src.name} p{page}")


def draw(name, items, cols, size, star=True, font=26):
    """画键线式网格。star 为真时在手性碳上标 *。"""
    from rdkit import Chem
    from rdkit.Chem import rdDepictor
    from rdkit.Chem.Draw import rdMolDraw2D
    rdDepictor.SetPreferCoordGen(True)
    ms = []
    for smi, _ in items:
        m = Chem.MolFromSmiles(smi)
        if star:
            for i, _c in Chem.FindMolChiralCenters(m, includeUnassigned=True, useLegacyImplementation=False):
                m.GetAtomWithIdx(i).SetProp("atomNote", "*")
        rdDepictor.Compute2DCoords(m); ms.append(m)
    rows = -(-len(items) // cols)
    d = rdMolDraw2D.MolDraw2DCairo(cols * size[0], rows * size[1], size[0], size[1])
    o = d.drawOptions(); o.useBWAtomPalette(); o.bondLineWidth = 3; o.legendFontSize = font; o.annotationFontScale = 1.1
    o.fixedBondLength = 46; o.padding = 0.06; o.setAnnotationColour((0.85, 0, 0, 1))
    d.DrawMolecules(ms, legends=[t for _, t in items]); d.FinishDrawing()
    Image.open(io.BytesIO(d.GetDrawingText())).convert("RGB").save(OUT / f"{name}.png"); print(name, "自绘")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); crop()
    draw("hub", [('CCC(C)Br', '2-bromobutane'), ('CCC(C)O', 'NaOH(aq)'), ('CCC(C)C#N', 'KCN, ethanol'), ('CCC(C)N', 'NH3, ethanol'), ('C=CCC', 'but-1-ene'), ('C/C=C/C', 'trans-but-2-ene'), ('C/C=C\\C', 'cis-but-2-ene')], 4, (400, 220), False, font=38)
