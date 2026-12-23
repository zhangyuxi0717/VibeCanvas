# -*- coding: utf-8 -*-
"""27 页答辩幻灯片。

页序对应竞赛技术文档骨架：
封面 / 目录 → 7 章 → 附录 A → 结语。
第 3 章是"意图控制"，明确标注非对话还原，不补造原始对话。
"""

import os

from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

from theme import (
    add_text, add_runs, add_block, add_bullets, card, pill, circle, rule,
    header, footer, notes, new_slide, table, arrow,
    BG, PAPER, INK, MUTED, FAINT, DEEP, ACCENT, SOFT, MIST, LINE, PEACH, SKY,
    MARGIN, CONTENT_W, SLIDE_W, SLIDE_H, TOTAL_PAGES, FONT, MONO,
)
from diagrams import (
    process_flow, architecture, poster, palette_row, page_strip, timeline,
    stat_tile, bar, code_panel, screenshot_frame,
)

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
HOME_SHOT = os.path.join(ASSETS, "home.png")


def _ref(slide, x, y, w, text, h=0.24):
    """等宽字体的代码位置标签。"""
    card(slide, x, y, w, h, fill=MIST, line=None, radius=0.04)
    add_text(slide, x + 0.1, y + 0.035, w - 0.2, h - 0.04, text, 7.4,
             True, ACCENT, font=MONO)


def _tag(slide, x, y, text, fill=MIST, color=ACCENT, w=None):
    w = w or (len(text) * 0.15 + 0.36)
    pill(slide, x, y, w, 0.26, text, 8, fill=fill, color=color, line=None)


# ---------------------------------------------------------------- 01 封面
def s01_cover(prs):
    slide = new_slide(prs, dark=True)

    circle(slide, 9.2, -1.4, 5.9, fill=None, line="3B5136", line_w=1.2)
    circle(slide, 10.55, 0.55, 0.55, fill=None, line="7C9A6C", line_w=1.0)
    circle(slide, 11.35, 1.45, 0.18, fill=SOFT, line=None)
    circle(slide, 8.85, 2.1, 0.12, fill=ACCENT, line=None)

    add_text(slide, MARGIN, 0.72, 6.0, 0.24, "VIBECANVAS  /  2026", 9.5, True,
             SOFT, spc=260)
    add_text(slide, MARGIN, 2.08, 8.4, 0.3, "校园活动文案与海报微工坊", 13,
             False, "C3D5B7")
    add_block(slide, MARGIN, 2.52, 9.8, 1.8, [
        ("把灵感，", {"size": 42, "bold": True, "color": "F7FAEF"}),
        ("变成看得见的美好。", {"size": 42, "bold": True, "color": "F7FAEF"}),
    ], line=1.2, gap=0)

    rule(slide, MARGIN, 4.62, 1.1, ACCENT, 0.045)
    add_text(slide, MARGIN, 4.88, 8.4, 0.28,
             "传智杯 AI 创新应用挑战赛 · 2026 省赛", 11.5, False, "D7E5CB")
    add_text(slide, MARGIN, 5.2, 8.4, 0.28,
             "项目介绍 / 答辩演示 · 27 页", 10.5, False, "9FB792")

    add_text(slide, MARGIN, 6.62, 6.0, 0.24, "CREATED WITH GOOD VIBES ✳",
             9, True, "7C9A6C", spc=200)

    swatches = [("B7D3A1", "抹茶"), ("C6B8E8", "薰衣草"),
                ("EFB9AA", "蜜桃"), ("A9CBE0", "天空")]
    for i, (hex_color, name) in enumerate(swatches):
        x = 9.55 + i * 0.72
        circle(slide, x, 6.45, 0.3, fill=hex_color, line=None)
        add_text(slide, x - 0.12, 6.82, 0.6, 0.2, name, 7, False, "8FA57F",
                 align=PP_ALIGN.CENTER)

    notes(slide, "开场只讲三件事：这是一个校园活动文案与海报工具；"
                 "它把活动信息翻译成可检查的结构化内容；"
                 "这份答辩按评分权重重排，第 3、4 章合计 10 页。"
                 "先说明证据边界：原始对话没有保留，第 3 章用代码与测试还原，附录 A 解释。"
                 "不补造、不改时间戳，这是底线。")


# ------------------------------------------------------- 02 目录与权重地图
def s02_toc(prs):
    slide = new_slide(prs)
    header(slide, 2, "目录", "27 页，按评分权重重排",
           "第 3、4 章合计 10 页，对应 45% 的分数；能力展示页压缩，证据页保留。")

    rows = [
        ("1  问题与定位", "3–5", "场景、边界、差异", "解题有效性 25%"),
        ("2  架构与约束", "6–9", "选型、AI 代码约束、代码片段", "工程质量 15%"),
        ("3  意图控制", "10–15", "协作方法 + 3 个约束案例", "意图控制 20%"),
        ("4  可复现性", "16–19", "两条路径、实测、确定性、资源", "可复现性 25%"),
        ("5  验证与效果", "20–22", "T1–T10、异常、性能", "解题有效性 25%"),
        ("6  演进链路", "23–24", "三版演进、三个转折点", "工程质量 15%"),
        ("7  已知限制", "25", "四个边界与后续", "—"),
        ("附录 A / 结语", "26–27", "非会话类证据、收束", "方法创新"),
    ]
    table(slide, MARGIN, 1.95, CONTENT_W, [3.85, 1.2, 4.1, 2.38],
          ["章节", "页码", "内容", "对应评分权重"], rows,
          head_h=0.44, row_h=0.5, size=9.6, head_size=9.6)

    add_text(slide, MARGIN, 6.42, CONTENT_W, 0.36,
             "30 页骨架压缩为 27 页：删掉重复的能力展示，保留代码位置、实测数字和未验证项。",
             9.2, False, FAINT)
    footer(slide, 2)
    notes(slide, "先给评委一张地图：第 1 章讲问题和边界，第 2 章讲架构与约束，"
                 "第 3 章用三个案例讲意图怎么被控制，第 4 章讲怎么复现，"
                 "第 5 章讲验证，第 6 章讲演进，第 7 章讲限制。"
                 "第 3、4 章是重点，合计 10 页。")


# ------------------------------------------------------------ 03 场景与代价
def s03_scene(prs):
    slide = new_slide(prs)
    header(slide, 3, "01 · 问题与定位", "周三晚上，一张海报卡住一场活动",
           "不是不会设计，是活动信息到可发布内容之间，每次都要重来一遍。")

    rows = [
        ("场景", "周三 21:00，社团负责人临时拿到活动时间、地点和报名方式；"
                 "海报要当晚发群，第二天发公众号。", ACCENT, MIST),
        ("现有做法", "打开模板网站 → 挑模板 → 手动改字 → 导出 → 换尺寸再发一遍；"
                     "活动要素靠人眼核对。", SKY, "EAF2F6"),
        ("代价", "时间/地点写错、长标题溢出、同一内容多平台重做、配图另找；"
                 "返工一次就是半小时。", PEACH, "FBEFEA"),
    ]
    for i, (label, body, color, fill) in enumerate(rows):
        y = 1.95 + i * 1.32
        card(slide, MARGIN, y, 7.25, 1.16, fill=PAPER, line=LINE, radius=0.05)
        pill(slide, MARGIN + 0.2, y + 0.18, 0.86, 0.28, label, 8.5,
             fill=fill, color=color, line=None)
        add_text(slide, MARGIN + 1.22, y + 0.15, 5.85, 0.9,
                 body, 10.2, False, MUTED, line=1.45)

    # 右侧：我们只做中间那一步
    card(slide, 8.45, 1.95, 3.98, 3.92, fill="243C2A", line="243C2A", radius=0.06)
    add_text(slide, 8.68, 2.16, 3.5, 0.3, "我们只做中间那一步", 13, True, "F4F8EF")
    add_text(slide, 8.68, 2.5, 3.5, 0.5, "不从零画版式，也不替代专业设计工具。",
             8.8, False, "A9C78F", line=1.35)
    steps = [
        "① 一句话主题 / 一张照片",
        "② 结构化文案（要素可回查）",
        "③ 三套模板 · 实时预览",
        "④ 单页 PNG / 3–6 页 ZIP",
    ]
    for i, step in enumerate(steps):
        add_text(slide, 8.68, 3.16 + i * 0.55, 3.45, 0.4, step, 10.2, False,
                 "D7E5CB")

    add_text(slide, MARGIN, 6.25, CONTENT_W, 0.4,
             "问题不在模板不够多，而在缺少一个可检查的中间层。",
             13, True, INK)
    footer(slide, 3)
    notes(slide, "这一页讲具体处境，不讲宏观趋势。"
                 "周三晚上临时拿到信息，要当晚发群、第二天发公众号；"
                 "现有做法是模板网站加人眼核对，代价是写错、溢出、重做、另找配图。"
                 "我们只做中间那一步：把活动信息变成可检查的结构化内容。")


