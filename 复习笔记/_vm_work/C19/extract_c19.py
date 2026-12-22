# -*- coding: utf-8 -*-
"""主题 19 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C19/extract_c19.py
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
SME = ROOT / "SME_Chem_Notes" / "19-nitrogen-compounds"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "amine": (SME / "making-amines.pdf", 1, [(55, 562, 545, 688)], 1.9),
    "kcn": (SME / "nitriles-and-hydroxynitriles.pdf", 2, [(45, 30, 552, 178)], 1.9),
    "mech": (SME / "nitriles-and-hydroxynitriles.pdf", 3, [(112, 160, 500, 502)], 1.9),
    "hydro": (SME / "nitriles-and-hydroxynitriles.pdf", 4, [(45, 258, 550, 655)], 1.9),
    "where": (PP / "9701_w24_qp_11.pdf", 13, [(68, 262, 530, 332)], 2.3),
    "ts": (PP / "9701_w19_qp_12.pdf", 9, [(118, 124, 465, 240)], 2.3),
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
    draw("four", [('CCN', 'ethylamine'), ('CCC#N', 'propanenitrile'), ('CC(O)C#N', '2-hydroxypropanenitrile'), ('CC(C)(O)C#N', '2-hydroxy-2-methylpropanenitrile')], 4, (330, 230), False, font=36)
    draw("coni", [('C1CCNC(C1)CCC', 'coniine'), ('BrCCCCC(Br)CCC', '1,5-dibromooctane')], 2, (420, 230), False, font=40)
