# -*- coding: utf-8 -*-
"""主题 20 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C20/extract_c20.py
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
SME = ROOT / "SME_Chem_Notes" / "20-polymerisation"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "unit": (SME / "addition-polymerisation.pdf", 3, [(60, 168, 540, 678)], 1.7),
    "pvc": (ROOT / "教材" / "15_p303-323.pdf", 15, [(44, 122, 288, 208)], 2.4),
    "bu": (PP / "9701_m17_ms_22.pdf", 5, [(116, 90, 222, 150)], 2.8),
    "two": (PP / "9701_w25_ms_21.pdf", 11, [(146, 288, 300, 350)], 2.8),
    "side": (PP / "9701_m20_qp_12.pdf", 8, [(210, 466, 370, 545), (85, 572, 510, 692)], 2.2),
    "diene": (PP / "9701_s22_qp_11.pdf", 13, [(180, 446, 420, 530), (80, 580, 518, 656)], 2.2),
    "ring": (PP / "9701_s22_qp_12.pdf", 14, [(115, 532, 465, 792)], 2.0),
    "trimer": (PP / "9701_s16_qp_11.pdf", 14, [(70, 330, 515, 488)], 2.2),
    "cis": (PP / "9701_w22_qp_11.pdf", 13, [(60, 132, 535, 214)], 2.2),
    "co": (PP / "9701_w24_qp_11.pdf", 15, [(140, 326, 460, 436)], 2.4),
    "acetate": (PP / "9701_w25_qp_12.pdf", 14, [(178, 82, 412, 238), (80, 262, 525, 396)], 2.2),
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