# ------------------------------------------------------------ 04 做与不做
def s04_scope(prs):
    slide = new_slide(prs)
    header(slide, 4, "01 · 问题与定位", "做什么，不做什么，以及为什么",
           "边界不是“暂不支持”，每一条都有可验证的理由。")

    card(slide, MARGIN, 1.95, 5.62, 3.95, fill=PAPER, line=LINE, radius=0.06)
    pill(slide, MARGIN + 0.28, 2.14, 0.9, 0.28, "做", 9,
         fill=MIST, color=ACCENT, line=None)
    add_bullets(slide, MARGIN + 0.28, 2.62, 5.1, 2.3, [
        ("一句话 / 照片 → ", "结构化文案 + 三套版式"),
        ("单页 PNG ", "与 3–6 页 ZIP 导出"),
        ("本地作品库 ", "+ 可选云端同步"),
        ("字段级校验、任务状态、", "版本冲突"),
        ("两条启动路径：", "完整模式 / 最小可跑"),
    ], size=10.2, gap=9, line=1.35)
    rule(slide, MARGIN + 0.28, 5.2, 5.05, LINE, 0.008)
    add_text(slide, MARGIN + 0.28, 5.32, 5.05, 0.3,
             "覆盖：输入 → 文案 → 版式 → 导出 → 保存", 8.6, False, ACCENT)

    card(slide, 6.78, 1.95, 5.65, 3.95, fill=PAPER, line=LINE, radius=0.06)
    pill(slide, 7.06, 2.14, 0.9, 0.28, "不做", 9,
         fill="FBEFEA", color=PEACH, line=None)
    add_bullets(slide, 7.06, 2.62, 5.1, 2.3, [
        ("自由画布 —— ", "不与专业设计工具拼编辑能力"),
        ("推断人物/学校/日期/地点 —— ", "视觉识别不可靠，误写代价高"),
        ("承诺文案零事实错误 —— ", "字段校验挡不住自由文本"),
        ("多进程与正式计费 —— ", "当前是单机 MVP，限流在内存"),
        ("自动重试付费生图 —— ", "供应商可能已受理，重复计费更糟"),
    ], size=9.8, gap=8, line=1.32, bullet_color=PEACH)
    rule(slide, 7.06, 5.2, 5.05, LINE, 0.008)
    add_text(slide, 7.06, 5.32, 5.05, 0.3,
             "边界：不猜事实、不承诺零错误、不自动重试", 8.6, False, PEACH)

    add_text(slide, MARGIN, 6.2, CONTENT_W, 0.4,
             "会做的写进测试，不会做的写进限制；两边都不留模糊地带。",
             12.5, True, INK)
    footer(slide, 4)
    notes(slide, "左边是能力，右边是边界。重点讲右边："
                 "不推断人物、学校、日期、地点，因为视觉识别不可靠，误写代价高；"
                 "不承诺零事实错误，因为字段校验挡不住自由文本；"
                 "不自动重试付费生图，因为供应商可能已经受理。"
                 "这些不是'以后再做'，是设计边界。")


# ------------------------------------------------------ 05 差异与真实首屏
def s05_difference(prs):
    slide = new_slide(prs)
    header(slide, 5, "01 · 问题与定位", "差异不在模板数量，在生成之后还能不能检查",
           "图 1-1 是本机实拍首屏：左边输入，右边三套模板实时预览。")

    screenshot_frame(
        slide, MARGIN, 1.95, 6.35, 3.97, HOME_SHOT,
        boxes=[(0.075, 0.5, 0.245, 0.35, "1"),
               (0.325, 0.62, 0.58, 0.35, "2")],
        caption="图 1-1  系统首屏（2026-10-30 本机实拍，产品当前为暗色主题）",
    )

    items = [
        ("模板网站", "给成品版式，活动要素仍要手改", "字段 + 逐字回查，缺失留空"),
        ("长标题 / 多页", "靠眼力压字号，多页容易重复", "长度上限 + 3–6 页 + 80% 去重"),
        ("配图失败", "直接重试，可能重复计费", "幂等键 + 6 状态 + 不自动重试"),
    ]
    for i, (head, common, ours) in enumerate(items):
        y = 1.95 + i * 1.42
        card(slide, 7.55, y, 4.88, 1.27, fill=PAPER, line=LINE, radius=0.05)
        add_text(slide, 7.78, y + 0.13, 4.4, 0.26, head, 10.5, True, INK)
        add_text(slide, 7.78, y + 0.43, 4.4, 0.26, "常见：" + common, 8.8,
                 False, FAINT)
        add_text(slide, 7.78, y + 0.78, 4.4, 0.34, "我们的：" + ours, 8.8,
                 False, ACCENT, line=1.3)

    add_text(slide, MARGIN, 6.45, CONTENT_W, 0.36,
             "红框 1 是输入区，红框 2 是三套模板预览；这张图没有换浅色主题，按产品真实状态截取。",
             8.8, False, FAINT)
    footer(slide, 5)
    notes(slide, "这一页用真实首屏讲差异：不是模板更多，而是生成之后还能不能检查。"
                 "左边红框是输入区，右边红框是三套模板。"
                 "产品是暗色主题，我没有为了好看去改浅色，这是真实状态。"
                 "右边三组对比：活动要素、长标题与多页、配图失败。")


# --------------------------------------------------------------- 06 架构
def s06_architecture(prs):
    slide = new_slide(prs)
    header(slide, 6, "02 · 架构与约束", "一个进程，三类模型，一个可选云端",
           "图 2-1 是运行架构：所有模型请求由本地服务发出，AI 只在受约束的边界内工作。")

    architecture(slide, x=0.95, y=1.88)

    pills = [
        ("AI 参与", "文案 / 版式建议 / 图片", SOFT),
        ("服务端守住", "字段 / 状态 / 权限 / 版本", "CFE1EB"),
        ("外部依赖", "3 套密钥 + Supabase", "F3E3D8"),
    ]
    pw = 3.72
    for i, (head, body, fill) in enumerate(pills):
        x = MARGIN + i * (pw + 0.18)
        card(slide, x, 5.86, pw, 0.48, fill=fill, line=None, radius=0.06)
        add_text(slide, x + 0.16, 5.93, 1.3, 0.24, head, 8.6, True, INK)
        add_text(slide, x + 1.32, 5.93, pw - 1.44, 0.24, body, 8.4, False, MUTED)

    add_text(slide, MARGIN, 6.52, CONTENT_W, 0.3,
             "图 2-1  运行架构：浏览器 / Node 服务 / 三类模型 / 可选云端。",
             8.6, False, FAINT)
    footer(slide, 6)
    notes(slide, "架构刻意简单：一个 Node 进程，三类模型服务，可选 Supabase。"
                 "所有模型请求由本地服务发出，密钥不进浏览器；"
                 "浏览器只拿 anon key，service role 只留在服务端环境变量。"
                 "下面三条：AI 参与什么、服务端守住什么、外部依赖是什么。")


# --------------------------------------------------------------- 07 选型
def s07_tradeoffs(prs):
    slide = new_slide(prs)
    header(slide, 7, "02 · 架构与约束", "选型不是“用了什么”，是“放弃了什么”",
           "每一行都写代价；没有代价的选型，通常是没有想清楚。")

    rows = [
        ("Node 原生 http", "Express / Fastify",
         "零框架依赖；启动 0.4–0.6 秒；评委只需 Node",
         "路由、解析、错误处理全手写；单文件约 25KB，继续加接口会变难维护"),
        ("单文件 React CDN", "Vite / Next",
         "无构建步骤，改完刷新即见；演示少一个失败点",
         "无类型检查；单文件约 104KB；首屏依赖 CDN 网络"),
        ("IndexedDB", "localStorage / 纯服务端",
         "作品与图片 Blob 同事务；离线可编辑；图片不上传服务端",
         "受同源与浏览器配额限制；换设备看不到；migration 要自己写"),
        ("Supabase", "自建账号 + 对象存储",
         "Magic Link / RLS / 私有桶现成；省掉账号系统",
         "外部配置与免费额度；真实多设备同步尚未端到端验证"),
    ]
    table(slide, MARGIN, 1.95, CONTENT_W, [2.25, 2.1, 3.65, 3.53],
          ["选择", "备选", "为什么选它", "代价"], rows,
          head_h=0.44, row_h=0.98, size=8.8, head_size=9.4)

    add_text(slide, MARGIN, 6.48, CONTENT_W, 0.3,
             "两条启动路径都只依赖 Node；云端是可选项，不配置也能跑最小模式。",
             9.2, False, FAINT)
    footer(slide, 7)
    notes(slide, "这一页讲代价，不背技术名词。"
                 "Node 原生 http 换来零依赖和快启动，代价是路由和错误处理全手写；"
                 "单文件 React 换来无构建，代价是无类型检查和 CDN 依赖；"
                 "IndexedDB 换来离线和同事务，代价是配额和 migration；"
                 "Supabase 换来账号与 RLS，代价是外部配置，而且真实多设备同步还没端到端验证。")


