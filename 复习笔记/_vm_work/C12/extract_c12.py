# -*- coding: utf-8 -*-
"""主题 12 图源。从教材、SME 和真题原卷裁切配图，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C12/extract_c12.py
资料不在本仓库时，用环境变量 CHEM_REPO 指向 caie-9701-chemistry 的根目录。
坐标在 base 倍率渲染图上量取，再按 out 倍率输出。页码为 PDF 内从 0 开始的索引。
"""
import os
from pathlib import Path
import pymupdf

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("CHEM_REPO", HERE.parents[2]))
OUT = HERE / "figs"
BOOK = ROOT / "教材" / "13_p272-280.pdf"          # 印刷页 = 索引 + 272
SME = ROOT / "SME_Chem_Notes" / "12-nitrogen-and-sulfur"
QP = ROOT / "化学真题逐题索引" / "pdf"
B, E = 1.45, 1.2146

FIGS = {
    "n2":        (BOOK, 2, (98, 832, 462, 952), B, 3.2),
    "lightning": (BOOK, 2, (488, 630, 832, 824), B, 2.4),
    "nh3":       (BOOK, 3, (440, 468, 800, 594), B, 3.4),
    "nh4":       (BOOK, 3, (560, 748, 680, 836), B, 3.4),
    "prep_nh3":  (BOOK, 4, (106, 758, 462, 978), B, 3.0),
    "smog":      (BOOK, 5, (488, 600, 796, 810), B, 2.4),
    "converter": (SME / "nitrogen-oxides.pdf", 1, (50, 62, 550, 379), 1.0, 2.4),
    "pan":       (SME / "nitrogen-oxides.pdf", 3, (50, 30, 550, 572), 1.0, 2.2),
    "scheme":    (QP / "9701_m24_qp_22.pdf", 7, (104, 276, 624, 432), E, 3.0),
    "salts":     (QP / "9701_s25_qp_13.pdf", 8, (176, 102, 546, 134), E, 3.2),
}


def main():
    OUT.mkdir(exist_ok=True)
    for name, (src, page, box, base, out) in FIGS.items():
        with pymupdf.open(src) as doc:
            clip = pymupdf.Rect(*(v / base for v in box)) & doc[page].rect
            pix = doc[page].get_pixmap(matrix=pymupdf.Matrix(out, out), clip=clip)
            pix.save(OUT / f"{name}.png")
            print(f"{name:12} {pix.width}x{pix.height}  {src.name} p{page + 1}")


if __name__ == "__main__":
    main()
