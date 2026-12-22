# -*- coding: utf-8 -*-
"""主题 18 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C18/extract_c18.py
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
SME = ROOT / "SME_Chem_Notes" / "18-carboxylic-acids-and-derivatives"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "nitrile": (SME / "carboxylic-acids.pdf", 3, [(40, 30, 572, 438)], 1.9),
    "hyd": (SME / "carboxylic-acids.pdf", 4, [(50, 38, 545, 398)], 1.9),
    "form": (SME / "esters.pdf", 1, [(40, 492, 560, 640)], 1.9),
    "paths": (PP / "9701_s18_qp_11.pdf", 10, [(72, 562, 525, 738)], 2.2),
    "lactide": (PP / "9701_s17_qp_11.pdf", 9, [(250, 80, 352, 168)], 2.4),
    "trigly": (PP / "9701_s23_qp_11.pdf", 14, [(210, 292, 412, 402)], 2.4),
    "four": (PP / "9701_s25_qp_13.pdf", 12, [(125, 448, 470, 595)], 2.2),
    "compz": (PP / "9701_w20_qp_12.pdf", 9, [(215, 300, 398, 425)], 2.4),
    "lactone": (PP / "9701_w23_qp_11.pdf", 14, [(228, 288, 348, 372), (145, 405, 452, 605)], 2.2),
    "testx": (PP / "9701_m24_qp_12.pdf", 13, [(90, 396, 512, 494)], 2.2),
    "threeest": (PP / "9701_w19_qp_11.pdf", 16, [(55, 218, 552, 328)], 2.2),
    "citric": (PP / "9701_s21_ms_23.pdf", 9, [(130, 143, 480, 222)], 2.8),
    "apples": (PP / "9701_s24_qp_12.pdf", 12, [(150, 382, 455, 470)], 2.2),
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
    draw("c4", [('O=COCCC', 'propyl methanoate'), ('O=COC(C)C', '1-methylethyl methanoate'), ('CC(=O)OCC', 'ethyl ethanoate'), ('CCC(=O)OC', 'methyl propanoate')], 4, (300, 200), False, font=40)
