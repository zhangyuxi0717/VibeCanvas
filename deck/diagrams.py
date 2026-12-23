# -*- coding: utf-8 -*-
"""复合图形：流程条、架构图、海报缩略图、调色板、多页条、时间轴。

这里只负责"画图"，具体写什么字由 slides.py 传入。
"""

from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE

from theme import (
    add_text, add_runs, add_block, card, pill, circle, rule, arrow,
    C, BG, INK, MUTED, FAINT, DEEP, ACCENT, SOFT, MIST, LINE, PAPER, PEACH,
    MONO,
)


def process_flow(slide, items, x, y, w, card_h, gap=0.38, notes_y=None):
    """横向流程条。items = [{no,title,body,note}]，note 画在卡片下方。"""
    n = len(items)
    cw = (w - gap * (n - 1)) / n
    for i, it in enumerate(items):
        cx = x + i * (cw + gap)
        card(slide, cx, y, cw, card_h, fill=PAPER, line=LINE, radius=0.07)
        add_text(slide, cx + 0.22, y + 0.18, 0.8, 0.22,
                 it["no"], 9.5, True, ACCENT, spc=120)
        add_text(slide, cx + 0.22, y + 0.5, cw - 0.44, 0.32,
                 it["title"], 15, True, INK)
        add_text(slide, cx + 0.22, y + 0.92, cw - 0.44, card_h - 1.0,
                 it["body"], 10, False, MUTED, line=1.35)
        if it.get("note"):
            add_text(slide, cx + 0.05, notes_y or (y + card_h + 0.16),
                     cw - 0.1, 0.6, it["note"], 9, False, FAINT, line=1.4)
        if i < n - 1:
            ax = cx + cw + 0.07
            arrow(slide, ax, y + card_h / 2, ax + gap - 0.14,
                  y + card_h / 2, color=SOFT, width=1.2)


def architecture(slide, x=0.95, y=2.05):
    """浏览器 → Node → 模型；Node → Supabase；浏览器 - - → Auth。"""
    top_h = 2.05
    w1, w2, w3 = 3.1, 3.9, 3.2
    x1, x2, x3 = x, x + 3.1 + 0.55, x + 3.1 + 0.55 + 3.9 + 0.55

    # 浏览器
    card(slide, x1, y, w1, top_h, fill=PAPER, line=LINE, radius=0.06)
    add_text(slide, x1 + 0.22, y + 0.2, w1 - 0.4, 0.28, "浏览器", 14, True, INK)
    add_text(slide, x1 + 0.22, y + 0.52, w1 - 0.4, 0.22,
             "React 18 CDN · Tailwind", 8.5, False, FAINT)
    add_block(slide, x1 + 0.22, y + 0.86, w1 - 0.4, 1.2, [
        "排版预览 / 逐页编辑",
        "html2canvas 导出 PNG",
        "IndexedDB 本地作品库",
        "只持 Supabase anon key",
    ], size=9.5, color=MUTED, gap=5)

    # Node 服务
    card(slide, x2, y, w2, top_h, fill="243C2A", line="243C2A", radius=0.06)
    add_text(slide, x2 + 0.24, y + 0.2, w2 - 0.4, 0.28, "Node 服务", 14, True, "F4F8EF")
    add_text(slide, x2 + 0.24, y + 0.52, w2 - 0.4, 0.22,
             "原生 http · 零框架依赖", 8.5, False, "A9C78F")
    add_block(slide, x2 + 0.24, y + 0.86, w2 - 0.45, 1.2, [
        "POST /api/generate — 文案与多页",
        "GET/POST /api/image-tasks — 配图任务",
        "/api/cloud/* — 云端作品与图片",
        "GET / — 静态页面与作品库脚本",
    ], size=9, color="C3D5B7", gap=4.5,
        line=1.25)

    # 模型服务
    card(slide, x3, y, w3, top_h, fill=PAPER, line=LINE, radius=0.06)
    add_text(slide, x3 + 0.22, y + 0.2, w3 - 0.4, 0.28, "模型服务", 14, True, INK)
    add_text(slide, x3 + 0.22, y + 0.52, w3 - 0.4, 0.22,
             "三套密钥，互不复用", 8.5, False, FAINT)
    add_block(slide, x3 + 0.22, y + 0.86, w3 - 0.4, 1.2, [
        "文本 · Chat Completions",
        "视觉 · 图片输入",
        "图像 · Images API",
        "全部由服务端发出",
    ], size=9.5, color=MUTED, gap=5)

    # Supabase
    sy = y + top_h + 0.55
    sx, sw = x2, w2
    card(slide, sx, sy, sw, 1.05, fill="EAF2F6", line="CFE1EB", radius=0.06)
    add_text(slide, sx + 0.24, sy + 0.1, sw - 0.4, 0.26,
             "Supabase", 13, True, "3E6478")
    add_block(slide, sx + 0.24, sy + 0.42, sw - 0.4, 0.6, [
        "Auth Magic Link   ·   Postgres cloud_works + RLS   ·   私有 Storage 桶",
    ], size=9, color="5C7F91", line=1.3)

    # 连线
    arrow(slide, x1 + w1 + 0.05, y + 1.1, x2 - 0.05, y + 1.1, color=SOFT)
    arrow(slide, x2 + w2 + 0.05, y + 1.1, x3 - 0.05, y + 1.1, color=SOFT)
    arrow(slide, x2 + w2 / 2, y + top_h + 0.05, x2 + w2 / 2, sy - 0.05, color="A9CBE0")
    # 浏览器 → Auth 的虚线
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
                                      Inches(x1 + 1.4), Inches(y + top_h),
                                      Inches(sx - 0.02), Inches(sy + 0.35))
    conn.line.color.rgb = C("A9CBE0")
    conn.line.width = Pt(1.0)
    conn.line.dash_style = MSO_LINE.DASH

    add_block(slide, x1 + 0.12, y + top_h + 0.7, 1.75, 0.48, [
        "Magic Link 直连",
        "（anon key）",
    ], size=7.6, color="7D9CAC", line=1.2, gap=0)
    add_text(slide, x2 + w2 / 2 + 0.12, y + top_h + 0.2, 1.9, 0.25,
             "service role", 8, False, "7D9CAC")