# --------------------------------------------------------- 08 AI 代码约束
def s08_constraints(prs):
    slide = new_slide(prs)
    header(slide, 8, "02 · 架构与约束", "AI 可以自由措辞，不能自由决定字段和状态",
           "每条约束都能指到代码位置；指不到的，不算约束。")

    rows = [
        ("边界", "AI 输出只是候选；时间/地点/主办方必须逐字出现在用户输入，否则置 null。",
         "server.js:33"),
        ("形状", "只接受 JSON 对象；字段类型、长度、换行、标签数量全部校验；不合格 502。",
         "server.js:21-36, 146-148"),
        ("状态", "图片任务 6 状态；超时或重启 → uncertain；不自动重试付费请求。",
         "image-service.js:35, 40, 42"),
        ("并发", "本地作品与云端都用 revision 条件更新；冲突返回 409，不静默覆盖。",
         "work-library.js:26-27 · server.js:94"),
        ("权限", "云端读写都带 user_id；RLS 要求 auth.uid() = user_id；私有桶按用户路径。",
         "001_cloud_works.sql:22-25"),
        ("人工", "涉及状态、计费、权限的改动：先出方案，再实现，再跑测试。",
         "流程约束，不在代码里"),
    ]
    table(slide, MARGIN, 1.92, CONTENT_W, [1.6, 6.1, 3.83],
          ["约束类型", "规则", "代码位置"], rows,
          head_h=0.42, row_h=0.72, size=8.5, head_size=9.2)

    add_text(slide, MARGIN, 6.72, CONTENT_W, 0.24,
             "“人工”一行故意不写代码位置：它靠流程，不靠运行时断言。",
             8.4, False, FAINT)
    footer(slide, 8)
    notes(slide, "这张表是第 2 章的核心。AI 可以自由措辞，但不能自由决定字段、状态、权限和版本。"
                 "每一行都能指到行号；'人工'一行故意指不到，因为它靠流程。"
                 "如果评委问'你怎么证明不是 AI 随便写的'，答案就是这些约束和后面的测试。")


# --------------------------------------------------------- 09 代码片段
def s09_code(prs):
    slide = new_slide(prs)
    header(slide, 9, "02 · 架构与约束", "一条约束长什么样：不在提示词里，在代码里",
           "图 2-2 是其中一条：事件要素必须能在用户输入里逐字找到；找不到就置空，不猜。")

    code = [
        "const event = {};",
        "for (const key of ['time','location','organizer']) {",
        "  const value = data.event[key];",
        "  if (value === null) event[key] = null;",
        "  else {",
        "    const cleaned = check(value, LIMITS.event);",
        "    event[key] = prompt.includes(cleaned)",
        "      ? cleaned : null;   // 原文没有，就置空",
        "  }",
        "}",
    ]
    code_panel(slide, MARGIN, 1.92, 7.35, 3.5, code, start_no=1,
               size=9.2, title="validateOutput · 事件要素回查（节选）",
               highlight=[7, 8], lh=0.27)

    card(slide, 8.55, 1.92, 3.88, 3.5, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, 8.78, 2.14, 3.4, 0.28, "读法", 11, True, INK)
    add_bullets(slide, 8.78, 2.55, 3.4, 1.4, [
        ("模型返回的 event ", "不可信"),
        ("只保留能在 prompt ", "中找到的值"),
        ("找不到 → null，", "而不是猜"),
    ], size=9.4, gap=6, line=1.3)

    card(slide, 8.55, 4.35, 3.88, 0.88, fill="FBEFEA", line=None, radius=0.05)
    add_text(slide, 8.75, 4.46, 3.5, 0.66,
             "模型可以写得很像，但原文没有就不能出现。",
             8.8, True, PEACH, line=1.35)

    for i, label in enumerate(["字段校验", "长度上限", "逐字回查"]):
        pill(slide, MARGIN + i * 1.45, 5.62, 1.28, 0.3, label, 8.2,
             fill=MIST, color=ACCENT, line=None)

    add_text(slide, MARGIN, 6.18, CONTENT_W, 0.3,
             "图 2-2  对应 server.js:33；行号为展示编号，为排版换行并加注释。同一套思路复用到多页：每页仍是结构化对象，仍要过校验。",
             8.4, False, FAINT)
    footer(slide, 9)
    notes(slide, "这 10 行是整份代码里最值得讲的一段。"
                 "模型返回的 event 不可信；只保留能在 prompt 里逐字找到的值；"
                 "找不到就是 null，不是猜。红框这两行是事实边界。"
                 "代码指到 server.js:29-37，注释是我为讲解加的。")


# --------------------------------------------------------- 10 协作方法
def s10_method(prs):
    slide = new_slide(prs)
    header(slide, 10, "03 · 意图控制", "不是让 AI “写一个海报工具”，而是把约束拆开给它",
           "四个动作：拆解、供给、审查、纠偏；每个动作都留下可检查的产物。")

    rows = [
        ("需求拆解", "把“生成海报”拆成字段、状态、错误码；一次只改一条链路（文案/视觉/图片/存储）。",
         "拆太粗，AI 会自己补接口；拆太细，上下文丢失。"),
        ("上下文供给", "给现有代码、测试样例、错误码表、.env.example；不让模型猜接口和字段。",
         "没有上下文，模型会编不存在的函数和返回值。"),
        ("结果审查", "先跑 npm test，再看浏览器预览与导出文件；模型输出用 T1–T10 固定样例。",
         "能跑不等于逻辑对；断言不等于看起来对。"),
        ("纠偏方式", "优先加服务端校验/状态约束，而不是反复改提示词；每条约束指到 file:line。",
         "提示词会漂移，代码约束可回归测试。"),
    ]
    table(slide, MARGIN, 1.92, CONTENT_W, [2.0, 5.3, 4.23],
          ["动作", "具体做法", "为什么这样做"], rows,
          head_h=0.44, row_h=1.02, size=9.0, head_size=9.4)

    add_text(slide, MARGIN, 6.55, CONTENT_W, 0.36,
             "证据层级：二手。依据代码约束、测试用例与开发计划整理；原始对话未保留，见附录 A。",
             9.0, False, FAINT)
    footer(slide, 10)
    notes(slide, "这一页讲方法，不神化 AI。四个动作：拆解、供给、审查、纠偏。"
                 "最关键的是纠偏方式：优先加服务端校验和状态约束，不是反复改提示词。"
                 "证据层级是二手，因为原始对话没保留；我不把它说成一手，附录 A 解释。")


