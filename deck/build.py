# -*- coding: utf-8 -*-
"""入口：生成 VibeCanvas 项目介绍 PPT。

用法：python deck/build.py
输出：项目根目录下的 VibeCanvas-项目介绍.pptx
"""

import os
import sys

from pptx import Presentation
from pptx.util import Inches

import slides


OUTPUT = os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "VibeCanvas-项目介绍.pptx",
)

PAGES = [
    slides.s01_cover,
    slides.s02_toc,
    slides.s03_scene,
    slides.s04_scope,
    slides.s05_difference,
    slides.s06_architecture,
    slides.s07_tradeoffs,
    slides.s08_constraints,
    slides.s09_code,
    slides.s10_method,
    slides.s11_case1a,
    slides.s12_case1b,
    slides.s13_case2a,
    slides.s14_case2b,
    slides.s15_case3,
    slides.s16_repro,
    slides.s17_measure,
    slides.s18_determinism,
    slides.s19_resources,
    slides.s20_validation,
    slides.s21_failures,
    slides.s22_perf,
    slides.s23_evolution,
    slides.s24_turning,
    slides.s25_limits,
    slides.s26_appendix,
    slides.s27_end,
]


def main():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    for build_page in PAGES:
        build_page(prs)

    prs.core_properties.title = "VibeCanvas · 校园多模态创意与海报微工坊"
    prs.core_properties.subject = "传智杯 AI 创新应用挑战赛 2026 省赛 · 项目介绍"
    prs.core_properties.author = "VibeCanvas"
    prs.core_properties.comments = "由 deck/ 下的 python-pptx 脚本生成，可重新运行覆盖。"

    prs.save(OUTPUT)
    print(f"已生成 {OUTPUT}（{len(prs.slides)} 页）")


if __name__ == "__main__":
    sys.exit(main())