def poster(slide, x, y, w, h, kind, swatch=SOFT):
    """三种模板的缩略示意图，用色块代替真实截图。"""
    card(slide, x, y, w, h, fill=PAPER, line=LINE, radius=0.03)
    ix, iy = x + 0.12, y + 0.12
    iw, ih = w - 0.24, h - 0.24

    if kind == "minimal":
        add_text(slide, ix, iy, iw, 0.16, "VIBECANVAS", 4.5, True, ACCENT, spc=100)
        rule(slide, ix, iy + 0.24, iw, LINE, 0.008)
        for i, bw in enumerate([0.92, 0.72, 0.84]):
            rule(slide, ix, iy + 0.5 + i * 0.17, iw * bw, "3E5B38", 0.07)
        add_text(slide, ix, iy + ih - 0.5, iw, 0.14, "校园活动 · 2026", 4.5, False, MUTED)
        pill(slide, ix, iy + ih - 0.28, 0.5, 0.16, "", fill=swatch, line=None)

    elif kind == "visual":
        block = card(slide, ix, iy, iw, ih * 0.58, fill=MIST, line=None, radius=0.02)
        circle(slide, ix + iw - 0.38, iy + 0.16, 0.2, fill=swatch, line=None)
        hill = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                                      Inches(ix - 0.05), Inches(iy + ih * 0.24),
                                      Inches(iw * 0.75), Inches(ih * 0.34))
        hill.fill.solid()
        hill.fill.fore_color.rgb = C("D3E4C4")
        hill.line.fill.background()
        hill.shadow.inherit = False
        hill2 = slide.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                                       Inches(ix + iw * 0.35), Inches(iy + ih * 0.32),
                                       Inches(iw * 0.8), Inches(ih * 0.26))
        hill2.fill.solid()
        hill2.fill.fore_color.rgb = C("C4DAB3")
        hill2.line.fill.background()
        hill2.shadow.inherit = False
        for i, bw in enumerate([0.88, 0.6]):
            rule(slide, ix, iy + ih * 0.64 + i * 0.16, iw * bw, "3E5B38", 0.06)
        rule(slide, ix, iy + ih * 0.64 + 0.3, iw * 0.9, LINE, 0.035)
        add_text(slide, ix, iy + ih - 0.22, iw, 0.14, "THE CAMPUS EDIT", 4.2, True, MUTED, spc=60)

    else:  # magazine
        card(slide, ix, iy, iw * 0.4, ih, fill=DEEP, line=None, radius=0.02)
        add_text(slide, ix + 0.07, iy + 0.08, iw * 0.3, 0.14, "VOL.03", 4.2, True, SOFT, spc=60)
        for i in range(4):
            rule(slide, ix + 0.07, iy + 0.4 + i * 0.12, iw * 0.26, "7E9C6E", 0.025)
        for i, bw in enumerate([0.96, 0.78, 1.0, 0.66]):
            rule(slide, ix + iw * 0.46, iy + 0.14 + i * 0.15, iw * 0.5 * bw, "3E5B38", 0.055)
        rule(slide, ix + iw * 0.46, iy + 0.82, iw * 0.44, LINE, 0.03)
        circle(slide, ix + iw * 0.62, iy + 0.95, 0.3, fill=swatch, line=None)
        add_text(slide, ix + iw * 0.46, iy + ih - 0.22, iw * 0.5, 0.14,
                 "MADE ON CAMPUS", 4.0, True, MUTED, spc=40)