# ------------------------------------------------------ 11 案例一 A
def s11_case1a(prs):
    slide = new_slide(prs)
    header(slide, 11, "03 · 意图控制 · 案例一", "先让输出有形状，再谈写得好不好",
           "案例一：纯文字生成的结构化输出。")

    card(slide, MARGIN, 1.95, 7.2, 1.52, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, MARGIN + 0.22, 2.08, 6.8, 0.26, "① 我的要求", 9, True, ACCENT)
    add_text(slide, MARGIN + 0.22, 2.4, 6.75, 0.95,
             "输入一个校园活动主题，返回标题、副标题、正文、标签，以及时间/地点/主办方；"
             "三项活动要素只能来自原文。", 10.2, False, MUTED, line=1.4)

    card(slide, 8.35, 1.95, 4.08, 1.52, fill="F3F7EF", line=None, radius=0.05)
    add_text(slide, 8.55, 2.08, 3.7, 0.26, "证据标签", 8.6, True, FAINT)
    add_text(slide, 8.55, 2.38, 3.7, 0.3, "非对话还原 · 依据代码与测试", 9.6,
             True, INK)
    add_text(slide, 8.55, 2.72, 3.7, 0.5, "原始对话未保留；这一页不冒充对话截图。",
             8.2, False, MUTED, line=1.3)

    card(slide, MARGIN, 3.68, 7.2, 1.92, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, MARGIN + 0.22, 3.82, 6.8, 0.26, "② 不加约束时的失败模式",
             9, True, PEACH)
    add_bullets(slide, MARGIN + 0.22, 4.16, 6.7, 1.3, [
        "模型把“下周”改写成具体日期",
        "原文没写地点，模型补一个“图书馆前广场”",
        "返回 Markdown 包裹的 JSON，前端解析失败",
    ], size=9.2, gap=4, line=1.3, bullet_color=PEACH)

    card(slide, 8.35, 3.68, 4.08, 1.92, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, 8.55, 3.82, 3.7, 0.26, "③ 判据：输入 / 期望 / 实际",
             9, True, ACCENT)
    add_block(slide, 8.55, 4.16, 3.65, 1.3, [
        ("输入：", {"bold": True, "color": INK, "size": 8.3}),
        ("校园摄影展，本周五晚，逸夫楼一层", {"size": 8.3}),
        ("期望：", {"bold": True, "color": INK, "size": 8.3}),
        ("time/location 有值；organizer = null", {"size": 8.3}),
        ("实际（加约束前）：", {"bold": True, "color": PEACH, "size": 8.3}),
        ("organizer 被补成“学生会”", {"size": 8.3}),
    ], line=1.3, gap=2)

    card(slide, MARGIN, 5.86, CONTENT_W, 0.78, fill="243C2A", line=None, radius=0.05)
    add_text(slide, MARGIN + 0.3, 6.02, CONTENT_W - 0.6, 0.5,
             "问题不在模型答得不好，而在输出没有可检查的形状。",
             13, True, "F4F8EF")
    footer(slide, 11)
    notes(slide, "案例一先把问题摆出来：要求是结构化输出，活动要素只能来自原文。"
                 "不加约束的失败模式有三种：改日期、补地点、JSON 外面包 Markdown。"
                 "判据用‘输入/期望/实际’写，实际是 organizer 被补成‘学生会’。"
                 "注意右上角证据标签：非对话还原，不冒充原始对话。")


# ------------------------------------------------------ 12 案例一 B
def s12_case1b(prs):
    slide = new_slide(prs)
    header(slide, 12, "03 · 意图控制 · 案例一（续）", "纠偏：把“请别乱写”变成服务端能执行的检查",
           "同一条链路，三重约束：输出形状、字段范围、事实来源。")

    card(slide, MARGIN, 1.95, 6.55, 4.18, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, MARGIN + 0.25, 2.12, 6.0, 0.28, "④ 我的纠偏", 9.5, True, ACCENT)
    steps = [
        "请求加 response_format: json_object，前端只收 JSON",
        "validateOutput 校验字段、长度、换行、标签数量",
        "活动要素逐字回查：prompt.includes(cleaned)",
        "不合格返回 502，不把坏 JSON 交给前端",
    ]
    for i, step in enumerate(steps):
        y = 2.55 + i * 0.66
        circle(slide, MARGIN + 0.28, y + 0.06, 0.26, fill=MIST, line=None)
        add_text(slide, MARGIN + 0.28, y + 0.095, 0.26, 0.2, str(i + 1),
                 7.5, True, ACCENT, align=PP_ALIGN.CENTER)
        add_text(slide, MARGIN + 0.68, y, 5.55, 0.55, step, 9.4, False,
                 MUTED, line=1.3)

    _ref(slide, MARGIN + 0.25, 5.4, 1.65, "server.js:146")
    _ref(slide, MARGIN + 2.0, 5.4, 2.25, "server.js:21-36")
    _ref(slide, MARGIN + 4.35, 5.4, 1.85, "server.js:33")
    add_text(slide, MARGIN + 0.25, 5.7, 6.0, 0.24, "不合格的输出在服务端失败，不进前端。",
             8.4, False, FAINT)

    card(slide, 7.7, 1.95, 4.73, 4.18, fill="F3F7EF", line=None, radius=0.05)
    add_text(slide, 7.95, 2.12, 4.2, 0.28, "⑤ 验证结果", 9.5, True, ACCENT)
    checks = [
        ("结构不合格", "→ 502，不白屏"),
        ("要素不在原文", "→ 置 null"),
        ("正常输入", "→ 200 + 可编辑字段"),
    ]
    for i, (head, tail) in enumerate(checks):
        y = 2.6 + i * 0.72
        circle(slide, 7.95, y + 0.05, 0.22, fill=ACCENT, line=None)
        add_text(slide, 7.95, y + 0.07, 0.22, 0.2, "✓", 7, True, PAPER,
                 align=PP_ALIGN.CENTER)
        add_text(slide, 8.28, y, 1.7, 0.28, head, 9.0, True, INK)
        add_text(slide, 8.28, y + 0.27, 3.9, 0.3, tail, 8.8, False, MUTED)

    add_text(slide, 7.95, 5.05, 4.2, 0.8,
             "server.test.js 覆盖结构校验与要素回查；本次 32 项测试中相关用例通过。",
             8.6, False, MUTED, line=1.35)

    add_text(slide, MARGIN, 6.42, CONTENT_W, 0.36,
             "纠偏不是把提示词写得更长，而是让错误在进入前端之前就失败。",
             12, True, INK)
    footer(slide, 12)
    notes(slide, "纠偏四步：请求 JSON 模式；服务端校验字段；活动要素逐字回查；不合格 502。"
                 "右边是验证结果：结构不合格 502，要素不在原文置 null，正常输入 200。"
                 "相关用例在 32 项测试里通过。"
                 "一句话：让错误在进入前端之前失败。")


# ------------------------------------------------------ 13 案例二 A
def s13_case2a(prs):
    slide = new_slide(prs)
    header(slide, 13, "03 · 意图控制 · 案例二", "付费请求：失败可以，重复扣费不行",
           "案例二：AI 配图任务。")

    card(slide, MARGIN, 1.95, 7.2, 1.52, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, MARGIN + 0.22, 2.08, 6.8, 0.26, "① 我的要求", 9, True, ACCENT)
    add_text(slide, MARGIN + 0.22, 2.4, 6.75, 0.95,
             "只有用户点「AI 配图」才发起付费请求；同一用户同一幂等键返回同一任务；"
             "超时或重启不能自动重试。", 10.2, False, MUTED, line=1.4)

    card(slide, 8.35, 1.95, 4.08, 1.52, fill="F3F7EF", line=None, radius=0.05)
    add_text(slide, 8.55, 2.08, 3.7, 0.26, "证据标签", 8.6, True, FAINT)
    add_text(slide, 8.55, 2.38, 3.7, 0.3, "非对话还原 · 依据代码与测试", 9.6,
             True, INK)
    add_text(slide, 8.55, 2.72, 3.7, 0.5, "测试桩替代真实供应商，不产生费用。",
             8.2, False, MUTED, line=1.3)

    card(slide, MARGIN, 3.68, 7.2, 1.92, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, MARGIN + 0.22, 3.82, 6.8, 0.26, "② 不加约束时的失败模式",
             9, True, PEACH)
    add_bullets(slide, MARGIN + 0.22, 4.16, 6.7, 1.3, [
        "网络超时后自动重试，供应商已受理 → 重复计费",
        "服务重启，running 任务丢失 → 用户不知道是否成功",
        "两个标签页同时点，创建两个任务",
    ], size=9.2, gap=4, line=1.3, bullet_color=PEACH)

    card(slide, 8.35, 3.68, 4.08, 1.92, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, 8.55, 3.82, 3.7, 0.26, "③ 判据：输入 / 期望 / 实际",
             9, True, ACCENT)
    add_block(slide, 8.55, 4.16, 3.65, 1.3, [
        ("输入：", {"bold": True, "color": INK, "size": 8.3}),
        ("同一幂等键提交 2 次", {"size": 8.3}),
        ("期望：", {"bold": True, "color": INK, "size": 8.3}),
        ("返回同一 task id；只调用一次", {"size": 8.3}),
        ("实际（加约束前）：", {"bold": True, "color": PEACH, "size": 8.3}),
        ("2 个任务，2 次供应商调用", {"size": 8.3}),
    ], line=1.3, gap=2)

    card(slide, MARGIN, 5.86, CONTENT_W, 0.78, fill="243C2A", line=None, radius=0.05)
    add_text(slide, MARGIN + 0.3, 6.02, CONTENT_W - 0.6, 0.5,
             "对付费链路，“不确定”必须是一个明确状态，而不是猜。",
             13, True, "F4F8EF")
    footer(slide, 13)
    notes(slide, "案例二是付费图片任务。要求只有用户点按钮才发请求，同一幂等键返回同一任务，"
                 "超时或重启不能自动重试。"
                 "失败模式：自动重试导致重复计费、重启丢任务、两个标签页创建两个任务。"
                 "判据是同一幂等键提交两次，期望同一 task id、只调用一次；加约束前是两次。")


