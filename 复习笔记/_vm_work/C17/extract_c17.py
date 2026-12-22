# -*- coding: utf-8 -*-
"""主题 17 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C17/extract_c17.py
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
SME = ROOT / "SME_Chem_Notes" / "17-carbonyl-compounds"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "mech": (SME / "reactions-of-aldehydes-and-ketones-with-hcn.pdf", 2, [(112, 30, 525, 388)], 2.0),
    "dnph": (ROOT / "教材" / "18_p350-366.pdf", 7, [(334, 374, 550, 660)], 1.6),
    "tollens": (ROOT / "教材" / "18_p350-366.pdf", 8, [(312, 344, 524, 626)], 1.6),
    "fehling": (ROOT / "教材" / "18_p350-366.pdf", 9, [(140, 298, 245, 455)], 2.6),
    "yellow": (ROOT / "教材" / "18_p350-366.pdf", 10, [(46, 262, 284, 420)], 1.7),
    "cond": (SME / "testing-for-carbonyl-compounds.pdf", 1, [(45, 530, 575, 700)], 1.9),
    "msmech": (PP / "9701_s23_ms_23.pdf", 11, [(230, 80, 640, 226)], 2.6),
    "three": (PP / "9701_w22_qp_12.pdf", 14, [(88, 490, 575, 682)], 2.2),
    "steroid": (PP / "9701_w25_qp_12.pdf", 12, [(200, 82, 430, 235)], 2.4),
    "jasmone": (PP / "9701_w17_qp_12.pdf", 13, [(222, 315, 375, 462)], 2.4),
    "selective": (PP / "9701_s23_qp_11.pdf", 13, [(100, 118, 485, 326)], 2.2),
    "fourpick": (PP / "9701_s22_qp_12.pdf", 13, [(45, 293, 556, 452)], 2.2),
    "carvone": (PP / "9701_w20_qp_11.pdf", 9, [(235, 205, 405, 300), (45, 352, 585, 434)], 2.2),
    "hcn": (SME / "reactions-of-aldehydes-and-ketones.pdf", 2, [(60, 112, 540, 385)], 1.9),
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
    draw("seven", [('CCCCC=O', 'pentanal'), ('CCC(C)C=O', '2-methylbutanal'), ('CC(C)CC=O', '3-methylbutanal'), ('CC(C)(C)C=O', 'dimethylpropanal'), ('CCCC(C)=O', 'pentan-2-one'), ('CC(C)C(C)=O', '3-methylbutanone'), ('CCC(=O)CC', 'pentan-3-one')], 4, (300, 200), False, font=40)