def palette_row(slide, x, y, w, hex_color, name, usage):
    circle(slide, x, y + 0.08, 0.42, fill=hex_color, line=None)
    add_text(slide, x + 0.62, y + 0.04, 1.5, 0.25, name, 11.5, True, INK)
    add_text(slide, x + 0.62, y + 0.3, 2.2, 0.22, "#" + hex_color.upper(), 8.5, False, FAINT,
             font="Consolas")
    add_text(slide, x + w - 2.6, y + 0.16, 2.6, 0.3, usage, 9.5, False, MUTED,
             align=PP_ALIGN.RIGHT)


def page_strip(slide, x, y, w):
    """四张连续的缩略页：封面 → 内容 → 内容 → 结尾。"""
    labels = ["封面 cover", "内容 content", "内容 content", "结尾 ending"]
    n = 4
    gap = 0.16
    pw = (w - gap * (n - 1)) / n
    ph = pw * 1.33
    for i in range(n):
        px = x + i * (pw + gap)
        card(slide, px, y, pw, ph, fill=PAPER, line=LINE, radius=0.03)
        # 页面内容示意
        rule(slide, px + 0.12, y + 0.16, pw * 0.55, LINE, 0.02)
        if i == 0:
            rule(slide, px + 0.12, y + 0.4, pw - 0.24, "3E5B38", 0.07)
            rule(slide, px + 0.12, y + 0.56, pw * 0.7, "3E5B38", 0.07)
            pill(slide, px + 0.12, y + ph - 0.32, 0.45, 0.14, "", fill=SOFT, line=None)
        elif i == 3:
            rule(slide, px + 0.12, y + ph * 0.38, pw - 0.24, "3E5B38", 0.06)
            add_text(slide, px + 0.12, y + ph * 0.55, pw - 0.24, 0.2,
                     "一起开始吧", 5.5, True, INK)
        else:
            for j in range(3):
                rule(slide, px + 0.12, y + 0.42 + j * 0.14, pw * 0.8, "C9D6BF", 0.035)
            card(slide, px + 0.12, y + ph * 0.55, pw - 0.24, ph * 0.24,
                 fill=MIST, line=None, radius=0.02)
        add_text(slide, px, y + ph + 0.08, pw, 0.2, labels[i], 7.5,
                 False, MUTED, align=PP_ALIGN.CENTER)
        if i < n - 1:
            add_text(slide, px + pw + 0.02, y + ph / 2 - 0.12, 0.14, 0.2,
                     "›", 12, True, SOFT, align=PP_ALIGN.CENTER)