# ------------------------------------------------------ 14 案例二 B
def s14_case2b(prs):
    slide = new_slide(prs)
    header(slide, 14, "03 · 意图控制 · 案例二（续）", "纠偏：把不确定性做成状态，而不是重试",
           "付费链路的每一条约束，都能指到代码行。")

    card(slide, MARGIN, 1.95, 7.2, 4.2, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, MARGIN + 0.24, 2.1, 6.6, 0.28, "④ 我的纠偏", 9.5, True, ACCENT)
    steps = [
        "6 状态：queued / running / completed / failed / cancelled / uncertain",
        "幂等键按 owner 隔离，格式 ^[a-zA-Z0-9-]{16,80}$",
        "并发 2 / 队列 20 / 全局每日 20 / 单用户 5 / 每分钟 5",
        "额度在入队前预占；成功、失败、uncertain 都记账",
        "超时与重启 → uncertain；不自动重试，由用户确认",
    ]
    for i, step in enumerate(steps):
        y = 2.52 + i * 0.63
        add_text(slide, MARGIN + 0.26, y, 0.3, 0.25, f"{i + 1}", 8, True, ACCENT)
        add_text(slide, MARGIN + 0.58, y - 0.02, 6.2, 0.55, step, 9.0, False,
                 MUTED, line=1.3)

    _ref(slide, MARGIN + 0.26, 5.62, 2.0, "image-service.js:42")
    _ref(slide, MARGIN + 2.42, 5.62, 2.0, "image-service.js:35")
    _ref(slide, MARGIN + 4.58, 5.62, 2.0, "image-service.js:40")

    card(slide, 8.4, 1.95, 4.03, 4.2, fill="F3F7EF", line=None, radius=0.05)
    add_text(slide, 8.62, 2.1, 3.6, 0.28, "⑤ 验证结果", 9.5, True, ACCENT)
    checks = [
        ("同一幂等键", "→ 同一任务"),
        ("供应商超时", "→ uncertain，不重试"),
        ("队列/额度超限", "→ 429 / 400"),
    ]
    for i, (head, tail) in enumerate(checks):
        y = 2.58 + i * 0.75
        circle(slide, 8.62, y + 0.05, 0.22, fill=ACCENT, line=None)
        add_text(slide, 8.62, y + 0.07, 0.22, 0.2, "✓", 7, True, PAPER,
                 align=PP_ALIGN.CENTER)
        add_text(slide, 8.95, y, 1.9, 0.28, head, 8.8, True, INK)
        add_text(slide, 8.95, y + 0.27, 3.2, 0.3, tail, 8.5, False, MUTED)

    add_text(slide, 8.62, 5.05, 3.6, 0.9,
             "验证用测试桩替换供应商调用；任务状态与幂等由本地代码验证，不产生真实费用。",
             8.2, False, MUTED, line=1.35)

    add_text(slide, MARGIN, 6.42, CONTENT_W, 0.36,
             "“不确定”不是失败，是让用户知道该去供应商侧确认，而不是盲目再点一次。",
             11.2, True, INK)
    footer(slide, 14)
    notes(slide, "纠偏五条：6 状态、幂等键按 owner 隔离、并发与额度、额度预占、超时和重启进 uncertain。"
                 "重点讲 uncertain：它不是失败，是让用户知道该去供应商侧确认。"
                 "验证用测试桩，不产生真实费用。代码位置在 image-service.js 的第 35、40、42 行。")


# ------------------------------------------------------ 15 案例三
def s15_case3(prs):
    slide = new_slide(prs)
    header(slide, 15, "03 · 意图控制 · 案例三", "并发保存：不覆盖别人，也不丢自己的",
           "案例三：本地 IndexedDB 与云端作品的版本冲突。")

    rows = [
        ("① 要求", "多个标签页/设备编辑同一作品；保存失败要保留当前编辑。", ACCENT),
        ("② 第一版", "直接 put；后保存的覆盖先保存的；用户看不到冲突。", PEACH),
        ("③ 问题", "输入相同，期望两个版本都保留；实际一方修改被静默覆盖。", PEACH),
        ("④ 纠偏", "本地 save(record, expectedRevision)；云端 PATCH 带 revision=eq.；冲突 409。", ACCENT),
        ("⑤ 验证", "两个标签页同时保存 → 第二个收到冲突提示；不自动覆盖。", ACCENT),
    ]
    for i, (label, body, color) in enumerate(rows):
        y = 1.95 + i * 0.82
        card(slide, MARGIN, y, 8.0, 0.72, fill=PAPER, line=LINE, radius=0.04)
        add_text(slide, MARGIN + 0.18, y + 0.1, 0.9, 0.26, label, 8.0, True, color)
        add_text(slide, MARGIN + 1.08, y + 0.08, 6.7, 0.58, body, 8.9,
                 False, MUTED, line=1.3)

    card(slide, 9.2, 1.95, 3.23, 3.92, fill="243C2A", line=None, radius=0.05)
    add_text(slide, 9.42, 2.12, 2.8, 0.26, "证据锚点", 9, True, "A9C78F")
    refs = [
        "work-library.js:26-27",
        "cloud-store.js:43",
        "server.js:94",
        "001_cloud_works.sql:22-25",
    ]
    for i, ref in enumerate(refs):
        add_text(slide, 9.42, 2.55 + i * 0.55, 2.8, 0.28, ref, 7.8, False,
                 "E7EFDF", font=MONO)
    add_text(slide, 9.42, 4.88, 2.7, 0.8,
             "本地与云端同一原则：条件更新，冲突显式返回。", 8.2, False,
             "C3D5B7", line=1.35)

    add_text(slide, MARGIN, 6.28, CONTENT_W, 0.4,
             "版本冲突不是异常，是多人编辑的正常结果；界面必须给用户选择。",
             12, True, INK)
    footer(slide, 15)
    notes(slide, "案例三是并发保存。第一版直接 put，后保存的覆盖先保存的，用户看不到冲突。"
                 "纠偏：本地 save 带 expectedRevision，云端 PATCH 带 revision=eq.，冲突 409。"
                 "验证：两个标签页同时保存，第二个收到冲突提示。"
                 "右边四个代码锚点，本地和云端同一原则。")


