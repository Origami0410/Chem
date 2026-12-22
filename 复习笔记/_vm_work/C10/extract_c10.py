# -*- coding: utf-8 -*-
"""主题 10 图源。重新裁切教材、SME 和真题原卷中的配图，写入同级 figs/。

用法（仓库根目录）  python 复习笔记/_vm_work/C10/extract_c10.py
资料不在本仓库时，用环境变量 CHEM_REPO 指向 caie-9701-chemistry 的根目录。
坐标在 base 倍率渲染图上量取，再按 out 倍率输出。页码为 PDF 内从 0 开始的索引。
"""
import os
from pathlib import Path
import pymupdf

HERE = Path(__file__).resolve().parent
ROOT = Path(os.environ.get("CHEM_REPO", HERE.parents[2]))
OUT = HERE / "figs"
BOOK = ROOT / "教材"
SME = ROOT / "SME_Chem_Notes" / "10-group-2"
QP = ROOT / "化学真题逐题索引" / "pdf"
E = 1.3878   # 试卷页量图倍率

FIGS = {
    # 教材第 11 章分卷，印刷页 = 索引 + 247
    "mp":          (BOOK / "11_p247-259.pdf", 3, (540, 140, 918, 386), 1.6, 2.8),
    "density":     (BOOK / "11_p247-259.pdf", 3, (540, 426, 918, 656), 1.6, 2.8),
    "burning_mg":  (BOOK / "11_p247-259.pdf", 5, (538, 144, 924, 608), 1.6, 2.2),
    "flames":      (BOOK / "11_p247-259.pdf", 6, (78, 139, 881, 457), 1.6, 2.2),
    "cold_water":  (BOOK / "11_p247-259.pdf", 6, (494, 706, 880, 852), 1.6, 3.2),
    "steam":       (BOOK / "11_p247-259.pdf", 7, (117, 321, 500, 605), 1.6, 2.6),
    "barium":      (BOOK / "11_p247-259.pdf", 7, (536, 141, 919, 553), 1.6, 2.2),
    # 教材第 19 章，印刷页 = 索引 + 380
    "polarise":    (BOOK / "20_p380-401.pdf", 11, (70, 298, 376, 386), 1.6, 3.2),
    "ie":          (SME / "physical-and-chemical-trends-in-group-2.pdf", 1, (62, 30, 600, 590), 1.1, 2.4),
    # 真题原卷
    "radius":      (QP / "9701_w16_qp_21.pdf", 5, (196, 172, 634, 416), E, 3.0),
    "flow":        (QP / "9701_m16_qp_22.pdf", 2, (90, 114, 736, 332), E, 3.0),
    "count_ppt":   (QP / "9701_s16_qp_13.pdf", 5, (158, 118, 668, 254), E, 3.0),
    "routes":      (QP / "9701_w18_qp_11.pdf", 13, (92, 558, 748, 722), E, 3.0),
    "sr_two":      (QP / "9701_w19_qp_22.pdf", 5, (174, 706, 652, 778), E, 3.0),
    "litmus":      (QP / "9701_m20_qp_12.pdf", 5, (134, 150, 692, 340), E, 3.0),
    "ca_scheme":   (QP / "9701_w21_qp_21.pdf", 5, (160, 116, 668, 342), E, 3.0),
    "trough":      (QP / "9701_s22_qp_11.pdf", 7, (198, 116, 628, 270), E, 3.0),
    "tubes":       (QP / "9701_w22_qp_12.pdf", 9, (138, 118, 688, 332), E, 3.0),
    "mg_scheme":   (QP / "9701_w22_qp_21.pdf", 3, (206, 402, 622, 682), E, 3.0),
    "ba_scheme":   (QP / "9701_w23_qp_21.pdf", 5, (168, 154, 660, 380), E, 3.0),
    "missing":     (QP / "9701_w23_qp_12.pdf", 8, (98, 120, 724, 520), E, 3.0),
    "indicator":   (QP / "9701_m24_qp_12.pdf", 8, (74, 494, 752, 658), E, 3.0),
    "mxyz":        (QP / "9701_m25_qp_12.pdf", 6, (188, 600, 636, 654), E, 3.0),
    "qr":          (QP / "9701_s25_qp_14.pdf", 8, (248, 828, 576, 914), E, 3.0),
}


def main():
    OUT.mkdir(exist_ok=True)
    for name, (src, page, box, base, out) in FIGS.items():
        with pymupdf.open(src) as doc:
            clip = pymupdf.Rect(*(v / base for v in box))
            pix = doc[page].get_pixmap(matrix=pymupdf.Matrix(out, out), clip=clip)
            pix.save(OUT / f"{name}.png")
            print(f"{name:12} {pix.width}x{pix.height}  {src.name} p{page + 1}")


if __name__ == "__main__":
    main()