def timeline(slide, x, y, w, items):
    """三节点横向时间轴。items = [{date,title,body,state}]"""
    rule(slide, x + 0.2, y, w - 0.4, LINE, 0.02)
    n = len(items)
    col = w / n
    for i, it in enumerate(items):
        cx = x + col * i + 0.2
        circle(slide, cx - 0.07, y - 0.07, 0.16, fill=ACCENT, line=BG, line_w=2)
        add_text(slide, cx + 0.16, y - 0.14, col - 0.3, 0.22,
                 it["date"], 9, True, ACCENT, spc=60)
        add_text(slide, cx, y + 0.35, col - 0.35, 0.3, it["title"], 14, True, INK)
        add_text(slide, cx, y + 0.75, col - 0.35, 0.9, it["body"], 10, False, MUTED, line=1.45)


def stat_tile(slide, x, y, w, h, number, label, accent=ACCENT):
    card(slide, x, y, w, h, fill=PAPER, line=LINE, radius=0.06)
    add_text(slide, x + 0.22, y + 0.16, w - 0.4, 0.45, number, 26, True, accent)
    add_text(slide, x + 0.22, y + 0.66, w - 0.4, 0.3, label, 10, False, MUTED)


def bar(slide, x, y, w, h, ratio, fill=SOFT, bg="E8EFE1"):
    card(slide, x, y, w, h, fill=bg, line=None, radius=0.5)
    if ratio > 0:
        card(slide, x, y, max(w * ratio, h), h, fill=fill, line=None, radius=0.5)


def code_panel(slide, x, y, w, h, lines, start_no=1, size=8.6,
               title="代码节选", highlight=None, dark=True, lh=0.235):
    """带行号的代码面板；highlight 是高亮行号列表（从 start_no 起算）。"""
    bg = "1E241C" if dark else PAPER
    fg = "E7EFDF" if dark else INK
    dim = "8FA57F" if dark else FAINT
    card(slide, x, y, w, h, fill=bg, line="33402C" if dark else LINE, radius=0.04)
    add_text(slide, x + 0.22, y + 0.14, w - 0.5, 0.22,
             title, 7.8, True, dim, font=MONO, spc=60)
    rule(slide, x, y + 0.42, w, "33402C" if dark else LINE, 0.008)

    top = y + 0.54
    highlight = highlight or []
    for i, line in enumerate(lines):
        ly = top + i * lh
        no = start_no + i
        if no in highlight:
            card(slide, x + 0.07, ly - 0.028, w - 0.14, lh,
                 fill="4A2E28" if dark else "FCEBE6", line=None, radius=0.02)
        add_text(slide, x + 0.16, ly, 0.32, lh, f"{no:>3}", 7.6, False,
                 "6E7A6B" if dark else FAINT, font=MONO, align=PP_ALIGN.RIGHT)
        color = dim if line.strip().startswith("#") else fg
        if line.strip().startswith("//") or line.strip().startswith("--"):
            color = dim
        add_text(slide, x + 0.56, ly, w - 0.72, lh, line, size, False,
                 color, font=MONO, line=1.0)


def screenshot_frame(slide, x, y, w, h, image_path, boxes=None, caption=None,
                     caption_color=FAINT):
    """真实截图 + 细边框；boxes = [(相对x, 相对y, 相对w, 相对h, 编号)]。"""
    card(slide, x - 0.06, y - 0.06, w + 0.12, h + 0.12,
         fill=PAPER, line=LINE, radius=0.03)
    slide.shapes.add_picture(image_path, Inches(x), Inches(y),
                             width=Inches(w), height=Inches(h))
    for (bx, by, bw, bh, label) in (boxes or []):
        card(slide, x + bx * w, y + by * h, bw * w, bh * h,
             fill=None, line="D96C5F", line_w=1.6, radius=0.02)
        pill(slide, x + bx * w + 0.05, y + by * h + 0.05, 0.27, 0.2,
             label, 7, fill="D96C5F", color="FFFFFF", line=None)
    if caption:
        add_text(slide, x, y + h + 0.14, w, 0.3, caption, 8.5, False,
                 caption_color, line=1.25)