# ------------------------------------------------------------ 16 复现路径
def s16_repro(prs):
    slide = new_slide(prs)
    header(slide, 16, "04 · 可复现性", "两条路径：一条完整，一条最小",
           "评委不需要三套密钥，也能在 10 分钟内看到系统启动和降级行为（图 4-1）。")

    # 路线 A
    card(slide, MARGIN, 1.95, 5.62, 3.3, fill=PAPER, line=LINE, radius=0.05)
    pill(slide, MARGIN + 0.22, 2.1, 1.55, 0.3, "路线 A · 完整", 8.4,
         fill=MIST, color=ACCENT, line=None)
    add_block(slide, MARGIN + 0.24, 2.58, 5.1, 1.6, [
        ("cp .env.example .env", {"font": MONO, "size": 9.0, "color": INK}),
        ("# 填 MODEL_* / VISION_* / IMAGE_*", {"font": MONO, "size": 8.4, "color": FAINT}),
        ("npm install", {"font": MONO, "size": 9.0, "color": INK}),
        ("npm start", {"font": MONO, "size": 9.0, "color": INK}),
        ("# http://127.0.0.1:3000", {"font": MONO, "size": 8.4, "color": FAINT}),
    ], line=1.45, gap=2)
    add_block(slide, MARGIN + 0.24, 4.28, 5.1, 0.7, [
        ("需要三套模型密钥；Supabase 可选。", {"size": 8.6, "color": MUTED}),
        ("本次实测：启动 612ms；首页 200。", {"size": 8.6, "color": MUTED}),
    ], line=1.4, gap=2)

    # 路线 B
    card(slide, 6.72, 1.95, 5.62, 3.3, fill=PAPER, line=LINE, radius=0.05)
    pill(slide, 6.94, 2.1, 1.55, 0.3, "路线 B · 最小", 8.4,
         fill="EAF2F6", color=SKY, line=None)
    add_block(slide, 6.96, 2.58, 5.1, 1.6, [
        ("npm install", {"font": MONO, "size": 9.0, "color": INK}),
        ("node server.js", {"font": MONO, "size": 9.0, "color": INK}),
        ("# http://127.0.0.1:3000", {"font": MONO, "size": 8.4, "color": FAINT}),
        ("# POST /api/generate → 503", {"font": MONO, "size": 8.4, "color": PEACH}),
    ], line=1.45, gap=2)
    add_block(slide, 6.96, 4.28, 5.1, 0.7, [
        ("不需要 .env；不白屏；给出明确降级提示。", {"size": 8.6, "color": MUTED}),
        ("本次实测：启动 413ms；首页 200；生成 503。", {"size": 8.6, "color": MUTED}),
    ], line=1.4, gap=2)

    stats = [("413ms", "最小模式启动"), ("612ms", "完整模式启动"),
             ("40s", "npm install（5 个包）")]
    tw = (CONTENT_W - 0.36) / 3
    for i, (num, lab) in enumerate(stats):
        stat_tile(slide, MARGIN + i * (tw + 0.18), 5.5, tw, 0.95, num, lab)

    add_text(slide, MARGIN, 6.62, CONTENT_W, 0.3,
             "图 4-1  两条启动路径与实测耗时（2026-10-30，本机 Windows 11）。",
             8.4, False, FAINT)
    footer(slide, 16)
    notes(slide, "可复现性先给两条路径。路线 A 是完整模式，复制 .env.example、填三套密钥、npm install、npm start。"
                 "路线 B 是最小可跑，不要 .env，直接 node server.js，首页 200，生成接口 503 并给明确提示。"
                 "实测：413ms、612ms、安装 40 秒。"
                 "注意：完整模式本次没有调用付费接口，只验证了启动和首页。")


# ------------------------------------------------------------ 17 实测记录
def s17_measure(prs):
    slide = new_slide(prs)
    header(slide, 17, "04 · 可复现性", "实测记录：哪些测了，哪些没测",
           "数字来自 2026-10-30 本机；未在全新机器复测，不把它写成“已复现”。")

    rows = [
        ("测试机器", "Intel Core Ultra 9 275HX · 31.4GB · Windows 11 26200", "系统信息"),
        ("运行时", "Node v24.20.0 · npm 11.19.0", "node -v / npm -v"),
        ("是否首次", "node_modules 不存在；npm 全局缓存可命中（非全新系统）", "本机检查"),
        ("安装", "npm install 40 秒，5 个包", "终端计时"),
        ("测试", "npm test 1.03 秒，32 项；连续 3 轮 32/32", "终端输出"),
        ("启动", "最小 413ms；完整 612ms", "轮询首页 200"),
        ("失败与修复", "首轮 31/32：图片任务路由偶发 400，未稳定复现；随后 3 轮全过", "列为未验证风险"),
    ]
    table(slide, MARGIN, 1.9, CONTENT_W, [2.0, 6.0, 3.53],
          ["项目", "实测", "依据"], rows,
          head_h=0.42, row_h=0.56, size=8.4, head_size=9.2)

    add_text(slide, MARGIN, 6.38, CONTENT_W, 0.55,
             "未在全新机器上复测；npm 缓存与已安装 Node 会缩短耗时。"
             "首轮 1 项偶发失败已如实列出，不计为已修复。",
             8.6, False, FAINT, line=1.4)
    footer(slide, 17)
    notes(slide, "实测记录表。机器、Node、npm 都写清楚；安装 40 秒，测试 1.03 秒，启动 413/612ms。"
                 "最重要的一行是失败与修复：首轮 31/32，一个图片任务路由偶发 400，"
                 "后来连续 3 轮 32/32，但没有稳定复现，所以我把它列为未验证风险，不写成已修复。"
                 "这台机器也不是全新系统，npm 缓存会缩短安装时间。")


# ------------------------------------------------------------ 18 确定性
def s18_determinism(prs):
    slide = new_slide(prs)
    header(slide, 18, "04 · 可复现性", "什么必须一致，什么允许变化",
           "把“可复现”拆到四层，避免一句“AI 生成所以不可复现”。")

    rows = [
        ("输入规则", "确定性", "500 字上限、8MB/4000 万像素、字段长度上限",
         "同一输入，校验结果一致"),
        ("结构化字段", "确定性", "JSON schema、字段类型、标签 1–4 个",
         "同一输出，校验结论一致"),
        ("模型文字", "非确定性", "温度与供应商实现决定措辞",
         "同一输入可能得到不同文案；需人工复核"),
        ("生成图片", "非确定性", "Images API 不保证同 seed 同图",
         "不承诺像素级复现"),
        ("任务状态", "确定性", "6 状态迁移与错误码由代码定义",
         "超时/重启 → uncertain，可回归测试"),
    ]
    table(slide, MARGIN, 1.92, CONTENT_W, [2.25, 2.2, 3.95, 3.13],
          ["层", "性质", "由什么决定", "对复现的含义"], rows,
          head_h=0.44, row_h=0.78, size=8.8, head_size=9.4)

    add_text(slide, MARGIN, 6.38, CONTENT_W, 0.4,
             "不承诺全文可复现；写清楚哪一层由代码保证，哪一层由模型决定。",
             11.5, True, INK)
    footer(slide, 18)
    notes(slide, "这一页防两个极端：既不说 AI 生成所以不可复现，也不承诺全文可复现。"
                 "输入规则、结构化字段、任务状态是确定性的；模型文字和生成图片不是。"
                 "所以我们的承诺是：校验可复现、状态可复现，文案与像素不承诺。"
                 "这句话答辩时可以直接用。")


# ------------------------------------------------------------ 19 资源清单
def s19_resources(prs):
    slide = new_slide(prs)
    header(slide, 19, "04 · 可复现性", "跑起来需要什么：资源清单",
           "所有密钥只写在 .env；仓库只提交 .env.example。")

    rows = [
        ("源码", "必需", "本仓库根目录", "服务、前端单文件、测试"),
        ("Node.js", "必需", "≥ 20（本机 24.20.0）", "node -v 检查"),
        ("sharp", "必需", "npm install 自动装", "5 个包，约 40 秒"),
        ("文本模型", "完整模式", "MODEL_API_URL / NAME / KEY", "需支持 json_object"),
        ("视觉模型", "照片功能", "VISION_API_URL / NAME / KEY", "图片输入格式"),
        ("图片模型", "AI 配图", "IMAGE_API_URL / NAME / KEY", "OpenAI Images API"),
        ("Supabase", "可选", "URL / anon key / service role", "不配置则云端不可用"),
    ]
    table(slide, MARGIN, 1.9, CONTENT_W, [2.5, 1.3, 3.4, 4.33],
          ["资源", "是否必需", "配置项", "说明"], rows,
          head_h=0.42, row_h=0.54, size=8.4, head_size=9.2)

    add_text(slide, MARGIN, 6.3, CONTENT_W, 0.5,
             "最小模式只需要 Node + sharp；其余模型密钥按功能启用。"
             "Supabase 不配置时，云端入口给出明确提示，不影响本地编辑与导出。",
             8.6, False, FAINT, line=1.4)
    footer(slide, 19)
    notes(slide, "资源清单。最小模式只要 Node 和 sharp；文本、视觉、图片三套密钥按功能启用；"
                 "Supabase 是可选项，不配置不影响本地编辑和导出。"
                 "所有密钥只写 .env，仓库只提交 .env.example。")


