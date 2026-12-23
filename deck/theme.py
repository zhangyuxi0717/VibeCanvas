# -*- coding: utf-8 -*-
"""基础视觉系统：配色、字体，以及文字 / 形状 / 表格等通用绘制函数。

配色直接取自 VibeCanvas 应用自身的 matcha 主题，
这样 PPT 和产品界面看起来是同一套东西。
"""

from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement

# ---------- 配色 ----------
BG = "F7F9F4"        # 页面底色
PAPER = "FFFFFF"     # 卡片
INK = "20271F"       # 主文字
MUTED = "6E7A6B"     # 次级文字
FAINT = "9AA795"     # 弱化文字
DEEP = "293D28"      # 深绿（封面 / 表头）
ACCENT = "71955C"    # 强调绿
SOFT = "BAD5A7"      # 浅绿
MIST = "EDF4E7"      # 浅绿底
LINE = "DDE6D6"      # 分隔线
PEACH = "CA8B78"     # 提示色（限制、风险）
SKY = "6A9BB7"       # 云端

FONT = "微软雅黑"
MONO = "Consolas"

SLIDE_W = 13.333
SLIDE_H = 7.5
MARGIN = 0.9
CONTENT_W = SLIDE_W - MARGIN * 2
TOTAL_PAGES = 27


def C(hex_str):
    """把 '71955C' 这样的字符串转成 python-pptx 的颜色对象。"""
    return RGBColor.from_string(hex_str)


def _set_east_asian(run, font):
    """python-pptx 只设置西文字体，中文字体要单独写 <a:ea>。"""
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = OxmlElement(tag)
            rPr.append(el)
        el.set("typeface", font)


def style_run(run, size=14, bold=False, color=INK, font=FONT,
              spc=None, italic=False):
    """统一设置一段文字的字体、字号、颜色和字距。spc 单位是 1/100 磅。"""
    f = run.font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    f.name = font
    f.color.rgb = C(color)
    _set_east_asian(run, font)
    if spc is not None:
        run._r.get_or_add_rPr().set("spc", str(int(spc)))


def _textbox(slide, x, y, w, h, anchor=MSO_ANCHOR.TOP):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = tf.margin_right = 0
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    return box, tf


def add_text(slide, x, y, w, h, text, size=14, bold=False, color=INK,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.3,
             font=FONT, spc=None, italic=False):
    """一个文本框，一段文字。"""
    box, tf = _textbox(slide, x, y, w, h, anchor)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line
    r = p.add_run()
    r.text = text
    style_run(r, size, bold, color, font, spc, italic)
    return box


def add_runs(slide, x, y, w, h, runs, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, line=1.3):
    """一行里混排多种样式。runs = [(文字, {样式参数}), ...]"""
    box, tf = _textbox(slide, x, y, w, h, anchor)
    p = tf.paragraphs[0]
    p.alignment = align
    p.line_spacing = line
    for text, opts in runs:
        r = p.add_run()
        r.text = text
        style_run(r, **opts)
    return box


def add_block(slide, x, y, w, h, lines, size=12, color=MUTED, line=1.4,
              gap=4, align=PP_ALIGN.LEFT):
    """多段文字，每个元素一行。lines 里可以是字符串或 (文字, 样式字典)。"""
    box, tf = _textbox(slide, x, y, w, h)
    for i, item in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        p.line_spacing = line
        p.space_after = Pt(gap)
        if isinstance(item, tuple):
            text, opts = item
            opts = {"size": size, "color": color, **opts}
        else:
            text, opts = item, {"size": size, "color": color}
        r = p.add_run()
        r.text = text
        style_run(r, **opts)
    return box


def add_bullets(slide, x, y, w, h, items, size=12, color=MUTED,
                bullet="▪", bullet_color=ACCENT, gap=8, line=1.35,
                indent=0.25):
    """带项目符号的多段文字。item 可以是字符串或 (加粗前缀, 普通后缀)。"""
    box, tf = _textbox(slide, x, y, w, h)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.line_spacing = line
        p.space_after = Pt(gap)
        pPr = p._p.get_or_add_pPr()
        pPr.set("marL", str(int(Inches(indent))))
        pPr.set("indent", str(int(-Inches(indent))))
        buClr = OxmlElement("a:buClr")
        srgb = OxmlElement("a:srgbClr")
        srgb.set("val", bullet_color)
        buClr.append(srgb)
        buFont = OxmlElement("a:buFont")
        buFont.set("typeface", "Arial")
        buChar = OxmlElement("a:buChar")
        buChar.set("char", bullet)
        pPr.append(buClr)
        pPr.append(buFont)
        pPr.append(buChar)

        if isinstance(item, tuple):
            head, tail = item
            r1 = p.add_run()
            r1.text = head
            style_run(r1, size, True, INK)
            if tail:
                r2 = p.add_run()
                r2.text = tail
                style_run(r2, size, False, color)
        else:
            r = p.add_run()
            r.text = item
            style_run(r, size, False, color)
    return box


# ---------- 形状 ----------

def _no_shadow(shape):
    shape.shadow.inherit = False


