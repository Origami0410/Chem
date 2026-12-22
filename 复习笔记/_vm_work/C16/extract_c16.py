# -*- coding: utf-8 -*-
"""主题 16 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C16/extract_c16.py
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
SME = ROOT / "SME_Chem_Notes" / "16-hydroxy-compounds"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "class": (ROOT / "教材" / "17_p335-349.pdf", 4, [(68, 298, 318, 380)], 2.6),
    "distil": (SME / "reactions-of-alcohols.pdf", 4, [(55, 55, 548, 500)], 1.9),
    "dehyd": (ROOT / "教材" / "17_p335-349.pdf", 10, [(70, 312, 312, 508)], 2.4),
    "tubes": (ROOT / "教材" / "17_p335-349.pdf", 11, [(58, 352, 287, 588)], 2.2),
    "sodium": (ROOT / "教材" / "17_p335-349.pdf", 8, [(78, 84, 316, 364)], 1.8),
    "iodoform": (SME / "classifying-and-testing-for-alcohols.pdf", 4, [(45, 280, 562, 622)], 1.9),
    "air": (PP / "9701_s20_qp_11.pdf", 13, [(84, 186, 508, 404)], 2.2),
    "illudin": (PP / "9701_m23_qp_12.pdf", 10, [(145, 352, 448, 476)], 2.4),
    "cortisone": (PP / "9701_s21_qp_12.pdf", 15, [(198, 352, 402, 498)], 2.4),
    "acid": (SME / "acidity-of-alcohols.pdf", 2, [(40, 30, 555, 250), (40, 418, 555, 602)], 1.8),
    "burn": (PP / "9701_w25_qp_11.pdf", 14, [(80, 152, 512, 232)], 2.4),
    "iodo4": (PP / "9701_w23_qp_11.pdf", 12, [(105, 312, 496, 432)], 2.4),
    "menthol": (PP / "9701_m19_qp_12.pdf", 9, [(200, 400, 420, 524), (98, 586, 520, 716)], 2.2),
    "diols": (PP / "9701_w19_qp_11.pdf", 15, [(125, 474, 475, 610)], 2.4),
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
    draw("five", [('C=C(CC)CCC', '2-ethylpent-1-ene'), ('C/C=C(C)/CCC', '3-methylhex-2-ene'), ('C/C=C(C)\\CCC', '3-methylhex-2-ene'), ('CC/C(C)=C/CC', '3-methylhex-3-ene'), ('CC/C(C)=C\\CC', '3-methylhex-3-ene')], 5, (300, 210), False, font=40)