# ------------------------------------------------------------ 20 验证场景
def s20_validation(prs):
    slide = new_slide(prs)
    header(slide, 20, "05 · 验证与效果", "T1–T10：10 个固定人工场景",
           "状态列不是全绿：通过 5、部分 1、未验证 4；未测的不写成通过。")

    rows = [
        ("T1", "纯文字", "主题→文案", "返回可编辑字段", "未验证"),
        ("T2", "信息缺失", "地点未给", "location=null", "通过"),
        ("T3", "照片", "上传活动照", "文案+配图建议", "部分"),
        ("T4", "多页", "3–6 页", "封面/内容/结尾", "通过"),
        ("T5", "多页编辑", "改一页", "其余页不变", "未验证"),
        ("T6", "长文本", "500 字", "不溢出/有提示", "通过"),
        ("T7", "生成失败", "模型非 JSON", "502，不白屏", "通过"),
        ("T8", "配图失败", "供应商超时", "uncertain，不重试", "通过"),
        ("T9", "批量导出", "整组 ZIP", "按页码命名", "未验证"),
        ("T10", "移动端/键盘", "小屏", "可操作", "未验证"),
    ]
    table(slide, MARGIN, 1.9, CONTENT_W, [0.7, 3.9, 3.2, 2.6, 1.13],
          ["编号", "场景", "输入", "期望", "状态"], rows,
          head_h=0.38, row_h=0.38, size=7.7, head_size=8.4)

    for i, (label, fill, color) in enumerate([
            ("通过", "E4F0DC", ACCENT), ("部分", "FBEFEA", PEACH),
            ("未验证", "EEF0EC", FAINT)]):
        pill(slide, MARGIN + i * 1.15, 6.22, 0.98, 0.26, label, 7.6,
             fill=fill, color=color, line=None)
    add_text(slide, MARGIN + 3.55, 6.24, 8.0, 0.3,
             "状态来自 2026-10-30 本机测试与代码检查；未做的场景不标通过。",
             8.4, False, FAINT)
    footer(slide, 20)
    notes(slide, "10 个固定场景，状态故意不全绿。T2、T4、T6、T7、T8 通过；T3 照片只到部分，视觉链路没有真实联调；"
                 "T1、T5、T9、T10 未验证。"
                 "这不是谦虚，是规范要求：状态列不允许全‘通过’。"
                 "评委如果问为什么没测，就照实说。")


# ------------------------------------------------------------ 21 异常与降级
def s21_failures(prs):
    slide = new_slide(prs)
    header(slide, 21, "05 · 验证与效果", "出错时，系统说什么、做什么",
           "异常不是一句“出错了”：每一类都有状态码、行为和后续动作。")

    rows = [
        ("无密钥", "503", "不发起请求；首页仍可用", "“请在 .env 文件中填写真实的模型名称和 API 密钥，然后重启服务。”"),
        ("非 JSON / 字段错", "502", "服务端校验失败，不把坏 JSON 给前端", "提示重试；输入保留"),
        ("模型超时", "504", "结束本次请求，不自动重试", "提示稍后重试"),
        ("照片与主题不一致", "422", "不生成，避免把无关照片配进海报", "提示更换照片或修改主题"),
        ("图片超时/重启", "uncertain", "不自动重试付费请求；保留旧图", "“图片服务请求超时，供应商可能已经受理本次请求，请确认后再手动重试。”"),
        ("云端版本冲突", "409", "条件更新失败；本地编辑保留", "提示重新打开最新版本，不静默覆盖"),
        ("未登录", "401", "不返回云端数据", "“请先登录。”"),
    ]
    table(slide, MARGIN, 1.9, CONTENT_W, [2.55, 2.0, 4.35, 2.63],
          ["场景", "状态/码", "系统行为", "用户看到"], rows,
          head_h=0.42, row_h=0.55, size=8.0, head_size=9.0)

    add_text(slide, MARGIN, 6.32, CONTENT_W, 0.5,
             "表中 502/504/422 的用户文案为行为描述，不是逐字引用；"
             "503、uncertain、401 的引号内容来自已实现的返回。",
             8.3, False, FAINT, line=1.4)
    footer(slide, 21)
    notes(slide, "异常表。重点讲三个：无密钥 503，首页仍然可用；图片超时进 uncertain，不自动重试；"
                 "云端冲突 409，本地编辑保留。"
                 "502/504/422 的文案我写的是行为描述，不是逐字引用；"
                 "有引号的是代码里已经实现的返回。不把没核对的文案说成原文。")


# ------------------------------------------------------------ 22 性能与未验证
def s22_perf(prs):
    slide = new_slide(prs)
    header(slide, 22, "05 · 验证与效果", "性能：已经测到的，和还没测的",
           "已经测到的写数字；没测的写“未验证”，不拿感觉代替数据。")

    stats = [("413ms", "最小模式启动"), ("612ms", "完整模式启动"),
             ("1.03s", "32 项测试")]
    tw = (CONTENT_W - 0.36) / 3
    for i, (num, lab) in enumerate(stats):
        stat_tile(slide, MARGIN + i * (tw + 0.18), 1.95, tw, 1.1, num, lab)

    card(slide, MARGIN, 3.35, 5.62, 2.35, fill=PAPER, line=LINE, radius=0.05)
    add_text(slide, MARGIN + 0.24, 3.5, 5.1, 0.28, "已测", 10, True, ACCENT)
    add_bullets(slide, MARGIN + 0.24, 3.88, 5.1, 1.6, [
        "冷启动 413ms / 612ms（本机）",
        "npm install 40 秒，5 个包",
        "32 项测试 1.03 秒，连续 3 轮全过",
        "首轮 31/32，1 次偶发 400 未复现",
    ], size=9.0, gap=4, line=1.3)

    card(slide, 6.72, 3.35, 5.62, 2.35, fill="FBEFEA", line=None, radius=0.05)
    add_text(slide, 6.96, 3.5, 5.1, 0.28, "未测", 10, True, PEACH)
    add_bullets(slide, 6.96, 3.88, 5.1, 1.6, [
        "真实模型端到端时延",
        "4G / 弱网首屏",
        "并发压测（>2 个图片任务）",
        "多设备 Supabase 同步",
    ], size=9.0, gap=4, line=1.3, bullet_color=PEACH)

    add_text(slide, MARGIN, 6.0, CONTENT_W, 0.4,
             "未测的不会写成“通过”；答辩时如被问，直接说未验证。",
             11.5, True, INK)
    footer(slide, 22)
    notes(slide, "性能页分两栏：左边已测，右边未测。"
                 "已测的是启动、安装、测试；未测的是真实模型时延、弱网、并发压测、多设备同步。"
                 "最后一句：未测的不写成通过。"
                 "如果评委追问真实生成效果，就承认还没跑真实密钥，这是当前最大缺口。")


# ------------------------------------------------------------ 23 版本演进
def s23_evolution(prs):
    slide = new_slide(prs)
    header(slide, 23, "06 · 演进链路", "三版：从“能生成”到“能保存、能同步”",
           "时间线按开发计划与文件时间整理；不是 Git 提交分布。")

    timeline(slide, MARGIN, 2.28, CONTENT_W, [
        {"date": "V0.1 · 10-27", "title": "文案 + 诊断",
         "body": "单页文案、解析输入、错误提示；先把最小链路跑通。"},
        {"date": "V0.2 · 10-29", "title": "本地库 + 多页",
         "body": "IndexedDB 自动保存、3–6 页结构、ZIP 导出。"},
        {"date": "V0.3 · 10-30", "title": "云端 + 持久化",
         "body": "Supabase Magic Link、RLS、revision；图片任务持久化。"},
    ])

    rows = [
        ("开发计划", "两份计划，任务均已勾选", "功能拆分与完成顺序"),
        ("代码与测试", "32 项测试、约束行号", "当前行为可回归"),
        ("文件时间", "10-27 / 10-29 / 10-30", "版本先后（非 commit 时间）"),
        ("实测记录", "第 16–17 页", "启动 / 安装 / 测试数字"),
    ]
    table(slide, MARGIN, 4.42, CONTENT_W, [2.4, 5.6, 3.53],
          ["证据", "本项目中有什么", "能说明什么"], rows,
          head_h=0.38, row_h=0.38, size=8.3, head_size=8.8)

    add_text(slide, MARGIN, 6.42, CONTENT_W, 0.36,
             "没有 Git 提交分布，时间线按开发计划与文件时间整理；不伪造 commit 时间。",
             8.8, False, FAINT)
    footer(slide, 23)
    notes(slide, "三版演进：10-27 文案和诊断，10-29 本地库和多页，10-30 云端和持久化。"
                 "注意：这是按开发计划和文件时间整理的，不是 Git 提交分布。"
                 "仓库目前没有提交历史，我不伪造 commit 时间；这一点在答辩时要主动说明。")


