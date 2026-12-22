# -*- coding: utf-8 -*-
"""主题 22 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C22/extract_c22.py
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
SME = ROOT / "SME_Chem_Notes" / "22-analytical-techniques"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "three": (PP / "9701_w21_qp_11.pdf", 11, [(60, 78, 540, 580)], 1.8),
    "four": (PP / "9701_m22_qp_12.pdf", 16, [(42, 92, 556, 492)], 1.8),
    "abcd": (PP / "9701_s25_qp_23.pdf", 10, [(20, 222, 566, 478)], 2.0),
    "hn": (PP / "9701_m19_qp_22.pdf", 11, [(82, 316, 520, 542)], 2.0),
    "cu": (PP / "9701_s23_qp_23.pdf", 3, [(140, 82, 440, 290)], 2.0),
    "cl2": (PP / "9701_w24_qp_11.pdf", 16, [(135, 98, 460, 306)], 2.0),
    "xy": (PP / "9701_w25_qp_21.pdf", 14, [(185, 82, 440, 178), (75, 245, 520, 484)], 2.0),
    "dcl": (PP / "9701_m25_qp_22.pdf", 4, [(90, 300, 505, 486)], 2.0),
    "propanone": (ROOT / "教材" / "03_p036-073.pdf", 9, [(62, 84, 300, 188)], 2.4),
    "ethanol": (ROOT / "教材" / "03_p036-073.pdf", 10, [(48, 288, 292, 412)], 2.4),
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