def card(slide, x, y, w, h, fill=PAPER, line=LINE, radius=0.06,
         line_w=0.75, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    shp = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        shp.adjustments[0] = radius
    _no_shadow(shp)
    if fill:
        shp.fill.solid()
        shp.fill.fore_color.rgb = C(fill)
    else:
        shp.fill.background()
    if line:
        shp.line.color.rgb = C(line)
        shp.line.width = Pt(line_w)
    else:
        shp.line.fill.background()
    shp.text_frame.text = ""
    return shp


def pill(slide, x, y, w, h, text, size=9.5, fill=MIST, color=ACCENT,
         bold=True, line=None):
    shp = card(slide, x, y, w, h, fill=fill, line=line, radius=0.5)
    tf = shp.text_frame
    tf.word_wrap = False
    tf.margin_left = tf.margin_right = Inches(0.08)
    tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    r = p.add_run()
    r.text = text
    style_run(r, size, bold, color)
    return shp


def circle(slide, x, y, d, fill=None, line=None, line_w=1.0):
    return card(slide, x, y, d, d, fill=fill, line=line, radius=0.5,
                line_w=line_w, shape=MSO_SHAPE.OVAL)


def rule(slide, x, y, w, color=LINE, h=0.012):
    shp = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                 Inches(w), Inches(h))
    _no_shadow(shp)
    shp.fill.solid()
    shp.fill.fore_color.rgb = C(color)
    shp.line.fill.background()
    return shp


def arrow(slide, x1, y1, x2, y2, color=SOFT, width=1.1):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1),
                                      Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = C(color)
    conn.line.width = Pt(width)
    ln = conn.line._get_or_add_ln()
    tail = OxmlElement("a:tailEnd")
    tail.set("type", "triangle")
    tail.set("w", "med")
    tail.set("len", "med")
    ln.append(tail)
    return conn


# ---------- 表格 ----------

def table(slide, x, y, w, col_w, headers, rows, head_h=0.48, row_h=0.62,
          size=10.5, head_size=10.5):
    """手绘表格：表头深绿、正文隔行浅底，比默认样式更可控。"""
    total_h = head_h + row_h * len(rows)
    card(slide, x, y, w, total_h, fill=PAPER, line=LINE, radius=0.03)

    head = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                  Inches(w), Inches(head_h))
    _no_shadow(head)
    head.fill.solid()
    head.fill.fore_color.rgb = C(DEEP)
    head.line.fill.background()

    cx = x
    for i, cell in enumerate(headers):
        add_text(slide, cx + 0.16, y + 0.02, col_w[i] - 0.2, head_h - 0.04,
                 cell, head_size, True, "F1F6EC", anchor=MSO_ANCHOR.MIDDLE)
        cx += col_w[i]

    for ri, row in enumerate(rows):
        ry = y + head_h + ri * row_h
        if ri % 2 == 1:
            band = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x),
                                          Inches(ry), Inches(w), Inches(row_h))
            _no_shadow(band)
            band.fill.solid()
            band.fill.fore_color.rgb = C("F3F7EF")
            band.line.fill.background()
        rule(slide, x, ry, w, LINE, 0.008)
        cx = x
        for ci, cell in enumerate(row):
            bold = ci == 0
            color = INK if bold else MUTED
            add_text(slide, cx + 0.16, ry + 0.02, col_w[ci] - 0.24,
                     row_h - 0.04, cell, size, bold, color, line=1.25,
                     anchor=MSO_ANCHOR.MIDDLE)
            cx += col_w[ci]
    rule(slide, x, y + total_h, w, LINE, 0.008)


# ---------- 页面骨架 ----------

def new_slide(prs, dark=False):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    fill = DEEP if dark else BG
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0,
                                Inches(SLIDE_W), Inches(SLIDE_H))
    _no_shadow(bg)
    bg.fill.solid()
    bg.fill.fore_color.rgb = C(fill)
    bg.line.fill.background()
    return slide


def header(slide, no, kicker, title, lead=None, dark=False):
    """内容页统一页眉：编号 + 栏目 / 大标题 / 一句导语。"""
    add_text(slide, MARGIN, 0.5, 6.0, 0.24,
             f"{no:02d}  ·  {kicker}", 9.5, True,
             "A9C78F" if dark else ACCENT, spc=180)
    add_text(slide, SLIDE_W - MARGIN - 2.2, 0.5, 2.2, 0.24,
             "VIBECANVAS", 8, True, "A9C78F" if dark else FAINT,
             align=PP_ALIGN.RIGHT, spc=240)
    add_text(slide, MARGIN, 0.78, CONTENT_W, 0.55, title, 26, True,
             "F4F8EF" if dark else INK, line=1.15)
    if lead:
        add_text(slide, MARGIN, 1.42, 10.8, 0.42, lead, 12,
                 False, "C3D5B7" if dark else MUTED, line=1.35)


def footer(slide, no, dark=False):
    color = "8FA57F" if dark else FAINT
    add_text(slide, MARGIN, SLIDE_H - 0.42, 5.0, 0.22,
             "VibeCanvas · 校园多模态创意与海报微工坊", 8, False, color)
    add_text(slide, SLIDE_W - MARGIN - 1.2, SLIDE_H - 0.42, 1.2, 0.22,
             f"{no:02d} / {TOTAL_PAGES:02d}", 8, True, color,
             align=PP_ALIGN.RIGHT, spc=80)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text