# ------------------------------------------------------------ 24 转折点
def s24_turning(prs):
    slide = new_slide(prs)
    header(slide, 24, "06 · 演进链路", "三个转折点：每次都是把“靠人”改成“靠约束”",
           "功能变多不是转折，失败方式变得可控才是。")

    rows = [
        ("自由文本 → JSON", "前端无法可靠解析，字段缺失只能靠眼",
         "请求 json_object + 服务端 validateOutput", "坏输出在进入 UI 前失败"),
        ("失败重试 → uncertain", "超时后重试可能重复扣费",
         "6 状态 + 幂等键 + 额度预占", "不确定性显式化，人工确认"),
        ("仅本地 → 本地优先 + 云端", "换设备看不到；云端覆盖会丢编辑",
         "revision 条件更新 + 409 + 本地保留", "冲突可见，不静默覆盖"),
    ]
    table(slide, MARGIN, 1.95, CONTENT_W, [2.2, 3.2, 3.0, 3.13],
          ["转折", "之前的失败", "改了什么", "现在的结果"], rows,
          head_h=0.44, row_h=1.15, size=9.0, head_size=9.4)

    add_text(slide, MARGIN, 5.95, CONTENT_W, 0.4,
             "转折点不是功能变多，而是失败方式变得可控。",
             13, True, INK)
    for i, label in enumerate(["可检查", "可回归", "可解释"]):
        pill(slide, MARGIN + i * 1.3, 6.55, 1.1, 0.3, label, 8.2,
             fill=MIST, color=ACCENT, line=None)
    footer(slide, 24)
    notes(slide, "三个转折点：自由文本改 JSON、失败重试改 uncertain、仅本地改本地优先加云端。"
                 "共同点不是功能变多，而是失败方式变得可控：可检查、可回归、可解释。")


# ------------------------------------------------------------ 25 已知限制
def s25_limits(prs):
    slide = new_slide(prs)
    header(slide, 25, "07 · 已知限制", "四个边界：现在不解决，以及为什么",
           "会解决的写后续，不解决的写原因；不把“没做完”包装成“规划中”。")

    items = [
        ("01", "单进程",
         "任务队列、限流、额度都在内存/本地文件；不适合多进程或正式计费。",
         "后续：不用当前架构硬扛；要上量先换持久化队列。"),
        ("02", "字段级事实防线",
         "只校验时间/地点/主办方；自由文本仍可能有事实错误。",
         "后续：会加发布前检查清单，不承诺零错误。"),
        ("03", "只适配一套生图格式",
         "当前按 OpenAI Images API 实现；其他供应商要另写适配器。",
         "后续：会做适配层，不以“兼容所有”宣传。"),
        ("04", "真实端到端未验证",
         "没有用真实密钥跑完整生成；Supabase 多设备同步也未实测。",
         "后续：答辩前补测；未测前不写成通过。"),
    ]
    cw = (CONTENT_W - 0.25) / 2
    for i, (no, title, body, next_step) in enumerate(items):
        x = MARGIN + (i % 2) * (cw + 0.25)
        y = 1.95 + (i // 2) * 2.0
        card(slide, x, y, cw, 1.82, fill=PAPER, line=LINE, radius=0.05)
        add_text(slide, x + 0.24, y + 0.16, 0.5, 0.24, no, 8.5, True, PEACH, spc=80)
        add_text(slide, x + 0.24, y + 0.44, cw - 0.48, 0.3, title, 12.5, True, INK)
        add_text(slide, x + 0.24, y + 0.82, cw - 0.48, 0.55, body, 8.7,
                 False, MUTED, line=1.35)
        add_text(slide, x + 0.24, y + 1.42, cw - 0.48, 0.3, next_step, 8.2,
                 False, ACCENT)

    add_text(slide, MARGIN, 6.25, CONTENT_W, 0.4,
             "把边界写清楚，比把能力写大更难，也更有用。",
             12.5, True, INK)
    footer(slide, 25)
    notes(slide, "四个限制：单进程、只做字段级事实防线、只适配一套生图格式、真实端到端没验证。"
                 "每条都写后续：能解决的说怎么解决，不解决的说为什么。"
                 "特别是第四条，答辩前如果没补测，就不要说已经跑通。")


# ------------------------------------------------------------ 26 附录 A
def s26_appendix(prs):
    slide = new_slide(prs)
    header(slide, 26, "附录 A", "没有原始对话时，证据链怎么写",
           "规范允许降级，但不允许补造。")

    card(slide, MARGIN, 1.95, 5.3, 3.95, fill="243C2A", line=None, radius=0.05)
    add_text(slide, MARGIN + 0.28, 2.18, 4.75, 0.3, "非会话类证据说明", 10,
             True, "A9C78F")
    add_text(slide, MARGIN + 0.28, 2.58, 4.72, 2.2,
             "本项目未保留与 AI 的原始对话记录。以下内容不冒充对话截图，"
             "而是以代码约束、测试用例、开发计划和实测记录作为替代证据，"
             "说明需求拆解与纠偏过程。",
             10.0, False, "E7EFDF", line=1.55)
    add_block(slide, MARGIN + 0.28, 4.75, 4.7, 1.0, [
        ("不补造对话", {"size": 8.6, "color": "C3D5B7"}),
        ("不改时间戳", {"size": 8.6, "color": "C3D5B7"}),
        ("不写占位符", {"size": 8.6, "color": "C3D5B7"}),
    ], line=1.3, gap=2)

    rows = [
        ("代码约束", "字段/状态/权限的行号", "能证明约束存在，不能证明是谁提出的"),
        ("32 项测试", "输入→期望→实际", "能证明行为，不能还原对话"),
        ("开发计划", "任务拆分与勾选", "能证明顺序，不能证明每次纠偏"),
        ("实测记录", "启动/安装/测试数字", "能证明环境，不能证明设计意图"),
    ]
    table(slide, 6.45, 1.95, 5.98, [1.5, 2.3, 2.18],
          ["证据", "有什么", "能证明 / 不能证明"], rows,
          head_h=0.42, row_h=0.85, size=7.8, head_size=8.4)

    add_text(slide, MARGIN, 6.1, CONTENT_W, 0.4,
             "这会把“过程分”降一档，但不会因为伪造而归零。",
             11.5, True, INK)
    add_text(slide, MARGIN, 6.55, CONTENT_W, 0.3,
             "答辩前如能补齐 3 个真实案例，按案例模板替换本章，不保留此降级写法。",
             8.4, False, FAINT)
    footer(slide, 26)
    notes(slide, "附录 A 是降级写法。原始对话没保留，我不补造，也不改时间戳。"
                 "替代证据四类：代码约束、32 项测试、开发计划、实测记录；每类都写清楚能证明什么、不能证明什么。"
                 "这会让过程分降一档，但比伪造安全。"
                 "如果答辩前能补齐三个真实案例，就替换这一章。")


# ---------------------------------------------------------------- 27 结语
def s27_end(prs):
    slide = new_slide(prs, dark=True)

    circle(slide, 9.6, -1.2, 5.2, fill=None, line="3B5136", line_w=1.1)
    circle(slide, 10.4, 5.4, 2.2, fill=None, line="3B5136", line_w=0.8)

    add_text(slide, MARGIN, 1.15, 6.0, 0.24, "VIBECANVAS  /  END", 9.5, True,
             SOFT, spc=260)
    add_block(slide, MARGIN, 1.75, 10.0, 2.0, [
        ("把 AI 的能力，", {"size": 36, "bold": True, "color": "F7FAEF"}),
        ("关进可验证的边界里。", {"size": 36, "bold": True, "color": "F7FAEF"}),
    ], line=1.24, gap=0)

    rule(slide, MARGIN, 4.12, 1.1, ACCENT, 0.045)
    add_text(slide, MARGIN, 4.38, 9.6, 0.4,
             "这就是 VibeCanvas：一个能被检查的校园海报微工坊。",
             14, False, "D7E5CB")

    stats = [("32", "项测试"), ("6", "个任务状态"), ("2", "条启动路径")]
    for i, (num, lab) in enumerate(stats):
        x = MARGIN + i * 2.3
        add_text(slide, x, 5.12, 1.6, 0.55, num, 28, True, "F4F8EF")
        add_text(slide, x, 5.7, 1.9, 0.3, lab, 9, False, "9FB792")

    add_text(slide, MARGIN, 6.55, 6.0, 0.3, "谢谢，欢迎提问。", 11, False, "C3D5B7")
    add_text(slide, SLIDE_W - MARGIN - 2.6, 6.55, 2.6, 0.3,
             "传智杯 · 2026 省赛", 9, False, "7C9A6C", align=PP_ALIGN.RIGHT)
    notes(slide, "结尾只留一句话：把 AI 的能力，关进可验证的边界里。"
                 "三个数字：32 项测试、6 个任务状态、2 条启动路径。"
                 "然后停，等提问。")
