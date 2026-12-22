# -*- coding: utf-8 -*-
"""主题 13 图源。从教材、SME、真题和评分原卷裁切配图，并用 RDKit 绘制标星结构，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C13/extract_c13.py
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
BOOK = ROOT / "教材" / "14_p281-302.pdf"            # 印刷页 = 页码 + 280
SME = ROOT / "SME_Chem_Notes" / "13-an-introduction-to-as-level-organic-chemistry"
PP = ROOT / "化学真题逐题索引" / "pdf"

FIGS = {
    "skeletal": (BOOK, 8, [(66, 90, 572, 422)], 2.2),
    "numbering": (SME / "naming-of-organic-compounds.pdf", 2, [(128, 322, 478, 546)], 2.2),
    "fission": (SME / "characteristic-organic-reactions.pdf", 3, [(55, 34, 550, 394)], 2.2),
    "hcn": (PP / "9701_s15_qp_12.pdf", 15, [(70, 188, 584, 258)], 2.6),
    "pi": (BOOK, 10, [(72, 452, 312, 560)], 3.2),
    "overlap": (PP / "9701_s24_ms_21.pdf", 10, [(116, 124, 720, 424)], 2.0),
    "planar": (SME / "planarity-of-organic-molecules.pdf", 3, [(55, 34, 552, 360)], 2.0),
    "planarq": (PP / "9701_s15_qp_12.pdf", 14, [(120, 572, 480, 712)], 2.8),
    "alcohols": (PP / "9701_s15_ms_21.pdf", 5, [(105, 102, 446, 322)], 2.6),
    "geo": (BOOK, 13, [(56, 394, 302, 454)], 3.2),
    "c4h8q": (PP / "9701_s20_qp_23.pdf", 10, [(150, 94, 444, 156)], 3.0),
    "enant": (PP / "9701_w16_ms_22.pdf", 6, [(128, 142, 334, 304)], 2.8),
    "ring": (SME / "chirality.pdf", 4, [(50, 36, 553, 326)], 2.0),
    "terpinen": (PP / "9701_s16_qp_12.pdf", 15, [(252, 416, 352, 566)], 2.6),
    "hbcd": (PP / "9701_s16_qp_12.pdf", 15, [(226, 84, 374, 214)], 2.6),
    "eight": (PP / "9701_s22_qp_12.pdf", 9, [(208, 624, 390, 690)], 3.2),
}

STEROIDS = [("CC12CCC(=O)C=C1CCC1C2C(=O)CC2(C)C1CCC2(O)C(=O)CO", "cortisone   6"),
            ("CC12CCC3C(CCC4=CC(=O)CCC43C)C1CCC2O", "testosterone   6"),
            ("CC(=O)C1CCC2C3CCC4=CC(=O)CCC4(C)C3CCC12C", "progesterone   6")]
C4H8 = [("C=CCC", "but-1-ene"), ("C/C=C\\C", "cis-but-2-ene"), ("C/C=C/C", "trans-but-2-ene"),
        ("C=C(C)C", "methylpropene"), ("C1CCC1", "cyclobutane"), ("CC1CC1", "methylcyclopropane")]
C5OH = [("CCCCCO", "pentan-1-ol"), ("CCC(C)CO", "2-methylbutan-1-ol"), ("CC(C)CCO", "3-methylbutan-1-ol"),
        ("CC(C)(C)CO", "2,2-dimethylpropan-1-ol"), ("CCCC(C)O", "pentan-2-ol"), ("CCC(O)CC", "pentan-3-ol"),
        ("CC(C)C(C)O", "3-methylbutan-2-ol"), ("CCC(C)(C)O", "2-methylbutan-2-ol")]
VMOL = [("COC(=O)CC1CCC(=O)C1C/C=C/CC", "V   2 chiral centres + 1 C=C")]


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
    draw("steroids", STEROIDS, 3, (560, 380)); draw("c4h8", C4H8, 3, (340, 190), False)
    draw("c5oh", C5OH, 4, (400, 230), font=36); draw("vmol", VMOL, 1, (560, 340))
