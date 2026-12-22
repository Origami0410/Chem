# -*- coding: utf-8 -*-
"""主题 14 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C14/extract_c14.py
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
BOOK = ROOT / "教材" / "15_p303-323.pdf"            # 印刷页 = 页码 + 302
SME = ROOT / "SME_Chem_Notes" / "14-hydrocarbons"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "dark": (BOOK, 7, [(44, 84, 286, 297)], 2.6),
    "apparatus": (PP / "9701_s18_qp_12.pdf", 12, [(78, 232, 520, 438)], 2.4),
    "pan": (PP / "9701_s25_qp_13.pdf", 10, [(92, 282, 514, 552)], 2.0),
    "summary": (SME / "reactions-of-alkenes.pdf", 2, [(46, 82, 556, 620)], 1.9),
    "steps": (PP / "9701_s23_qp_22.pdf", 8, [(100, 100, 516, 382)], 2.4),
    "oxidation": (BOOK, 13, [(52, 145, 290, 402)], 2.8),
    "termite": (PP / "9701_w16_qp_12.pdf", 15, [(200, 214, 398, 298)], 3.0),
    "carotene": (PP / "9701_w23_qp_11.pdf", 11, [(68, 250, 522, 342)], 2.6),
    "retro": (PP / "9701_s21_qp_12.pdf", 8, [(104, 556, 500, 624), (104, 662, 500, 758)], 2.6),
    "polymer": (BOOK, 14, [(70, 254, 296, 317)], 3.2),
    "tubes": (BOOK, 11, [(338, 396, 524, 578)], 2.4),
    "br2": (PP / "9701_w24_ms_22.pdf", 10, [(124, 76, 334, 166)], 3.0),
    "hbr": (PP / "9701_m22_ms_22.pdf", 7, [(122, 272, 502, 394)], 2.6),
    "arrows": (PP / "9701_s21_qp_13.pdf", 8, [(66, 200, 454, 306), (66, 432, 454, 542)], 2.4),
    "cation": (ROOT / "教材" / "14_p281-302.pdf", 16, [(320, 190, 588, 292)], 3.0),
}

LIMONENE = [("CC1=CCC(CC1)C(C)=C", "limonene"), ("CC1CCC(CC1)C(C)C", "excess H2(g), Ni"),
            ("CC1(Br)CCC(CC1Br)C(C)(Br)CBr", "excess Br2 in the dark"), ("CC1(Cl)CCC(CC1)C(C)(C)Cl", "excess HCl(g), major"),
            ("CC1(O)CCC(CC1O)C(C)(O)CO", "cold dilute acidified KMnO4"),
            ("CC(=O)CCC(CC(=O)O)C(C)=O", "hot conc. acidified KMnO4, + CO2")]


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


def draw(name, items, cols, size, star=True):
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
    o = d.drawOptions(); o.useBWAtomPalette(); o.bondLineWidth = 3; o.legendFontSize = 26; o.annotationFontScale = 1.1
    o.fixedBondLength = 46; o.padding = 0.06; o.setAnnotationColour((0.85, 0, 0, 1))
    d.DrawMolecules(ms, legends=[t for _, t in items]); d.FinishDrawing()
    Image.open(io.BytesIO(d.GetDrawingText())).convert("RGB").save(OUT / f"{name}.png"); print(name, "自绘")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True); crop()
    draw("limonene", LIMONENE, 3, (520, 330), False)
