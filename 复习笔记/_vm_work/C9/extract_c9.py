# -*- coding: utf-8 -*-
"""主题 9 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C9/extract_c9.py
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
SME = ROOT / "SME_Chem_Notes" / "9-the-periodic-table-chemical-periodicity"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "radii": (PP / "9701_s18_qp_21.pdf", 8, [(60, 104, 545, 300)], 2.2),
    "mp": (PP / "9701_w16_qp_22.pdf", 7, [(150, 82, 440, 345)], 2.0),
    "cond": (PP / "9701_s25_qp_24.pdf", 2, [(80, 258, 510, 502)], 1.8),
    "four": (PP / "9701_s18_qp_12.pdf", 5, [(55, 108, 500, 440)], 1.8),
    "eight": (PP / "9701_w16_qp_11.pdf", 6, [(180, 268, 420, 458)], 2.0),
    "ie": (PP / "9701_s17_qp_13.pdf", 6, [(75, 98, 520, 438)], 1.8),
    "oxides": (ROOT / "教材" / "10_p225-246.pdf", 14, [(330, 78, 580, 318)], 2.0),
    "dimer": (ROOT / "教材" / "10_p225-246.pdf", 16, [(340, 285, 572, 492)], 2.0),
    "sulfur": (ROOT / "教材" / "10_p225-246.pdf", 11, [(326, 114, 482, 334)], 1.8),
    "pcl5": (ROOT / "教材" / "10_p225-246.pdf", 17, [(308, 168, 546, 346)], 1.8),
    "scheme": (PP / "9701_m25_qp_22.pdf", 3, [(85, 82, 510, 258)], 2.0),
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

