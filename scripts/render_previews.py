#!/usr/bin/env python3
"""Render crisp module screenshots from compiled LaTeX template PDFs.

Outputs:
  - <cat>/<slug>/previews/*.png       (for GitHub README_SHOWCASE.md)
  - docs/assets/previews/<id>/*.webp  (lightweight assets for GitHub Pages)
  - catalog/previews_manifest.json
"""
import argparse
import json
import os
import fitz  # PyMuPDF
from PIL import Image

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS_PREV = os.path.join(BASE, "docs", "assets", "previews")
os.makedirs(DOCS_PREV, exist_ok=True)

# Each entry: (pdf_rel, modules)
# Module tuple: (filename_stem, page_1idx, label_zh, label_en, crop_norm_or_None)
# crop_norm = (x0, y0, x1, y1) in [0, 1] fraction of page rect
SPECS = {
    "books/gaoxian-classical-mechanics": (
        "main.pdf",
        [
            ("01-cover", 1, "扉页 / 书名页", "Title Page"),
            ("02-preface", 3, "前言（罗马页码）", "Preface (Roman Numerals)"),
            ("03-toc", 5, "目录层次与引导点", "Table of Contents"),
            ("04-intro-table", 8, "绪论与三线表对比", "Introduction & Three-Line Table"),
            ("05-chapter", 9, "正文章节与小节", "Chapter & Section Layout"),
            ("06-example-box", 12, "浅灰徽章例题框", "Example Box"),
            ("07-appendix", 17, "数学附录与公式编号", "Appendix & Numbering"),
        ],
    ),
    "books/elegantbook": (
        "elegantbook-cn.pdf",
        [
            ("01-cover", 1, "现代彩色封面", "Modern Cover"),
            ("02-toc", 2, "双栏/精致目录", "Table of Contents"),
            ("03-chapter", 4, "章标题与正文排版", "Chapter Opener & Body"),
            ("04-table", 7, "主题配色与三线表", "Themes & Table"),
            ("05-theorem", 10, "定理环境对照表", "Theorem Environments"),
            ("06-code-box", 12, "示例框与排版细节", "Example Box & Typography"),
        ],
    ),
    "books/kaobook": (
        "examples/documentation/main.pdf",
        [
            ("01-cover", 1, "极简学术书封面", "Book Cover"),
            ("02-toc", 4, "目录结构", "Table of Contents"),
            ("03-part-opener", 10, "部分页（Part）设计", "Part Opener"),
            ("04-margin", 14, "特色旁注栏（Margin Notes）", "Margin Notes Layout"),
            ("05-figures", 16, "图表与旁注图表", "Figures & Margin Floats"),
            ("06-design", 30, "版面几何与索引", "Page Geometry & Design"),
        ],
    ),
    "books/latex-mimosis": (
        "Thesis.pdf",
        [
            ("01-cover", 1, "极简现代标题页", "Minimalist Title Page"),
            ("02-abstract", 3, "摘要排版", "Abstract"),
            ("03-toc", 5, "目录层次", "Table of Contents"),
            ("04-code", 10, "正文与字体代码配置", "Body & Code Listing"),
            ("05-typography", 12, "数学算子与排版细节", "Math Operators & Typography"),
            ("06-bibliography", 17, "参考文献列表", "Bibliography"),
        ],
    ),
    "thesis/thuthesis": (
        "thuthesis-example.pdf",
        [
            ("01-cover", 1, "中文封面（校徽与字段）", "Chinese Cover Page"),
            ("02-cover-en", 3, "英文封面", "English Cover Page"),
            ("03-committee", 5, "指导小组与答辩委员会页", "Committee Page"),
            ("04-toc", 12, "目录页", "Table of Contents"),
            ("05-notation", 16, "符号与缩略语表", "Notation & Abbreviations"),
            ("06-figures", 20, "图表示例与三线表", "Figures & Tables"),
            ("07-citations", 25, "参考文献引用规范", "Citations & BibTeX"),
        ],
    ),
    "thesis/ustcthesis": (
        "main.pdf",
        [
            ("01-cover", 1, "外封面（学位类型）", "Outer Cover Page"),
            ("02-title-cn", 3, "中文扉页（分类号/密级）", "Chinese Title Page"),
            ("03-title-en", 5, "英文扉页", "English Title Page"),
            ("04-abstract-en", 14, "英文摘要", "English Abstract"),
            ("05-lof", 16, "插图清单", "List of Figures"),
            ("06-math", 25, "unicode-math 数学公式", "Math Typography"),
            ("07-references", 30, "参考文献列表", "References"),
        ],
    ),
    "papers/arxiv-style": (
        "template.pdf",
        [
            ("01-title-abstract", 1, "标题区、作者与摘要", "Title, Authors & Abstract"),
            ("02-body-math", 2, "正文、公式与图表", "Body, Math & Figures"),
            ("03-tables-refs", 3, "表格与参考文献", "Tables & References"),
        ],
    ),
    "papers/elegantpaper": (
        "elegantpaper-cn.pdf",
        [
            ("01-title", 1, "论文标题与摘要区", "Title & Abstract"),
            ("02-body", 2, "章节排版与列表", "Sections & Typography"),
            ("03-math-table", 3, "公式与回归表格", "Equations & Tables"),
            ("04-refs", 5, "附录与参考文献", "Appendix & Bibliography"),
        ],
    ),
    "slides/moloch": (
        "examples/demo.pdf",
        [
            ("01-title", 1, "标题页", "Title Slide"),
            ("02-toc", 2, "目录页", "Table of Contents"),
            ("03-section", 3, "章节过渡页（带进度条）", "Section Divider"),
            ("04-content", 8, "正文与元素排版", "Content Slide"),
            ("05-title-opts", 25, "标题页变体说明", "Title Variants"),
            ("06-refs", 33, "参考文献页", "References Slide"),
        ],
    ),
    "slides/sjtubeamer": (
        "main.pdf",
        [
            ("01-cover", 1, "交大主题封面", "Cover Slide"),
            ("02-toc", 3, "章节目录", "Table of Contents"),
            ("03-math", 8, "数学公式排版示例", "Math Equations Slide"),
            ("04-graphics", 10, "TikZ 矢量图形示例", "TikZ Graphics Slide"),
            ("05-section", 20, "章节过渡页", "Section Transition"),
            ("06-end", 66, "致谢尾页", "Ending Slide"),
        ],
    ),
    "slides/thu-beamer-theme": (
        "slide.pdf",
        [
            ("01-cover", 1, "清华紫主题封面", "Cover Slide"),
            ("02-toc", 2, "顶部导航与目录", "Navigation & Outline"),
            ("03-content", 6, "要点列表与配色", "Bullet Content Slide"),
            ("04-math", 16, "多行公式排版", "Math Equations Slide"),
            ("05-code", 21, "代码环境展示", "Code Listing Slide"),
            ("06-end", 29, "致谢结束页", "Thank You Slide"),
        ],
    ),
    "notes/elegantnote": (
        "elegantnote-cn.pdf",
        [
            ("01-cover", 1, "横版标题页（Pad 友好）", "Title Page (Pad-Friendly)"),
            ("02-options", 3, "护眼模式与外观设置", "Color Modes & Options"),
            ("03-fonts", 5, "中文字体选项说明", "CJK Font Configuration"),
            ("04-writing", 9, "数学写作示例", "Math Writing Example"),
            ("05-table", 10, "三线表与回归结果", "Regression Table"),
        ],
    ),
    "resumes/awesome-cv": (
        "examples/resume.pdf",
        [
            ("01-page1", 1, "第 1 页：头部与工作经历", "Page 1: Header & Experience"),
            ("02-page2", 2, "第 2 页：项目与技能经历", "Page 2: Projects & Experience"),
            ("03-page3", 3, "第 3 页：荣誉与附加模块", "Page 3: Honors & Extras"),
        ],
    ),
    "resumes/billryan-resume": (
        "resume_photo.pdf",
        [
            ("01-full", 1, "完整单页简历（含照片位）", "Full Single-Page Resume"),
            ("02-header", 1, "模块特写：个人信息与教育", "Module: Header & Education", (0.0, 0.0, 1.0, 0.36)),
            ("03-experience", 1, "模块特写：经历与技能", "Module: Experience & Skills", (0.0, 0.32, 1.0, 0.92)),
        ],
    ),
    "resumes/sb2nov-resume": (
        "sourabh_bajaj_resume.pdf",
        [
            ("01-full", 1, "完整单页工程师简历", "Full Single-Page Resume"),
            ("02-header-edu", 1, "模块特写：头部与教育背景", "Module: Header & Education", (0.0, 0.0, 1.0, 0.30)),
            ("03-exp-proj", 1, "模块特写：工作与项目经历", "Module: Experience & Projects", (0.0, 0.28, 1.0, 0.78)),
            ("04-skills", 1, "模块特写：技能栈列表", "Module: Technical Skills", (0.0, 0.75, 1.0, 1.0)),
        ],
    ),
    "posters/gemini-poster": (
        "poster.pdf",
        [
            ("01-full", 1, "完整 A0 横版学术海报", "Full A0 Landscape Poster"),
            ("02-header", 1, "模块特写：海报标题栏与徽标", "Module: Header Banner", (0.0, 0.0, 1.0, 0.22)),
            ("03-col-left", 1, "模块特写：左栏正文与高亮框", "Module: Left Column & Alert", (0.0, 0.18, 0.36, 0.85)),
            ("04-col-mid", 1, "模块特写：中栏表格与图表", "Module: Middle Column & Tables", (0.33, 0.18, 0.67, 0.85)),
            ("05-col-right", 1, "模块特写：右栏结论与参考文献", "Module: Right Column & Refs", (0.64, 0.18, 1.0, 0.85)),
        ],
    ),
    "homework-exams/latex-homework": (
        "homework.pdf",
        [
            ("01-cover", 1, "课程作业封面页", "Homework Cover Page"),
            ("02-problem1", 2, "题目与解答环境", "Problem & Solution"),
            ("03-math", 4, "公式推导与排版", "Math Derivation"),
            ("04-end", 7, "复杂习题与图形", "Advanced Problem"),
        ],
    ),
    "homework-exams/exam-zh": (
        "example-single.pdf",
        [
            ("01-page1", 1, "卷头、注意事项与选择题", "Header & Multiple Choice"),
            ("02-page2", 2, "选择与填空题排版", "Fill-in-the-Blank Section"),
            ("03-page3", 3, "解答题与分值标注", "Problem Solving & Scoring"),
            ("04-page4", 4, "压轴大题与选考题", "Final Problems"),
        ],
    ),
    # --- Expanded Collection (+21 templates) ---
    "books/cntextbook": (
        "main.pdf",
        [
            ("01-cover", 1, "TikZ 几何封面", "TikZ Cover Page"),
            ("02-title", 3, "内扉页", "Title Page"),
            ("03-chapter", 7, "正文章节排版", "Chapter Opener & Body"),
            ("04-theorem", 8, "定理与证明环境", "Theorem & Proof"),
            ("05-refs", 13, "参考文献列表", "References"),
        ],
    ),
    "thesis/sjtuthesis": (
        "main.pdf",
        [
            ("01-cover", 1, "中文封面", "Chinese Cover"),
            ("02-cover-en", 3, "英文封面", "English Cover"),
            ("03-declaration", 5, "原创性声明页", "Declaration"),
            ("04-abstract", 7, "中文摘要", "Chinese Abstract"),
            ("05-math", 26, "数学公式与标注", "Math Equations"),
            ("06-cv", 47, "攻读学位期间简历", "Author Resume"),
        ],
    ),
    "thesis/zjuthesis": (
        "out/zjuthesis.pdf",
        [
            ("01-cover", 1, "本科毕业论文封面", "Cover Page"),
            ("02-pledge", 3, "承诺书页", "Pledge Page"),
            ("03-ack", 5, "致谢页", "Acknowledgements"),
            ("04-resume", 23, "作者简历", "Author Resume"),
            ("05-review", 47, "开题考核页", "Proposal Review"),
        ],
    ),
    "thesis/fduthesis": (
        "test/test.pdf",
        [
            ("01-cover", 1, "复旦学位论文封面", "Cover Page"),
            ("02-committee", 2, "指导小组页", "Committee Page"),
            ("03-toc", 3, "目录页", "Table of Contents"),
            ("04-chapter", 20, "章节排版示例", "Chapter Layout"),
            ("05-declaration", 39, "独创性声明", "Declaration"),
        ],
    ),
    "thesis/njuthesis": (
        "template/njuthesis-sample.pdf",
        [
            ("01-cover", 1, "南大学位论文封面", "Cover Page"),
            ("02-title-cn", 3, "中文扉页", "Chinese Title Page"),
            ("03-title-en", 5, "英文扉页", "English Title Page"),
            ("04-body", 9, "正文章节与引用", "Body & Citation"),
            ("05-refs", 11, "参考文献", "References"),
        ],
    ),
    "thesis/cambridge-phd-thesis": (
        "thesis.pdf",
        [
            ("01-cover", 1, "剑桥博士论文封面", "Cover Page"),
            ("02-dedication", 3, "题献页", "Dedication"),
            ("03-declaration", 5, "声明页", "Declaration"),
            ("04-chapter", 23, "正文章节排版", "Chapter Typography"),
            ("05-lists", 24, "列表与内容块", "Lists & Content"),
            ("06-index", 39, "索引页", "Index"),
        ],
    ),
    "thesis/whu-thesis": (
        "demo.pdf",
        [
            ("01-cover", 1, "武汉大学论文封面", "Cover Page"),
            ("02-title-en", 3, "英文标题页", "English Title Page"),
            ("03-declaration", 5, "原创性声明", "Declaration"),
            ("04-abstract", 7, "中文摘要", "Chinese Abstract"),
        ],
    ),
    "papers/arxiv-template-pro": (
        "paper.pdf",
        [
            ("01-title", 1, "标题、作者与资源图标栏", "Title & Resource Links"),
            ("02-body", 2, "正文结构", "Main Body"),
            ("03-mid", 6, "实验与图表区", "Experiments & Figures"),
            ("04-end", 12, "附录与收尾", "Appendix"),
        ],
    ),
    "papers/scientific-article": (
        "template/template.pdf",
        [
            ("01-page1", 1, "标题、摘要与正文", "Title, Abstract & Body"),
            ("02-page2", 2, "图表与参考文献", "Figures & References"),
        ],
    ),
    "slides/simpleplus-beamer": (
        "sample.pdf",
        [
            ("01-title", 1, "极简封面页", "Title Slide"),
            ("02-blocks", 4, "高亮块元素", "Highlighted Blocks"),
            ("03-table", 6, "三线表展示", "Table Slide"),
            ("04-theorem", 7, "定理框样式", "Theorem Slide"),
            ("05-end", 11, "结束页", "Ending Slide"),
        ],
    ),
    "slides/simpledarkblue-beamer": (
        "sample.pdf",
        [
            ("01-title", 1, "深蓝极简封面", "Title Slide"),
            ("02-blocks", 4, "高亮内容块", "Highlighted Blocks"),
            ("03-table", 6, "数据表格", "Table Slide"),
            ("04-theorem", 7, "定理环境", "Theorem Slide"),
            ("05-end", 11, "结束页", "Ending Slide"),
        ],
    ),
    "slides/arguelles-beamer": (
        "demo-arguelles.pdf",
        [
            ("01-title", 1, "排版美学封面", "Title Slide"),
            ("02-subtitle", 2, "标题与副标题帧", "Subtitle Frame"),
            ("03-theorem", 3, "定理公式展示", "Theorem Equation"),
            ("04-bg", 4, "背景图帧", "Background Image Frame"),
            ("05-end", 7, "极简致谢尾页", "Plain Thank-You Slide"),
        ],
    ),
    "slides/execushares-beamer": (
        "sample.pdf",
        [
            ("01-title", 1, "现代暗红封面", "Title Slide"),
            ("02-toc", 2, "目录页", "Table of Contents"),
            ("03-section", 3, "章节过渡页", "Section Divider"),
            ("04-content", 4, "正文要点帧", "Content Slide"),
            ("05-backup", 12, "备份页示例", "Backup Slide"),
        ],
    ),
    "slides/ustcbeamer": (
        "main.pdf",
        [
            ("01-title", 1, "中科大主题封面", "Cover Slide"),
            ("02-toc", 2, "大纲目录", "Outline"),
            ("03-content", 4, "内容列表页", "Bullet Slide"),
            ("04-math", 10, "量子公式示例", "Equation Slide"),
            ("05-end", 17, "致谢尾页", "Thank-You Slide"),
        ],
    ),
    "slides/scu-beamer": (
        "main.pdf",
        [
            ("01-toc", 2, "川大红目录页", "Outline Slide"),
            ("02-intro", 3, "模板介绍页", "Intro Slide"),
            ("03-math1", 23, "质能方程与推导", "Equation Slide I"),
            ("04-math2", 24, "分段公式排版", "Equation Slide II"),
            ("05-appendix", 45, "附录与页脚样式", "Appendix Slide"),
        ],
    ),
    "slides/thubeamer-yang": (
        "main.pdf",
        [
            ("01-title", 1, "清华紫导航封面", "Cover Slide"),
            ("02-toc", 2, "目录页", "Outline"),
            ("03-work", 3, "研究内容页", "Research Content"),
            ("04-progress", 4, "进度与插图页", "Progress & Figure"),
            ("05-end", 16, "致谢页", "Thank-You Slide"),
        ],
    ),
    "resumes/deedy-resume": (
        "OpenFonts/deedy_resume-openfont.pdf",
        [
            ("01-full", 1, "经典双栏单页简历", "Full Two-Column Resume"),
            ("02-header", 1, "模块特写：头部与教育", "Module: Header & Education", (0.0, 0.0, 1.0, 0.34)),
            ("03-columns", 1, "模块特写：双栏经历与项目", "Module: Experience & Projects", (0.0, 0.32, 1.0, 0.96)),
        ],
    ),
    "resumes/twenty-seconds-cv": (
        "Twenty-Seconds_cv.pdf",
        [
            ("01-full", 1, "侧边栏现代单页简历", "Full Sidebar CV"),
            ("02-sidebar", 1, "模块特写：左侧信息与技能环", "Module: Left Sidebar", (0.0, 0.0, 0.36, 0.95)),
            ("03-main", 1, "模块特写：右侧时间线经历", "Module: Main Timeline", (0.33, 0.0, 1.0, 0.95)),
        ],
    ),
    "resumes/simple-resume-cv": (
        "CV.pdf",
        [
            ("01-page1", 1, "第 1 页：教育与核心经历", "Page 1: Education & Experience"),
            ("02-page2", 2, "第 2 页：活动与附加信息", "Page 2: Activities"),
            ("03-page3", 3, "第 3 页：排版用法说明", "Page 3: Usage Notes"),
        ],
    ),
    "posters/china3dv-poster": (
        "main.pdf",
        [
            ("01-full", 1, "完整横版会议海报", "Full Conference Poster"),
            ("02-header", 1, "模块特写：顶栏标题", "Module: Header Banner", (0.0, 0.0, 1.0, 0.22)),
            ("03-left", 1, "模块特写：左栏方法与图文", "Module: Left Column", (0.0, 0.18, 0.50, 0.92)),
            ("04-right", 1, "模块特写：右栏实验与结论", "Module: Right Column", (0.50, 0.18, 1.0, 0.92)),
        ],
    ),
    "homework-exams/gaokaotex": (
        "exam-a4.pdf",
        [
            ("01-page1", 1, "A4 试卷卷头与选择题", "A4 Exam Header & Choices"),
            ("02-page2", 2, "解答题与评分排版", "Problem Solving Layout"),
        ],
    ),
    # --- Expanded Wave 3 (+18 templates -> 57 total) ---
    "notes/songti-morandi-note": (
        "main.pdf",
        [
            ("01-cover", 1, "宋体莫兰迪封面与目录", "Cover & TOC"),
            ("02-styles", 2, "莫兰迪色框与样式演示", "Morandi Callout Styles"),
        ],
    ),
    "notes/traviscj-notes": (
        "latex_notes_template.pdf",
        [
            ("01-page1", 1, "极简英文笔记版式", "Single-Page Note Layout"),
        ],
    ),
    "notes/thu-ama-cheatsheet": (
        "main.pdf",
        [
            ("01-page1", 1, "高密度代数速查表第 1 页", "Dense Cheatsheet Page 1"),
            ("02-page2", 2, "群作用与引理速查第 2 页", "Dense Cheatsheet Page 2"),
        ],
    ),
    "posters/lu-tikzposter": (
        "example_landscape.pdf",
        [
            ("01-full", 1, "完整 A0 横版 TikZ 海报", "Full A0 Landscape TikZ Poster"),
            ("02-header", 1, "模块特写：海报标题栏", "Module: Header", (0.0, 0.0, 1.0, 0.22)),
            ("03-body", 1, "模块特写：多栏内容块", "Module: Content Blocks", (0.0, 0.20, 0.52, 0.90)),
        ],
    ),
    "posters/tudoposter": (
        "poster.pdf",
        [
            ("01-full", 1, "完整 A0 竖版学术海报", "Full A0 Portrait Poster"),
            ("02-header", 1, "模块特写：顶栏标题", "Module: Header", (0.0, 0.0, 1.0, 0.18)),
            ("03-cols", 1, "模块特写：正文分栏", "Module: Columns", (0.0, 0.16, 1.0, 0.65)),
        ],
    ),
    "slides/sunyancn-beamer": (
        "slides.pdf",
        [
            ("01-toc", 1, "目录与导航栏", "Outline & Navigation"),
            ("02-mid", 13, "正文章节展示", "Content Frame"),
            ("03-end", 25, "收尾与致谢页", "Closing Slide"),
        ],
    ),
    "slides/pku-beamer-2026": (
        "main.pdf",
        [
            ("01-title", 1, "极简北大红 16:9 封面", "Minimalist PKU Cover"),
            ("02-toc", 2, "目录页", "Outline Slide"),
            ("03-cn", 3, "中文宋体排版示例", "Chinese Typography Frame"),
            ("04-content", 8, "内容与高亮块", "Content & Blocks"),
            ("05-end", 14, "致谢尾页", "Thank-You Slide"),
        ],
    ),
    "slides/dlut-beamer-v2": (
        "slide.pdf",
        [
            ("01-title", 1, "大连理工蓝主题封面", "DLUT Cover Slide"),
            ("02-toc", 2, "目录页", "Outline Slide"),
            ("03-math", 14, "无编号与多行公式", "Equations Frame"),
            ("04-end", 27, "致谢尾页", "Thank-You Slide"),
        ],
    ),
    "slides/ruc-beamer": (
        "slide.pdf",
        [
            ("01-title", 1, "人大红学术封面", "RUC Cover Slide"),
            ("02-toc", 2, "目录导航页", "Outline Slide"),
            ("03-content", 15, "正文要点帧", "Content Frame"),
            ("04-end", 29, "致谢结束页", "Thank-You Slide"),
        ],
    ),
    "thesis/tongjithesis": (
        "main.pdf",
        [
            ("01-cover", 1, "同济本科毕业论文封面", "Cover Page"),
            ("02-info", 2, "信息说明页", "Info Page"),
            ("03-toc", 6, "带装订线目录", "Table of Contents"),
            ("04-body", 28, "正文章节与样式", "Body Typography"),
            ("05-ack", 54, "谢辞页", "Acknowledgements"),
        ],
    ),
    "thesis/hfuttug-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "外封面", "Outer Cover"),
            ("02-title", 3, "中文扉页", "Chinese Title Page"),
            ("03-notation", 14, "符号说明表", "Notation List"),
            ("04-appendix", 26, "附录页", "Appendix"),
        ],
    ),
    "resumes/cleancv": (
        "main.pdf",
        [
            ("01-page1", 1, "第 1 页：头部与经历", "Page 1: Header & Experience"),
            ("02-page2", 2, "第 2 页：学术论文列表", "Page 2: Publications"),
            ("03-page3", 3, "第 3 页：报告与授课", "Page 3: Talks & Teaching"),
        ],
    ),
    "resumes/chinese-resume-work": (
        "work-resume.pdf",
        [
            ("01-full", 1, "完整单页中文求职简历", "Full Chinese Work Resume"),
            ("02-header", 1, "模块特写：个人信息与意向", "Module: Header", (0.0, 0.0, 1.0, 0.30)),
            ("03-body", 1, "模块特写：经历与项目", "Module: Body", (0.0, 0.28, 1.0, 0.95)),
        ],
    ),
    "homework-exams/nsfc-application": (
        "nsfc-temp.pdf",
        [
            ("01-page1", 1, "国自然 2026 报告正文提纲", "NSFC 2026 Header & Outline"),
            ("02-page2", 2, "立项依据与说明", "Rationale & Usage"),
            ("03-page3", 3, "研究内容与创新点", "Research Plan"),
            ("04-page4", 4, "完成项目情况", "Prior Projects"),
        ],
    ),
    "homework-exams/sysu-labreport": (
        "main.pdf",
        [
            ("01-cover", 1, "中大物天实验报告封面", "Lab Report Cover"),
            ("02-toc", 2, "实验报告目录", "Table of Contents"),
            ("03-body", 3, "预习报告与公式", "Prelab & Theory"),
            ("04-refs", 8, "参考文献", "References"),
            ("05-plot", 15, "物理势能示意图", "Physics Diagram"),
        ],
    ),
    "homework-exams/shu-labreport": (
        "shu-lab-report.pdf",
        [
            ("01-cover", 1, "上大实验报告封面", "Lab Report Cover"),
            ("02-body", 2, "实验内容与步骤框架", "Report Sections"),
        ],
    ),
    "homework-exams/nju-report": (
        "main.pdf",
        [
            ("01-cover", 1, "南大课程作业封面", "Report Cover"),
            ("02-body", 2, "正文与分节", "Body Content"),
            ("03-refs", 3, "参考文献", "References"),
        ],
    ),
    "books/ctexbook-template": (
        "book.pdf",
        [
            ("01-cover", 1, "中文书籍封面", "Book Cover"),
            ("02-toc", 2, "目录", "Table of Contents"),
            ("03-preface", 3, "前言", "Preface"),
            ("04-figure", 8, "插图与 Transformer 示例", "Figure Example"),
            ("05-index", 15, "书末索引", "Back Index"),
        ],
    ),
    # --- WAVE 4 (+8 projects incl. mega packs & global/CN universities -> 65 total) ---
    "slides/urinx-latex-ppt": (
        "blood_red.pdf",
        [
            ("01-blood-red", 1, "血红主题封面", "Blood Red Cover"),
            ("02-blood-red-p2", 2, "血红主题内页", "Blood Red Slide"),
        ],
    ),
    "resumes/mcdowell-cv": (
        "McDowell_CV_Template.pdf",
        [
            ("01-full", 1, "完整单页 McDowell 简历", "Full Single-Page McDowell CV"),
            ("02-header", 1, "模块特写：头部与教育", "Module: Header & Education", (0.0, 0.0, 1.0, 0.30)),
            ("03-body", 1, "模块特写：经历与项目", "Module: Experience & Projects", (0.0, 0.28, 1.0, 0.96)),
        ],
    ),
    "resumes/chinese-resume-postgraduate": (
        "fushi-resume-template.pdf",
        [
            ("01-full", 1, "完整单页考研复试中文简历", "Full Postgraduate Interview Resume"),
            ("02-header", 1, "模块特写：基本信息与政治面貌", "Module: Header", (0.0, 0.0, 1.0, 0.30)),
            ("03-body", 1, "模块特写：科研与竞赛经历", "Module: Research & Awards", (0.0, 0.28, 1.0, 0.95)),
        ],
    ),
    "resumes/latexcv": (
        "modern/main.pdf",
        [
            ("01-modern", 1, "Modern 风格简历", "Modern CV Style"),
        ],
    ),
    "diagrams/awesome-latex-drawing": (
        "BayesNet/BATF.pdf",
        [
            ("01-bayesnet", 1, "贝叶斯网络图示例 (BATF)", "Bayesian Network Diagram (BATF)"),
        ],
    ),
    "thesis/bupt-bachelor-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "北邮本科毕业论文封面", "Cover Page"),
            ("02-task", 2, "任务书页", "Task Sheet"),
            ("03-grade", 3, "成绩评定表", "Grading Form"),
            ("04-ack", 19, "致谢页", "Acknowledgements"),
        ],
    ),
    "thesis/hnuthesis": (
        "main.pdf",
        [
            ("01-cover", 1, "湖南大学硕士论文外封面", "Outer Cover"),
            ("02-title-cn", 2, "中文扉页（10532）", "Chinese Title Page"),
            ("03-title-en", 3, "英文扉页", "English Title Page"),
            ("04-chapter", 11, "图表与三线表", "Figures & Three-Line Table"),
            ("05-committee", 20, "答辩委员会名单", "Committee Page"),
        ],
    ),
    "thesis/oxford-engsci-thesis": (
        "ThesisMain.pdf",
        [
            ("01-cover", 1, "牛津大学工程科学系封面", "Oxford Cover Page"),
            ("02-decl", 2, "声明页", "Declaration"),
            ("03-chapter", 15, "正文章节排版", "Chapter Layout"),
            ("04-bib", 29, "参考文献", "Bibliography"),
        ],
    ),
    "slides/unipi-beamer": (
        "main.pdf",
        [
            ("01-cover", 1, "主标题页（深蓝+暖金视觉风格）", "Title Slide (Navy & Gold)"),
            ("02-section", 10, "分节过渡页（分栏色块）", "Section Divider"),
            ("03-theorem", 15, "定理、证明与开放问题块", "Theorem, Proof & Open Problem Blocks"),
            ("04-columns", 19, "双栏对比与全宽总结框", "Two-Column Comparison & Fullwidth Box"),
            ("05-soft-blocks", 35, "Soft2 无边栏着色卡片样式", "Soft2 Tinted Card Blocks"),
            ("06-code-slide", 44, "深色代码高亮专属页面", "Dark Code Frame (unipicodeframe)"),
            ("07-pseudocode", 46, "算法伪代码环境（pseudoblock）", "Pseudocode Block Environment"),
            ("08-footcite", 56, "biblatex 脚注完整引用", "Footnote Full Citation (biblatex)"),
            ("09-references", 58, "参考文献页", "References Slide"),
        ],
    ),
    "papers/review-response": (
        "review_response.pdf",
        [
            ("01-title", 1, "审稿回复封面（稿件号与作者）", "Response Cover Page"),
            ("02-cover-letter", 2, "致编辑说明信（Cover Letter）", "Cover Letter to Editor"),
            ("03-editor", 3, "编辑意见与回复区块", "Editor Comments & Response"),
            ("04-reviewer1", 4, "审稿人 1 逐点意见与修订高亮框", "Reviewer 1 Point-by-Point & Changes"),
            ("05-reviewer2", 6, "审稿人 2 总体与分条回复", "Reviewer 2 Response & Running Header"),
            ("06-partbib", 8, "分条参考文献（printpartbibliography）", "Per-Comment Bibliography"),
        ],
    ),
    "diagrams/plotneuralnet": (
        "examples/Unet/Unet.pdf",
        [
            ("01-unet", 1, "U-Net 编码器-解码器结构图", "U-Net Encoder-Decoder Diagram"),
            ("02-unet-ushape", 1, "U-Net U 型跳跃连接图", "U-Net U-Shape Skip Connections"),
            ("03-vgg16", 1, "VGG-16 卷积与全连接网络图", "VGG-16 CNN Architecture"),
            ("04-hed", 1, "HED 多尺度边缘检测网络图", "HED Multi-Scale Edge Network"),
            ("05-fcn32", 1, "FCN-32s 全卷积语义分割图", "FCN-32s Segmentation Network"),
            ("06-softmax", 1, "SoftmaxLoss 反向传播示意图", "SoftmaxLoss Forward/Backward Block"),
        ],
    ),
    "thesis/fau-book": (
        "thesis.pdf",
        [
            ("01-cover", 1, "德语数学学位论文封面", "German Math Thesis Title Page"),
            ("02-toc", 4, "目录结构", "Table of Contents"),
            ("03-chapter", 7, "细线章标题与正文排版", "Chapter Opener & Typography"),
            ("04-bibliography", 12, "参考文献页", "Bibliography"),
            ("05-index", 13, "主题索引页", "Subject Index"),
        ],
    ),
    "thesis/snu-ece-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "韩语学士学位论文封面", "Korean BSc Thesis Cover"),
            ("02-approval", 2, "导师与委员会签署页", "Approval Page"),
            ("03-toc", 4, "韩语目录", "Table of Contents"),
            ("04-chapter", 8, "公式与双语图注（占位框）", "Equations & Bilingual Subfigure Captions"),
            ("05-table", 9, "双语三线表与物理常数", "Bilingual Table & Physical Constants"),
        ],
    ),
    "diagrams/annotate-equations": (
        "annotate-equations.pdf",
        [
            ("01-cover", 1, "薛定谔方程标注总览与目录", "Schrödinger Equation Overview & TOC"),
            ("02-simple", 3, "双变量标注与高亮高度控制", "Double Annotations & Highlight Height"),
            ("03-options", 4, "透明度与标注字体定制", "Highlight Shade & Font Options"),
            ("04-styles", 5, "TikZ 样式与箭头自定义", "Custom TikZ Styles & Arrows"),
            ("05-examples", 7, "多方程变量跟踪示例", "Multi-Equation Tracking Example"),
        ],
    ),
    "posters/betterposterv2": (
        "poster.pdf",
        [
            ("01-full", 1, "Better Poster v2 完整 A0 竖版海报", "Better Poster v2 Full A0 Portrait"),
            ("02-header", 1, "顶部核心结论横幅", "Top Takeaway Banner", (0.0, 0.0, 1.0, 0.20)),
            ("03-results", 1, "双栏结果与代码模块", "Two-Column Results & Code", (0.0, 0.28, 1.0, 0.52)),
            ("04-footer", 1, "底部作者与二维码占位栏", "Footer Author & QR Zone", (0.0, 0.88, 1.0, 1.0)),
        ],
    ),
    "diagrams/tikz-bayesnet": (
        "example.pdf",
        [
            ("01-reference", 1, "节点与边类型速查表", "Node & Edge Types Reference"),
            ("02-plate-models", 2, "LDA 与隐变量盘记号图", "LDA & Plate Notation Models"),
            ("03-pca", 3, "概率 PCA 图模型", "Probabilistic PCA Graphical Model"),
            ("04-citation", 4, "引用影响力网络图", "Citation Influence Network"),
            ("05-appendix", 5, "更多图模型语法示例", "Additional Graphical Model Examples"),
        ],
    ),
    "diagrams/petarv-tikz": (
        "Deep Graph Infomax/deep_graph_infomax.pdf",
        [
            ("01-dgi", 1, "Deep Graph Infomax 图神经网络", "Deep Graph Infomax (GNN)"),
            ("02-cyclegan", 1, "CycleGAN 循环对抗网络", "CycleGAN Architecture"),
            ("03-bilstm", 1, "双向长短期记忆网络 (BiLSTM)", "Bidirectional LSTM"),
            ("04-conv2d", 1, "二维卷积操作示意图", "2D Convolution Operation"),
            ("05-cae", 1, "卷积自编码器", "Convolutional Autoencoder"),
            ("06-a3c", 1, "A3C 强化学习网络结构", "A3C Neural Network"),
        ],
    ),
    "thesis/itam-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "西语学位论文封面（占位框）", "Spanish Thesis Cover (Placeholder)"),
            ("02-rights", 2, "版权与声明页", "Copyright Declaration"),
            ("03-resumen", 3, "西语摘要（Resumen）", "Spanish Abstract"),
            ("04-toc", 5, "西语目录（Índice general）", "Table of Contents"),
            ("05-chapter", 8, "正文章节排版", "Chapter Typography"),
        ],
    ),
    "diagrams/optikz": (
        "optikz_doc.pdf",
        [
            ("01-cover", 1, "optikz 光路绘图手册封面", "optikz Manual Title Page"),
            ("02-elements", 10, "光学元件绘制示例", "Optical Elements Showcase"),
            ("03-butterfly", 18, "蝶形多程激光放大器光路与源码", "Butterfly Multi-Pass Amplifier & Code"),
            ("04-setup", 22, "复合光学实验系统图", "Composite Optical Setup Diagram"),
        ],
    ),
    "diagrams/circuitikz-examples": (
        "phaseshiftosc.pdf",
        [
            ("01-phaseshiftosc", 1, "RC 相移振荡器电路", "RC Phase-Shift Oscillator"),
            ("02-amplifier", 1, "运算放大器电路", "Op-Amp Amplifier Circuit"),
            ("03-bandpass", 1, "带通滤波器电路", "Bandpass Filter Schematic"),
            ("04-comparator", 1, "比较器电路", "Comparator Circuit"),
            ("05-lpf", 1, "低通滤波器电路", "Low-Pass Filter Schematic"),
        ],
    ),
    "notes/loom-notes": (
        "main.pdf",
        [
            ("01-cover", 1, "织纹矢量封面（Overleaf Libertinus 版）", "Woven Cover (Libertinus Edition)"),
            ("02-toc", 2, "目录与左侧织纹边线", "Table of Contents & Margin Rule"),
            ("03-active-recall", 3, "主动回忆笔记与挖空练习", "Active-Recall Notes & Cloze Blocks"),
            ("04-margins", 4, "边注、问题与掌握度进度条", "Margins, Open Threads & Warmth Gauge"),
        ],
    ),
    "notes/lecture-notes-class": (
        "lecturenotes-sample.pdf",
        [
            ("01-cover", 1, "课程讲义首页、目录与边注", "Course Header, TOC & Margin Note"),
            ("02-body", 2, "正文与边注排版", "Body & Margin Typography"),
            ("03-tables", 3, "章节结构与三线表", "Sections & Booktabs Table"),
            ("04-refs", 5, "结尾与排版细节", "Closing Page & Typography"),
        ],
    ),
    "posters/marrakech-poster": (
        "main.pdf",
        [
            ("01-full", 1, "Marrakech A0 完整海报（暖陶土配色）", "Marrakech Full A0 Poster"),
            ("02-method", 1, "图文摘要与方法论结构图", "Graphical Abstract & Methodology", (0.0, 0.12, 1.0, 0.44)),
            ("03-results", 1, "消融实验表与定性对比图", "Ablation Tables & Qualitative Results", (0.31, 0.42, 1.0, 0.66)),
            ("04-footer", 1, "致谢、二维码与机构占位栏", "Acknowledgements, QR & Logo Strip", (0.0, 0.72, 1.0, 1.0)),
        ],
    ),
    "posters/modernposter": (
        "demo.pdf",
        [
            ("01-full", 1, "Modernposter 双栏 A0 完整海报", "Modernposter Full 2-Column A0"),
            ("02-header", 1, "顶部 Metropolis 风格标题横幅", "Metropolis-Inspired Header Banner", (0.0, 0.0, 1.0, 0.14)),
            ("03-cards", 1, "双栏卡片与强调列表", "Two-Column Cards & Lists", (0.0, 0.14, 1.0, 0.68)),
            ("04-conclusion", 1, "结论与参考文献卡片", "Conclusions & References Cards", (0.0, 0.68, 1.0, 0.99)),
        ],
    ),
    "books/tufte-latex": (
        "sample-book.pdf",
        [
            ("01-cover", 3, "Tufte 风格极简扉页", "Tufte-Style Title Page"),
            ("02-toc", 5, "目录层次与版式", "Table of Contents"),
            ("03-book-design", 17, "经典四部著作扉页示意图", "Schematic Title Pages"),
            ("04-sidenotes", 22, "边注与边栏引用排版", "Sidenotes & Margin Citations"),
            ("05-table", 24, "三线表与边栏图注说明", "Booktabs Table & Margin Caption"),
        ],
    ),
    "papers/quantum-journal": (
        "quantum-template.pdf",
        [
            ("01-title", 1, "双栏标题、作者单位与摘要", "Title, Affiliations & Abstract"),
            ("02-figure-math", 2, "矢量图、公式与定理环境", "Plot, Equations & Theorems"),
            ("03-bibtex", 3, "BibTeX 规范与代码排版", "BibTeX Guidance & Listing"),
            ("04-refs", 5, "参考文献与 DOI 链接", "References & DOI Links"),
        ],
    ),
    "notes/project-logbook": (
        "logbook.pdf",
        [
            ("01-cover", 1, "研究日志封面与贡献者清单", "Logbook Cover & Contributors"),
            ("02-toc", 2, "目录与修订日期页眉", "Table of Contents & Header"),
            ("03-meetings", 5, "会议纪要与优先级待办框", "Meeting Minutes & Priority Todos"),
            ("04-tables", 13, "高亮备注与三线实验表", "Highlighted Note & Booktabs Table"),
        ],
    ),
    "thesis/tpu-master-thesis": (
        "thesis.pdf",
        [
            ("01-cover", 1, "日文修士论文封面（HaranoAji）", "Japanese Master's Thesis Cover"),
            ("02-abstract-ja", 2, "日文概要页", "Japanese Abstract"),
            ("03-toc", 4, "日文目录结构", "Table of Contents"),
            ("04-chapter", 5, "正文公式、图占位框与表格", "Chapter Math, Placeholder & Table"),
            ("05-refs", 8, "biblatex 参考文献页", "biblatex References"),
        ],
    ),
    "homework-exams/nih-r01-grant": (
        "nih-r01.pdf",
        [
            ("01-cover", 1, "R01 基金申报封面与截止日期", "R01 Proposal Cover & Deadlines"),
            ("02-summary", 3, "项目摘要与评审指南框", "Project Summary & Guidelines"),
            ("03-strategy", 6, "研究策略（Significance/Innovation/Approach）", "Research Strategy Scaffold"),
            ("04-budget", 11, "预算说明与资源页结构", "Budget Justification & Resources"),
        ],
    ),
    "homework-exams/palatino-homework": (
        "example.pdf",
        [
            ("01-problem1", 1, "首页页眉、小大写题号与证明", "Header, Small-Caps Problem & Proof"),
            ("02-euler", 2, "欧拉公式级数推导排版", "Euler's Formula Derivation"),
            ("03-todo", 3, "TODO 占位标记演示", "TODO Placeholder Box"),
            ("04-cards", 4, "概率论包容排斥原理证明", "Probability Proof Layout"),
        ],
    ),
    "diagrams/tikzorbital": (
        "tikzorbital.pdf",
        [
            ("01-cover", 1, "手册标题与作者说明", "Package Manual Title"),
            ("02-options", 4, "轨道命令与配色选项示例", "Orbital Options & Example"),
            ("03-walsh", 8, "AH2 分子轨道 Walsh 相关图", "Walsh MO Correlation Diagram"),
            ("04-source", 12, "宏包配色定义与源码清单", "Macro Source Listing"),
        ],
    ),
    "notes/latex-datasheet": (
        "example.pdf",
        [
            ("01-overview", 1, "经典器件数据手册首页（引脚图与曲线）", "Datasheet Front Page & Plots"),
            ("02-specs", 2, "电气规格三线表与极限参数", "Electrical Specs & Max Ratings"),
        ],
    ),
    "notes/cheatsheet-template": (
        "cheatsheet.pdf",
        [
            ("01-full", 1, "三栏数学公式速查表（完整页）", "Full 3-Column Math Cheatsheet"),
            ("02-left", 1, "希腊字母、符号与分式排版", "Alphabet, Notation & Fractions", (0.0, 0.0, 0.34, 0.55)),
            ("03-mid", 1, "关系符号、集合与逻辑表", "Relations, Sets & Logic", (0.33, 0.0, 0.67, 0.72)),
            ("04-right", 1, "微积分、矩阵与级数汇总", "Calculus, Matrices & Series", (0.66, 0.0, 1.0, 0.78)),
        ],
    ),
    "papers/tmlr-style-file": (
        "main.pdf",
        [
            ("01-title", 1, "双盲评审标题、摘要与提交规范", "Double-Blind Title & Abstract"),
            ("02-headings", 2, "章节层级与排版指南", "Section Headings & Style Rules"),
            ("03-notation", 4, "机器学习统一数学符号表", "ML Math Notation Table"),
            ("04-refs", 7, "参考文献排版示例", "References Format"),
        ],
    ),
    "books/pmichaillat-latex-book": (
        "book.pdf",
        [
            ("01-cover", 1, "极简学术专著封面", "Minimalist Monograph Cover"),
            ("02-toc", 5, "专著目录结构", "Table of Contents"),
            ("03-part", 11, "部分过渡页（Part）", "Part Divider Page"),
            ("04-theorems", 25, "命题、公式编号与证明排版", "Proposition, Math & Proof"),
            ("05-body", 36, "长篇正文阅读密度与页边距", "Long-Form Body Typography"),
        ],
    ),
    "slides/saint-petersburg": (
        "example.pdf",
        [
            ("01-title", 1, "深红极简 16:9 标题页（无徽标）", "Crimson Minimalist Title Slide"),
            ("02-math", 5, "解析方法与公式推导页", "Analytic Method & Equations"),
            ("03-arma", 9, "三维 ARMA 模型说明页", "3-D ARMA Model Slide"),
            ("04-approach", 13, "研究方案对比页", "Approach Overview Slide"),
            ("05-qq", 16, "海洋波验证 QQ 矢量图页", "QQ Verification Plots Slide"),
        ],
    ),
    "diagrams/tikz-microbio": (
        "example.pdf",
        [
            ("01-gallery", 1, "微生物与实验器具矢量图库（完整图）", "Microbiology & Labware Vector Icons"),
            ("02-row1", 1, "细菌、DNA 与离心管图标特写", "Bacteria, DNA & Eppendorf Close-up", (0.0, 0.0, 1.0, 0.50)),
            ("03-row2", 1, "培养皿、试管与代谢网络图标特写", "Petri Dish, Tube & Pathway Close-up", (0.0, 0.48, 1.0, 1.0)),
        ],
    ),
    "posters/msp-poster": (
        "poster.pdf",
        [
            ("01-full", 1, "MSP 多主题学术海报完整版（无校徽）", "MSP Full Poster (Logo-Free)"),
            ("02-top", 1, "顶部标题栏与示例圆形图表区", "Header & Figure Grid", (0.0, 0.0, 1.0, 0.50)),
            ("03-bottom", 1, "分栏卡片与底部占位徽标栏", "Multi-Column Blocks & Placeholder Bar", (0.0, 0.48, 1.0, 1.0)),
        ],
    ),
    "papers/scipaper": (
        "example.pdf",
        [
            ("01-title", 1, "Communication 双栏标题、ORCID 与行号", "Communication Title, ORCID & Lines"),
            ("02-figure", 2, "跨双栏图表与正文排版", "Full-Width Figure & Body"),
            ("03-refs", 3, "结尾段落与参考文献列表", "Closing & Bibliography"),
        ],
    ),
    "homework-exams/math-solution-manual": (
        "Solution_Manual_Template.pdf",
        [
            ("01-cover", 1, "蓝色卡片风格习题解答册封面", "Blue-Card Solution Manual Cover"),
            ("02-preface", 2, "前言与章节引导页", "Preface & Overview"),
            ("03-usage", 6, "关键观察框与解题模块示范", "Observations & Usage Examples"),
            ("04-chapter", 11, "章节题目与分步解答排版", "Problem & Step-by-Step Solution"),
        ],
    ),
    "homework-exams/mathexam": (
        "sample.pdf",
        [
            ("01-page1", 1, "试卷首页、作答说明与留白框", "Exam Front Page & Answer Space"),
            ("02-page2", 2, "微积分综合题与评分排版", "Calculus Problems Layout"),
            ("03-page3", 3, "第三页试题与页码页眉", "Page 3 Questions & Header"),
        ],
    ),
    "homework-exams/written-exam": (
        "example/master.pdf",
        [
            ("01-preamble", 1, "考试说明页与时间分配提示", "Exam Preamble & Instructions"),
            ("02-q1", 2, "行内作答区与题型排版", "Inline Answer Space Layout"),
            ("03-q2", 3, "选择/判断与解答混合题页", "Mixed Question Types"),
            ("04-q4", 5, "后续大题分页与页眉结构", "Multi-Page Exam Layout"),
        ],
    ),
    "books/zhbook": (
        "main.pdf",
        [
            ("01-cover", 1, "中文学术书籍封面", "Chinese Book Cover"),
            ("02-preface", 3, "前言排版与中文行距", "Preface Typography"),
            ("03-lot", 7, "表格清单与引导点", "List of Tables"),
            ("04-theorem", 13, "定理、推论、证明与例题环境", "Theorems, Corollaries & Proofs"),
            ("05-table", 21, "三线表与表格章节排版", "Booktabs Table Chapter"),
        ],
    ),
    "thesis/infufrgs": (
        "infufrgs-example.pdf",
        [
            ("01-cover", 1, "UFRGS 学位论文封面（无校徽）", "UFRGS Thesis Cover (Logo-Free)"),
            ("02-cip", 2, "图书馆在版编目页（CIP）", "Cataloging-in-Publication Page"),
            ("03-toc", 7, "目录与图表示例清单", "Table of Contents & Figures List"),
            ("04-body", 11, "第一章正文与 ABNT2 引用格式", "Chapter 1 & ABNT2 Citations"),
            ("05-annex", 15, "附录页排版结构", "Annex Layout"),
        ],
    ),
    "slides/concrete-beamer": (
        "cbernoulli/demo-cbernoulli.pdf",
        [
            ("01-bernoulli-title", 1, "cBernoulli 几何景深标题页", "cBernoulli Title Slide"),
            ("02-bernoulli-body", 3, "cBernoulli 内容与目录结构", "cBernoulli Content Slide"),
            ("03-bernoulli-blocks", 12, "cBernoulli 模块与列表排版", "cBernoulli Blocks & Lists"),
            ("04-riemann-title", 1, "cRiemann 六边形蓝紫主题标题页", "cRiemann Title Slide"),
            ("05-riemann-body", 12, "cRiemann 内容页风格对比", "cRiemann Content Slide"),
        ],
    ),
    "slides/westlake-beamer": (
        "beamertheme-westlake-demo.pdf",
        [
            ("01-title", 1, "西湖蓝波纹标题页（无校徽）", "Westlake Wave Title Slide"),
            ("02-intro", 2, "进度条页眉与章节导航", "Progress Header & Navigation"),
            ("03-options", 4, "主题接口与参数说明页", "Theme Options Slide"),
            ("04-end", 6, "结尾与致谢页", "Closing Slide"),
        ],
    ),
    "slides/sustech-slides": (
        "main_template.pdf",
        [
            ("01-title", 1, "石板蓝圆角双语标题页（无校徽）", "Bilingual Slate-Blue Title Slide"),
            ("02-toc", 2, "汇报大纲页", "Presentation Outline"),
            ("03-section", 5, "暖橙强调色章节过渡页", "Section Divider Slide"),
            ("04-content", 9, "组会研究正文与模块排版", "Research Content Slide"),
        ],
    ),
    "diagrams/chemplants-tub": (
        "carnot-battery-complete.pdf",
        [
            ("01-carnot", 1, "卡诺电池（HP + TES + ORC）完整流程图", "Carnot Battery P&ID Flowsheet"),
            ("02-pvc", 1, "PVC 生产化工工艺流程", "PVC Production Process"),
            ("03-heatpump", 1, "热泵火用分析循环图", "Heat Pump Exergy Analysis"),
            ("04-district", 1, "区域供热管网系统图", "District Heating System"),
        ],
    ),
    "papers/adonis": (
        "docs.pdf",
        [
            ("01-cover", 1, "期刊杂志级衬线标题、斜体摘要与脚注单位", "Editorial Title, Abstract & Affiliation"),
            ("02-body", 2, "正文阅读网格与小标题", "Body Typography & Headings"),
            ("03-features", 4, "排版特性与代码示例", "Features & Code Listing"),
            ("04-close", 6, "尾页文档说明", "Documentation Closing"),
        ],
    ),
    "homework-exams/epsrc-grant": (
        "epsrc.pdf",
        [
            ("01-notes", 1, "高亮批注、TODO 清单与双文献库说明", "Notes, Todos & Dual Bibliography"),
            ("02-body", 2, "EPSRC 基金申请书正文页", "Grant Proposal Body Page"),
            ("03-fig", 4, "插图占位与节标题", "Figure Placeholder & Section"),
            ("04-end", 6, "末尾页与参考文献区", "Closing & References"),
        ],
    ),
    "resumes/altacv": (
        "sample.pdf",
        [
            ("01-page1", 1, "AltaCV 双栏现代简历首页（含技能标签与饼图）", "AltaCV 2-Column CV Page 1"),
            ("02-page2", 2, "发表论文分类列表与推荐人栏", "Publications & Referees Page 2"),
        ],
    ),
    "thesis/jaist-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "JAIST 英文硕士论文封面（无校徽）", "JAIST Master's Thesis Cover"),
            ("02-toc", 3, "目录与图表清单", "Table of Contents & Lists"),
            ("03-abbrev", 7, "缩略语表排版", "List of Abbreviations"),
            ("04-ch2", 11, "第二章相关工作正文", "Chapter 2 Background"),
            ("05-ack", 16, "致谢页结构", "Acknowledgments Page"),
        ],
    ),
    "thesis/hosei-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "法政大学双语封面（含振假名）", "Hosei Bilingual Cover w/ Furigana"),
            ("02-toc", 3, "目录结构", "Table of Contents"),
            ("03-ch3", 12, "章节正文与蓝色写作指引框", "Chapter & Writing Guidance Box"),
            ("04-conclusion", 18, "结论与未来工作页", "Conclusion & Future Work"),
        ],
    ),
    "homework-exams/msca-grant": (
        "example.pdf",
        [
            ("01-partb1", 1, "欧盟 MSCA 博士后基金 Part B-1 首页", "MSCA Part B-1 Front Page"),
            ("02-impact", 2, "Impact 与传播计划章节", "Impact & Dissemination Sections"),
            ("03-impl", 4, "实施工作包与风险管理页", "Implementation & Risk Management"),
        ],
    ),
    "homework-exams/nstc-proposal": (
        "example/proposal.pdf",
        [
            ("01-cm03", 1, "台湾国科会 CM03 研究计画表格", "Taiwan NSTC CM03 Form"),
        ],
    ),
    "papers/cs-techrep": (
        "cs-techrep-example-imrad-pdftex-bibtex.pdf",
        [
            ("01-page1", 1, "IMRaD 计算机技术报告首页与 CC-BY-4.0 页脚", "CS TechRep IMRaD Page 1"),
            ("02-page2", 2, "结论段落与参考文献排版", "Conclusion & References"),
        ],
    ),
    "papers/lapreprint": (
        "main.pdf",
        [
            ("01-page1", 1, "eLife/bioRxiv 风格左侧元数据栏与摘要", "Sidebar Metadata, Title & Abstract"),
            ("02-page2", 2, "全宽图表与双栏阅读体验", "Full-Width Float & Reading Flow"),
            ("03-methods", 5, "方法与结果行号审稿排版", "Methods, Results & Line Numbers"),
            ("04-refs", 8, "参考文献与致谢栏", "References & Acknowledgments"),
        ],
    ),
    "papers/jphilart": (
        "sample.pdf",
        [
            ("01-page1", 1, "Journal of Philosophy 首字下沉 Baskerville 首页", "Drop-Cap Baskerville Front Page"),
            ("02-page2", 2, "人文哲学正文与脚注规范", "Humanities Body & Footnotes"),
            ("03-page4", 4, "文献引用与结语排版", "Citations & Closing"),
        ],
    ),
    "notes/latex-year": (
        "year.pdf",
        [
            ("01-full", 1, "年度日历规划图（Year-at-a-Glance）", "Full Year-at-a-Glance Calendar"),
        ],
    ),
    "books/sleek-template": (
        "main.pdf",
        [
            ("01-cover", 1, "Libertine 极简双线标题封面", "Sleek Ruled Title Cover"),
            ("02-features", 4, "sleek 特性说明与代码块", "Features & Code Listings"),
            ("03-theorems", 9, "sleek-theorems 定理环境展示", "Theorem Environments"),
            ("04-listings", 11, "sleek-listings 代码样式与表格", "Listings & Styling"),
        ],
    ),
    "thesis/se2thesis": (
        "se2thesis-master-thesis-example.pdf",
        [
            ("01-cover", 1, "Passau SE2 硕士论文封面（无校徽）", "SE2 Master's Thesis Cover"),
            ("02-abstract", 5, "英德双语摘要页", "Bilingual EN/DE Abstract"),
            ("03-ch1", 11, "第一章正文版式", "Chapter 1 Typography"),
            ("04-ai-decl", 15, "AI 辅助工具使用声明表", "Use of AI-Based Tools Table"),
        ],
    ),
    "posters/xebaposter": (
        "poster.pdf",
        [
            ("01-full", 1, "XeBaposter 三栏多语言科研海报（完整页）", "XeBaposter Full 3-Column Poster"),
            ("02-top", 1, "标题、流程图与核心公式区", "Header, Flowchart & Formulas", (0.0, 0.0, 1.0, 0.45)),
            ("03-results", 1, "实验曲线、ROC 与参考文献区", "Results, ROC Plot & Refs", (0.0, 0.45, 1.0, 0.99)),
        ],
    ),
    "posters/usp-poster": (
        "poster.pdf",
        [
            ("01-full", 1, "巴西 USP 青绿金多栏海报（完整页，无校徽）", "USP Full Multi-Column Poster"),
            ("02-grid", 1, "等高四栏网格与双语示例区", "Equal-Height Grid & Pangrams", (0.0, 0.08, 1.0, 0.62)),
            ("03-bottom", 1, "非对称文献栏与三线表区", "Asymmetric Bib & Table", (0.0, 0.60, 1.0, 0.99)),
        ],
    ),
    "posters/smkwlab-poster": (
        "a0poster.pdf",
        [
            ("01-full", 1, "日本东京电机大学日文 A0 极简海报", "Japanese A0 TikZposter (Full)"),
            ("02-header", 1, "天蓝顶栏与双栏章节区", "Sky-Blue Header & Columns", (0.0, 0.0, 1.0, 0.25)),
        ],
    ),
    "homework-exams/xjtu-course-report": (
        "main.pdf",
        [
            ("01-cover", 1, "简约扁平风课程报告封面（占位徽标）", "Minimalist Course Report Cover"),
            ("02-body", 2, "正文排版结构", "Body Layout"),
            ("03-page3", 3, "代码与图表展示页", "Code & Figure Section"),
            ("04-page4", 4, "总结与参考文献页", "Conclusion & References"),
        ],
    ),
    "resumes/bilingual-ats-resume": (
        "main.pdf",
        [
            ("01-cn", 1, "中英双语 ATS 友好单页简历", "Bilingual CN/EN ATS Resume"),
        ],
    ),
    "papers/curling-symposium-jp": (
        "main.pdf",
        [
            ("01-page1", 1, "日文双栏学会论文首页（LuaLaTeX）", "Japanese 2-Column Paper Page 1"),
            ("02-page2", 2, "公式、参考文献与致谢页", "Math, References & Closing"),
        ],
    ),
    "thesis/cuni-better-thesis": (
        "thesis.pdf",
        [
            ("01-cover", 1, "查理大学 MFF 学士论文封面（无校徽占位）", "Charles Univ Thesis Cover"),
            ("02-decl", 3, "独立完成声明页", "Declaration Page"),
            ("03-toc", 9, "目录结构", "Table of Contents"),
            ("04-ch1", 13, "第一章理论背景与撰写指引", "Chapter 1 Writing Guidance"),
        ],
    ),
    "thesis/tudothesis": (
        "thesis.pdf",
        [
            ("01-cover", 2, "TU Dortmund 学士论文封面（无校徽）", "TU Dortmund Thesis Cover"),
            ("02-abstract", 4, "德语摘要页", "German Abstract"),
            ("03-toc", 5, "目录层次", "Table of Contents"),
            ("04-figs", 14, "图表规范章节页", "Figures & Tables Guide"),
        ],
    ),
    "slides/abntex2-slides": (
        "abntex2-modelo-slides.pdf",
        [
            ("01-title", 1, "巴西 abnTeX2 官方 Beamer 标题页", "abnTeX2 Official Title Slide"),
            ("02-intro", 3, "ABNT 规范引言页", "ABNT Introduction Slide"),
            ("03-brand", 8, "示例图版式页", "Sample Graphic Slide"),
            ("04-refs", 12, "ABNT2 标准参考文献页", "ABNT2 Bibliography Slide"),
        ],
    ),
    "posters/inria-poster": (
        "inria-poster.pdf",
        [
            ("01-full", 1, "Inria Chile 彩虹渐变纯矢量学术海报（完整页）", "Inria Chile Full Vector Poster"),
            ("02-left", 1, "左栏公式、柱面网格与循环流程图", "Left Column Math & TikZ Diagrams", (0.0, 0.14, 0.50, 0.99)),
            ("03-right", 1, "右栏 takeaway/callout 框与玫瑰图", "Right Column Callouts & Rose Plots", (0.49, 0.14, 1.0, 0.99)),
        ],
    ),
    "slides/beamer-academic": (
        "defense.pdf",
        [
            ("01-title", 1, "深蓝极简论文汇报标题页（Transformer）", "Academic Defense Title Slide"),
            ("02-attention", 5, "注意力机制背景与核心公式推导", "Attention Background & Math"),
            ("03-multihead", 12, "双栏文字与纯 TikZ 多头注意力结构图", "Two-Col Multi-Head Attention Diagram"),
        ],
    ),
    "papers/algorithmlite": (
        "algorithmlite.pdf",
        [
            ("01-intro", 1, "轻量算法浮动体与欧几里得算法示例", "Algorithm Float & Euclid Example"),
            ("02-macros", 2, "宏定义与浮动体兼容性说明", "Macro Reference & Compatibility"),
            ("03-tagging", 3, "无障碍 Tagged PDF 章节说明", "Tagged PDF Support Page"),
        ],
    ),
    "notes/matsukawa-report": (
        "main.pdf",
        [
            ("01-cover", 1, "日本研究室双线简约报告封面", "Japanese Lab Report Cover"),
            ("02-body", 2, "正文与章节排版", "Body & Section Typography"),
            ("03-figs", 4, "插图与图表引用示范", "Figures & Cross-References"),
            ("04-refs", 6, "参考文献与结尾排版", "Bibliography & Closing"),
        ],
    ),
    "thesis/unitn-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "特伦托大学学位论文封面（占位徽标）", "University of Trento Thesis Cover"),
            ("02-ch1", 3, "摘要与目录结构", "Abstract & Contents"),
            ("03-body", 6, "章节示例排版", "Sample Chapter Layout"),
        ],
    ),
    "books/acm-templates": (
        "main.pdf",
        [
            ("01-cover", 1, "纯 TikZ 有向图封面", "TikZ Directed Graph Cover"),
            ("02-toc", 3, "全书章节目录（12 章）", "Table of Contents (12 Chapters)"),
            ("03-binary-search", 21, "算法说明与代码高亮排版", "Algorithm Notes & Code Listings"),
            ("04-data-struct", 81, "高级数据结构代码页", "Data Structures Code Page"),
        ],
    ),
    "books/reledmac-critical-edition": (
        "1-criticalnotes.pdf",
        [
            ("01-critical-apparatus", 1, "四层校勘记（A/B/C/D 系列）", "Four-Tier Critical Apparatus"),
            ("02-parallel-cols", 1, "reledpar 双栏对勘排版", "Parallel Columns (reledpar)"),
            ("03-parallel-pages", 2, "reledpar 对页平行文本", "Facing-Page Parallel Text"),
        ],
    ),
    "posters/aig-poster": (
        "aigposter.pdf",
        [
            ("01-full", 1, "A1 纵向学术海报全景（无徽标）", "A1 Portrait Poster Overview"),
        ],
    ),
    "homework-exams/exam-randomizechoices": (
        "exam-randomizechoices.pdf",
        [
            ("01-questions", 1, "随机选项与复选框题型", "Randomized MCQ & Checkbox Layouts"),
            ("02-keytable", 10, "自动生成答案表与换行密钥列表", "Auto Answer Key Table & Wrapped List"),
        ],
    ),
    "papers/template-articulo": (
        "main.pdf",
        [
            ("01-page1", 1, "西语双栏论文首页与图文环绕", "Spanish Two-Column First Page"),
            ("02-page2", 2, "多行公式与栏内插图", "Multi-Line Equations & Inline Figure"),
            ("03-page3", 3, "参考文献与附录排版", "References & Appendix"),
        ],
    ),
    "notes/uol-physics-report": (
        "main.pdf",
        [
            ("01-cover", 1, "德语物理实验封面（导师/组员）", "German Physics Lab Cover"),
            ("02-toc", 2, "自动目录页", "Table of Contents"),
            ("03-body", 3, "公式框、RC 电路图与不确定度表", "Formula Box, Circuit & Uncertainty Table"),
        ],
    ),
    "diagrams/janosh-diagrams": (
        "assets/2d-convolution/2d-convolution.pdf",
        [
            ("01-conv", 1, "二维卷积操作示意图", "2D Convolution Schematic"),
            ("02-bose-einstein", 1, "玻色-爱因斯坦分布 3D 曲面", "Bose-Einstein 3D Distribution"),
            ("03-feynman-loop", 1, "费曼单圈图与微分方程", "Feynman Loop Diagram"),
            ("04-kohn-sham", 1, "Kohn-Sham 自洽循环流程图", "Kohn-Sham SCF Cycle"),
        ],
    ),
    "diagrams/opentikz": (
        "examples/flash-attention/figure.pdf",
        [
            ("01-flash-attention", 1, "FlashAttention 显存层级与性能图", "FlashAttention Architecture"),
            ("02-lora", 1, "LoRA 低秩微调矩阵示意图", "LoRA Low-Rank Adaptation"),
            ("03-gan", 1, "生成对抗网络 GAN 结构图", "GAN Architecture"),
            ("04-encoder-decoder", 1, "编码器-解码器通用框架", "Encoder-Decoder Template"),
            ("05-resnet-block", 1, "ResNet 残差跳跃连接模块", "ResNet Residual Block"),
        ],
    ),
    "diagrams/tikz-physics": (
        "Xbb_2prong_ISR_recoil/Xbb_2prong_ISR_recoil.pdf",
        [
            ("01-2prong", 1, "双叉 X->bb 反冲喷注费曼图", "Xbb 2-Prong ISR Recoil"),
            ("02-isr", 1, "初态辐射 ISR 费曼图", "Xbb ISR Diagram"),
        ],
    ),
    "diagrams/latex-blochsphere": (
        "example.pdf",
        [
            ("01-blochsphere", 1, "三维量子布洛赫球与态演化轨迹", "3D Quantum Bloch Sphere"),
        ],
    ),
    "diagrams/tikz-dimline": (
        "main.pdf",
        [
            ("01-bracket", 1, "L 型机械零件工程尺寸标注图", "L-Bracket CAD Dimensioning"),
        ],
    ),
    "posters/aau-poster": (
        "aauposter.pdf",
        [
            ("01-full", 1, "奥尔堡大学深蓝 A0 学术海报（无徽标）", "Aalborg Univ. A0 Poster (Logo-Free)"),
        ],
    ),
    "slides/beamer-lncc": (
        "presentation.pdf",
        [
            ("01-title", 1, "LNCC 钴蓝标题页（占位徽标）", "LNCC Cobalt Title Slide"),
            ("02-section", 3, "分节编号过渡页", "Section Divider Slide"),
            ("03-theorem", 6, "定理框与要点演示页", "Theorem & Bullet Layout"),
        ],
    ),
    "notes/jp-lab-report": (
        "template/main.pdf",
        [
            ("01-page1", 1, "日语理工实验报告首页与表格", "Japanese STEM Lab Report Page 1"),
            ("02-page2", 2, "结论与参考文献页", "Conclusion & References"),
        ],
    ),
    "notes/fsphys-protokoll": (
        "main.pdf",
        [
            ("01-cover", 1, "德语物理实验批改封面页（占位徽标）", "German Physics Lab Grading Cover"),
            ("02-body", 3, "实验报告正文结构", "Lab Report Body Layout"),
        ],
    ),
    "notes/modernclassnotes": (
        "examples/01-complete-course-notes.pdf",
        [
            ("01-cover", 1, "课程讲义封面与自动目录", "Course Notes Cover & TOC"),
            ("02-lecture1", 2, "定理/定义/示例/警示彩色模块", "Theorem/Example/Warning Callouts"),
            ("03-lecture2", 3, "代码高亮、提示框与习题解答", "Code Block, Pro Tip & Exercise"),
        ],
    ),
    "slides/kaist-beamer": (
        "Daejeon-example.pdf",
        [
            ("01-title", 1, "KAIST 深蓝标题页（无徽标）", "KAIST Navy Title Slide (Logo-Free)"),
            ("02-hangul", 5, "韩英混排与数学公式页", "Korean Hangul & Math Slide"),
            ("03-content", 2, "演示目录与内容布局", "Contents & Slide Structure"),
        ],
    ),
    "thesis/stellenbosch-ee-report": (
        "stellenbosch_ee_report.pdf",
        [
            ("01-cover", 1, "南非斯泰伦博斯大学论文封面", "Stellenbosch Thesis Cover"),
            ("02-declaration", 2, "南非语/英语双语学术诚信声明", "Bilingual Afrikaans/EN Declaration"),
            ("03-body", 10, "矢量神经网络图与贡献摘要框", "Vector Diagram & Contributions Box"),
        ],
    ),
    "resumes/pmichaillat-latex-cv": (
        "cv.pdf",
        [
            ("01-cv-p1", 1, "多页学术简历首页（经典排版）", "Multi-Page Academic CV Page 1"),
            ("02-cv-p2", 2, "出版物与学术服务列表页", "Publications & Service Page"),
            ("03-onepage", 1, "极简单页学术简历版（onepage.tex）", "One-Page Academic CV Variant"),
        ],
    ),
    "papers/review-reply": (
        "reply_letter.pdf",
        [
            ("01-reply", 1, "逐点审稿回复与待办警示条", "Point-by-Point Reply & Todo Bar"),
        ],
    ),
    "slides/stanford-beamer": (
        "example_slides.pdf",
        [
            ("01-title", 1, "斯坦福深红标题页（无徽标版）", "Stanford Cardinal Title Slide"),
            ("02-goals", 2, "要点与脚注引用布局", "Bullets & Footnote Citations"),
            ("03-box", 3, "自定义高亮示例框", "Custom Example Box"),
        ],
    ),
    "slides/unsw-beamer": (
        "slides.pdf",
        [
            ("01-title", 1, "UNSW 明黄徽标块标题页（占位框）", "UNSW Yellow Block Title Slide"),
            ("02-blocks", 3, "深灰/海军蓝/绯红三色信息块", "Standard, Example & Alert Blocks"),
            ("03-outline", 2, "演示目录布局", "Outline Slide"),
        ],
    ),
    "slides/usyd-beamer": (
        "main.pdf",
        [
            ("01-title", 1, "USYD 赭红/炭灰对半分割封面", "USYD Split Ochre/Charcoal Title"),
            ("02-body", 3, "公式框与简洁要点页", "Equation Block & Bullet Slide"),
            ("03-cols", 4, "双栏方法对比页", "Two-Column Comparison Slide"),
        ],
    ),
    "books/dnd-5e-book": (
        "example.pdf",
        [
            ("01-cover", 1, "复古羊皮纸风格封面", "Parchment Rulebook Cover"),
            ("02-toc", 2, "双栏古典目录与页脚卷轴", "Two-Column TOC & Footer Scroll"),
            ("03-chapter1", 4, "首字下沉与双栏章节排版", "Drop-Cap & Two-Column Chapter"),
        ],
    ),
    "books/mattynaz-notes": (
        "examples/example.pdf",
        [
            ("01-page1", 1, "课程讲义扉页、目录与边栏信息", "Lecture Notes Cover, TOC & Margin Meta"),
            ("02-page2", 2, "边注图示、定理框与侧栏注释", "Margin Figure, Theorem Box & Sidenotes"),
            ("03-page3", 3, "正文章节持续排版", "Continued Chapter Layout"),
        ],
    ),
    "resumes/moderncv": (
        "template.pdf",
        [
            ("01-cv-p1", 1, "经典蓝色横条简历首页", "Classic Blue Bar CV Page 1"),
            ("02-cv-p2", 2, "项目/论文与技能续页", "Publications & Skills Page 2"),
        ],
    ),
    "resumes/limecv": (
        "examples/mwe-latex.pdf",
        [
            ("01-cv-p1", 1, "清新青绿侧边栏简历首页", "Sage-Green Sidebar CV Page 1"),
            ("02-cv-p2", 2, "技能与扩展履历页", "Extended Experience Page 2"),
        ],
    ),
    "slides/bilkent-beamer": (
        "main.pdf",
        [
            ("01-title", 1, "比尔肯特大学绯红蓝字标题页", "Bilkent Crimson Title Slide"),
            ("02-outline", 2, "演示目录页", "Outline Slide"),
            ("03-blocks", 6, "公式与内容块展示页", "Equation & Content Blocks"),
        ],
    ),
    "slides/hkust-beamer": (
        "basicUSTBeamer.pdf",
        [
            ("01-title", 1, "HKUST 简洁标题页（占位徽标）", "HKUST Title Slide (Placeholder)"),
            ("02-body", 2, "深蓝/金色底栏正文页", "Navy/Gold Footer Content Slide"),
        ],
    ),
    "posters/uo-poster": (
        "uo_poster_template.pdf",
        [
            ("01-full", 1, "俄勒冈大学森绿三栏 A0 海报", "Oregon Forest-Green A0 Poster"),
        ],
    ),
    "thesis/ntu-sg-thesis": (
        "mythesis.pdf",
        [
            ("01-cover", 1, "新加坡南大论文封面（无校徽占位）", "NTU Singapore Thesis Cover (Placeholder)"),
            ("02-toc", 15, "目录层次与编号", "Table of Contents"),
            ("03-figure", 24, "插图与正文章节", "Figure & Chapter Layout"),
            ("04-theorem", 27, "文献引用、引理与定理环境", "Citations, Lemma & Theorem"),
        ],
    ),
    "thesis/nus-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "新加坡国大论文封面", "NUS Thesis Cover Page"),
            ("02-toc", 6, "目录结构", "Table of Contents"),
            ("03-figure", 13, "正文图文与公式示例", "Figure & Equations Layout"),
            ("04-algorithm", 21, "algorithm2e 伪代码框", "Algorithm2e Pseudocode Box"),
        ],
    ),
    "thesis/iitd-thesis": (
        "thesis.pdf",
        [
            ("01-cover", 1, "印度理工德里分校封面（无校徽占位）", "IIT Delhi Cover Page (Placeholder)"),
            ("02-toc", 5, "目录层次", "Table of Contents"),
            ("03-fig-table", 11, "双图与表格排版", "Figures & Table Layout"),
        ],
    ),
    "posters/oist-poster": (
        "Poster_Template.pdf",
        [
            ("01-full", 1, "日本 OIST 绯红四栏横版 A0 海报", "OIST Crimson 4-Col A0 Poster"),
        ],
    ),
    "notes/lecture-note-subfiles": (
        "main.pdf",
        [
            ("01-cover", 1, "物理课程讲义封面", "Physics Lecture Notes Cover"),
            ("02-plot3d", 3, "subfiles 分节与 3D pgfplots 曲面图", "Subfiles Section & 3D pgfplots"),
        ],
    ),
    "books/subook": (
        "subook.pdf",
        [
            ("01-cover", 1, "SuBook 简洁书名扉页", "SuBook Title Page"),
            ("02-chapter1", 9, "牛津出版社风格绯红章徽", "Oxford-Style Crimson Chapter Opener"),
            ("03-fullpage", 11, "边注图与通栏衍射光路示例", "Margin Figure & Fullpage Diagram"),
            ("04-margin", 14, "1.5 栏边注与旁注排版", "1.5-Column Sidenotes & Marginnotes"),
            ("05-part2-ch4", 20, "分部变色紫红章头与本章导读", "Part-Shifted Violet Chapter & Minitoc"),
            ("06-theorem", 24, "琥珀定理框与绿边备注框", "Amber Theorem & Green Remark Boxes"),
        ],
    ),
    "thesis/naist-thesis": (
        "thesis.pdf",
        [
            ("01-cover", 1, "日本 NAIST 学位论文封面", "NAIST Thesis Cover Page"),
            ("02-committee", 2, "答辩委员会与学位页", "Committee & Degree Page"),
            ("03-toc", 4, "目录层次", "Table of Contents"),
            ("04-chapter1", 6, "KOMA-Script 正文章节排版", "KOMA-Script Chapter Typography"),
        ],
    ),
    "thesis/ummto-thesis": (
        "main.pdf",
        [
            ("01-cover", 1, "阿尔及利亚 UMMTO 法语硕士论文封面", "UMMTO Algeria French Memoire Cover"),
            ("02-toc", 7, "法语目录页（Table des matieres）", "French Table of Contents"),
            ("03-chapter1", 18, "法语章节与已解析文献引用", "Chapter Opener & Resolved Citations"),
            ("04-table", 21, "多行表头数据表格与正文", "Structured Data Table & Body"),
        ],
    ),
    "papers/rebuttal-starter": (
        "rebuttal_starter.pdf",
        [
            ("01-summary", 1, "15 秒编辑汇总三线表与审稿意见框", "Editor Summary Table & Comment Boxes"),
            ("02-reviewer2", 2, "砖红修订对照与审稿人 2 回复", "Brick-Red Diff & Reviewer 2 Reply"),
        ],
    ),
    "diagrams/tikz-cd": (
        "tikz-cd-doc.pdf",
        [
            ("01-arrows", 3, "拉回/推出交换图与箭头样式表", "Pullback/Pushout & Arrow Tips"),
            ("02-bundle", 11, "三维纤维丛立方体与交叉线留白", "3D Fiber Bundle Cube & Crossing Over"),
        ],
    ),
    "notes/research-logbook": (
        "logbook.pdf",
        [
            ("01-cover", 1, "实验日志封面、提示框与占位图", "Logbook Cover, Tip Box & Placeholder"),
            ("02-diagrams", 5, "内置 TikZ 神经网络结构图", "Built-in TikZ Neural Network Diagram"),
        ],
    ),
    "posters/ucla-poster": (
        "example.pdf",
        [
            ("01-full", 1, "UCLA 晴空蓝白卡片 A0 横版海报", "UCLA Sky-Blue White-Card Poster"),
        ],
    ),
    "slides/epfl-beamer": (
        "main.pdf",
        [
            ("01-cover", 1, "瑞士 EPFL 非对称红灰现代封面（无校徽占位）", "EPFL Asymmetric Red/Charcoal Cover (Logo-Free)"),
            ("02-table", 11, "booktabs 收敛率三线表页", "booktabs Convergence Rate Table Slide"),
        ],
    ),
    "homework-exams/erc-grant": (
        "part-B1/erc-B1.pdf",
        [
            ("01-b1-cover", 1, "欧盟 ERC Part B1 申请书封面", "ERC Grant Part B1 Cover"),
            ("02-b2-budget", 2, "Part B2 自动汇总预算表（spreadtab）", "Part B2 Auto-Sum Budget (spreadtab)"),
        ],
    ),
    "homework-exams/exam-template": (
        "main.pdf",
        [
            ("01-cover", 1, "考试封面、诚信声明与考场说明", "Exam Cover, Honor Code & Instructions"),
            ("02-question", 3, "带作答框试题页", "Boxed Question & Workspace Page"),
        ],
    ),
    "diagrams/tikz-optics": (
        "doc/tikz-optics.en.pdf",
        [
            ("01-setup", 4, "HeNe 激光分光与色散光路示例", "HeNe Interferometer & Dispersion Setups"),
            ("02-lenses", 8, "偏振片、狭缝与透镜焦距光路图", "Polarizers, Slits & Lenses"),
            ("03-mirror", 13, "平面镜装饰与锚点定位图", "Mirror Decoration & Anchors"),
        ],
    ),
    "books/easybook": (
        "easybook.pdf",
        [
            ("01-cover", 1, "EASYBOOK 使用手册封面与双栏目录", "EASYBOOK Manual Cover & 2-Col TOC"),
            ("02-theorem", 10, "参考文献接口与定理模块示例", "Bibliography & Theorem Module Docs"),
        ],
    ),
    "resumes/azhar-resume": (
        "main.pdf",
        [
            ("01-full", 1, "现代双栏胶囊技能标签单页简历", "Modern 2-Col Pill-Badge Resume"),
        ],
    ),
    "resumes/europasscv2025": (
        "europasscv2025_en.pdf",
        [
            ("01-page1", 1, "欧盟 Europass 2025 简历与 CEFR 语言表", "Europass 2025 CV & CEFR Grid"),
        ],
    ),
    "slides/spectrum-beamer": (
        "example/beamertheme-spectrum-example.pdf",
        [
            ("01-cover", 1, "光谱渐变封面与深靛底条", "Spectrum Rainbow Gradient Cover"),
            ("02-frame", 3, "常规内容页与极简页脚", "Content Frame & Minimal Footer"),
            ("03-standout", 4, "强调过渡帧（Standout）", "Standout Frame"),
        ],
    ),
    "books/latex-textbook": (
        "book.pdf",
        [
            ("01-toc", 2, "教材目录层次", "Textbook Table of Contents"),
            ("02-chapter", 7, "灰带大号章标题与解答框", "Chapter Opener & Solution Callout"),
            ("03-exercise", 11, "习题与公式推导解答", "Exercises & Worked Solutions"),
        ],
    ),
    "notes/oist-lab-report": (
        "lab_rotation_report.pdf",
        [
            ("01-page1", 1, "日本 OIST 轮转实验报告正文框架", "OIST Lab Rotation Report Layout"),
        ],
    ),
    "notes/profaw-lab-report": (
        "laborbericht.pdf",
        [
            ("01-cover", 1, "德语实验报告封面与评阅表", "German Lab Report Cover & Grading Form"),
            ("02-toc", 2, "自动目录与代码清单", "TOC & Listings Index"),
            ("03-code", 5, "代码列表与正文排版", "Code Listing & Body"),
        ],
    ),
    "papers/springer-nature": (
        "sn-article.pdf",
        [
            ("01-title", 1, "Springer Nature 期刊封面与摘要（已脱敏）", "Springer Nature Title & Abstract (Sanitized)"),
            ("02-algo", 10, "算法框与交叉引用示例", "Algorithm Block & Cross-References"),
        ],
    ),
    "homework-exams/karrlab-grant": (
        "examples/aro.pdf",
        [
            ("01-aro-cover", 1, "美国 ARO 白皮书基金封面", "US ARO Grant White Paper Cover"),
            ("02-aro-body", 2, "技术方案与文献章结构", "Technical Proposal & Bibliography"),
        ],
    ),
    "slides/shibui-beamer": (
        "main.pdf",
        [
            ("01-cover", 1, "Shibui 宣纸暗红封面", "Shibui Minimalist Title Slide"),
            ("02-twri", 11, "穿墙雷达 TikZ 场景与分栏", "TWRI TikZ Scene & Bullets"),
            ("03-lcrpca", 59, "深度展开 LCRPCA 架构图", "Unrolled LCRPCA Architecture Diagram"),
            ("04-contact", 84, "致谢与参考文献（已脱敏）", "Conclusion & References (Sanitized)"),
        ],
    ),
    "papers/elsarticle": (
        "elsarticle-demo.pdf",
        [
            ("01-demo", 1, "Elsevier 5p 双栏期刊排版示例", "Elsevier 5p Two-Column Journal Layout"),
        ],
    ),
    "posters/cta-poster": (
        "example.pdf",
        [
            ("01-poster", 1, "CTA 天文台 A0 学术海报", "CTA Observatory A0 Conference Poster"),
        ],
    ),
    "books/recipebook": (
        "main.pdf",
        [
            ("01-cover", 1, "食谱书封面排版", "Recipe Book Title Page"),
            ("02-toc", 2, "极简目录页", "Minimalist Table of Contents"),
            ("03-recipe", 3, "双栏配料与步骤卡片页", "Two-Column Recipe Layout"),
        ],
    ),
    "diagrams/tikz-sankey": (
        "example.pdf",
        [
            ("01-flows", 1, "多级桑基图与比例流量图", "Multi-Level Sankey & Share Flow"),
            ("02-alluvial", 2, "冲积图、渐变预算与管线流图", "Alluvial, Gradient Budget & Pipeline Flows"),
        ],
    ),
    "posters/uioposter": (
        "portrait.pdf",
        [
            ("01-poster", 1, "奥斯陆大学竖版 A0 学术海报", "UiO Portrait A0 Academic Poster"),
        ],
    ),
    "notes/labbook": (
        "labbook-demo.pdf",
        [
            ("01-cover", 1, "实验记录本封面", "Lab Notebook Cover"),
            ("02-entry", 5, "光谱标定实验记录与数据表", "Spectrometer Calibration Log & Table"),
        ],
    ),
    "thesis/pgcomp-ufba": (
        "template-phd.pdf",
        [
            ("01-jacket", 1, "印刷级环绕式论文封皮与书脊", "Print-Ready Wraparound Thesis Jacket"),
            ("02-title", 3, "巴西 UFBA 论文内封页", "UFBA Thesis Title Page"),
            ("03-resumo", 15, "ABNT2 葡语摘要页", "ABNT2 Portuguese Abstract (Resumo)"),
        ],
    ),
    "papers/phd-proposal": (
        "phd_proposal_example.pdf",
        [
            ("01-cover", 1, "博士开题研究计划书首页与摘要", "PhD Research Proposal Cover & Abstract"),
            ("02-body", 2, "正文章节与文献示例", "Proposal Body & References"),
        ],
    ),
    "slides/novabeamer": (
        "novabeamer-example.pdf",
        [
            ("01-cover", 1, "NovaBeamer 深红卡片封面", "NovaBeamer Crimson Card Title Slide"),
            ("02-math", 5, "公式与彩色提示块排版", "Formulas & Highlighted Blocks"),
            ("03-table", 11, "三线表与简洁页脚样式", "Booktabs Table & Minimalist Footer"),
        ],
    ),
    "books/sidenotesplus": (
        "tests-sidenoteplus.pdf",
        [
            ("01-notes", 1, "宽边注、边引文与警告批注排版", "Margin Notes, Side Citations & Alerts"),
            ("02-figures", 2, "双面镜像边栏图与跨版面大图", "Twoside Margin & Full-Width Figures"),
        ],
    ),
    "resumes/open-cv": (
        "cv.pdf",
        [
            ("01-page1", 1, "Open CV 深蓝时间轴与技能标签页", "Open CV Navy Timeline & Skill Pills"),
            ("02-page2", 2, "项目与扩展经历页", "Projects & Extended Experience Page"),
        ],
    ),
    "resumes/full-width-cv": (
        "cv-template.pdf",
        [
            ("01-page1", 1, "Palatino 满宽青蓝学术简历首页", "Full-Width Palatino Academic CV Page 1"),
            ("02-page2", 2, "技能与推荐人续页", "Skills & References Page 2"),
        ],
    ),
    "thesis/dccuchile-tesis": (
        "main.pdf",
        [
            ("01-cover", 1, "智利大学西语学位论文封面", "U. de Chile Spanish Thesis Cover"),
            ("02-toc", 5, "自动目录页", "Table of Contents"),
            ("03-chapter", 8, "第 1 章西语正文排版", "Chapter 1 Spanish Body Layout"),
        ],
    ),
    "homework-exams/bracu-exam": (
        "bracu_exam_template.pdf",
        [
            ("01-part-a", 1, "BRACU 试卷卷头与选择题", "BRACU Exam Header & MCQs"),
            ("02-part-b", 2, "横线/方框/虚线多种答题区", "Ruled, Boxed & Dotted Answer Spaces"),
        ],
    ),
    "notes/chitshit": (
        "meta_cheatsheet.pdf",
        [
            ("01-sheet", 1, "A4 横版 7 栏彩色语义速查卡", "7-Column Landscape Semantic Cheatsheet"),
        ],
    ),
}

# Optional per-module PDF overrides relative to template dir (used for multi-diagram collections)
MODULE_PDFS = {
    "diagrams/plotneuralnet": {
        "01-unet": "examples/Unet/Unet.pdf",
        "02-unet-ushape": "examples/Unet_Ushape/Unet_ushape.pdf",
        "03-vgg16": "examples/VGG16/vgg16.pdf",
        "04-hed": "examples/HED/HED.pdf",
        "05-fcn32": "examples/fcn32s/fcn32.pdf",
        "06-softmax": "examples/SoftmaxLoss/SoftmaxLoss.pdf",
    },
    "diagrams/petarv-tikz": {
        "01-dgi": "Deep Graph Infomax/deep_graph_infomax.pdf",
        "02-cyclegan": "CycleGAN/cyclegan.pdf",
        "03-bilstm": "Bidirectional long short-term memory/bidirectional_long_short-term_memory.pdf",
        "04-conv2d": "2D Convolution/2d_convolution.pdf",
        "05-cae": "Convolutional autoencoder/convolutional_autoencoder.pdf",
        "06-a3c": "A3C neural network/a3c_neural_network.pdf",
    },
    "homework-exams/erc-grant": {
        "01-b1-cover": "part-B1/erc-B1.pdf",
        "02-b2-budget": "part-B2/erc-B2.pdf",
    },
    "diagrams/circuitikz-examples": {
        "01-phaseshiftosc": "phaseshiftosc.pdf",
        "02-amplifier": "amplifier.pdf",
        "03-bandpass": "bandpass.pdf",
        "04-comparator": "comparator.pdf",
        "05-lpf": "lpf.pdf",
    },
    "slides/concrete-beamer": {
        "04-riemann-title": "criemann/demo-criemann.pdf",
        "05-riemann-body": "criemann/demo-criemann.pdf",
    },
    "diagrams/chemplants-tub": {
        "01-carnot": "carnot-battery-complete.pdf",
        "02-pvc": "example-01-pvc-production.pdf",
        "03-heatpump": "example-04-heat-pump-exergy-analysis.pdf",
        "04-district": "district-heating.pdf",
    },
    "books/reledmac-critical-edition": {
        "01-critical-apparatus": "1-criticalnotes.pdf",
        "02-parallel-cols": "3-reledpar_mwe.pdf",
        "03-parallel-pages": "3-reledpar_mwe.pdf",
    },
    "diagrams/janosh-diagrams": {
        "01-conv": "assets/2d-convolution/2d-convolution.pdf",
        "02-bose-einstein": "assets/bose-einstein-distribution-3d/bose-einstein-distribution-3d.pdf",
        "03-feynman-loop": "assets/feynman-diagram-loop/feynman-diagram-loop.pdf",
        "04-kohn-sham": "assets/kohn-sham-cycle/kohn-sham-cycle.pdf",
    },
    "diagrams/opentikz": {
        "01-flash-attention": "examples/flash-attention/figure.pdf",
        "02-lora": "examples/lora/figure.pdf",
        "03-gan": "examples/gan/figure.pdf",
        "04-encoder-decoder": "templates/encoder-decoder/template.pdf",
        "05-resnet-block": "templates/resnet-block/template.pdf",
    },
    "diagrams/tikz-physics": {
        "01-2prong": "Xbb_2prong_ISR_recoil/Xbb_2prong_ISR_recoil.pdf",
        "02-isr": "Xbb_ISR/Xbb_ISR.pdf",
    },
    "resumes/pmichaillat-latex-cv": {
        "01-cv-p1": "cv.pdf",
        "02-cv-p2": "cv.pdf",
        "03-onepage": "onepage.pdf",
    },
}

def render_page_to_img(doc, page_1idx, target_w=1100, crop_norm=None):
    page = doc[page_1idx - 1]
    rect = page.rect
    clip = None
    if crop_norm is not None:
        x0, y0, x1, y1 = crop_norm
        clip = fitz.Rect(
            rect.x0 + rect.width * x0,
            rect.y0 + rect.height * y0,
            rect.x0 + rect.width * x1,
            rect.y0 + rect.height * y1,
        )
        src_w = clip.width
    else:
        src_w = rect.width
    scale = min(max(target_w / src_w, 0.35), 3.0)
    pix = page.get_pixmap(matrix=fitz.Matrix(scale, scale), clip=clip, alpha=False)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    return img

def main():
    parser = argparse.ArgumentParser(description="Render template preview PNG/WebP screenshots.")
    parser.add_argument("--only", action="append", help="Render only specified template ID(s) and merge into manifest.")
    parser.add_argument("--pdf-override", action="append", help="Override PDF path as id=abs_or_rel_path (e.g. from build/ dir).")
    args = parser.parse_args()

    out_path = os.path.join(BASE, "catalog", "previews_manifest.json")
    if args.only and os.path.exists(out_path):
        manifest = json.load(open(out_path, encoding="utf-8"))
    else:
        manifest = {}

    overrides = {}
    for ov in (args.pdf_override or []):
        k, v = ov.split("=", 1)
        overrides[k] = v

    targets = [k for k in SPECS if k in args.only] if args.only else list(SPECS.keys())
    if args.only:
        missing = set(args.only) - set(SPECS.keys())
        if missing:
            raise SystemExit(f"Unknown template ID(s): {sorted(missing)}")

    for key in targets:
        pdf_rel, modules = SPECS[key]
        base_override = overrides.get(key)
        mod_map = MODULE_PDFS.get(key, {})
        prev_dir = os.path.join(BASE, key, "previews")
        os.makedirs(prev_dir, exist_ok=True)
        web_id = key.replace("/", "--")
        web_dir = os.path.join(DOCS_PREV, web_id)
        os.makedirs(web_dir, exist_ok=True)

        default_pdf = base_override if (base_override and os.path.isfile(base_override)) else os.path.join(BASE, key, pdf_rel)
        if mod_map and base_override and os.path.isdir(base_override):
            default_pdf = os.path.join(base_override, pdf_rel)

        doc_cache = {}
        def get_doc(p):
            if p not in doc_cache:
                doc_cache[p] = fitz.open(p)
            return doc_cache[p]

        total_pages = len(get_doc(default_pdf))
        items = []
        for mod in modules:
            if len(mod) == 4:
                stem, pnum, label_zh, label_en = mod
                crop = None
            else:
                stem, pnum, label_zh, label_en, crop = mod
            if stem in mod_map:
                if base_override and os.path.isdir(base_override):
                    mod_pdf = os.path.join(base_override, mod_map[stem])
                else:
                    mod_pdf = os.path.join(BASE, key, mod_map[stem])
            else:
                mod_pdf = default_pdf
            doc = get_doc(mod_pdf)
            mpages = len(doc)
            if pnum > mpages:
                pnum = mpages
            # Higher width for poster/wide slides
            tw = 1400 if (key == "posters/gemini-poster" and stem == "01-full") else 1100
            img = render_page_to_img(doc, pnum, target_w=tw, crop_norm=crop)
            png_path = os.path.join(prev_dir, f"{stem}.png")
            img.save(png_path, format="PNG", optimize=True)

            # Lightweight web copy (WebP)
            webp_img = img.copy()
            if webp_img.width > 960:
                new_h = int(webp_img.height * (960 / webp_img.width))
                webp_img = webp_img.resize((960, new_h), Image.Resampling.LANCZOS)
            webp_path = os.path.join(web_dir, f"{stem}.webp")
            webp_img.save(webp_path, format="WEBP", quality=82, method=4)

            items.append({
                "stem": stem,
                "page": pnum,
                "label_zh": label_zh,
                "label_en": label_en,
                "png": f"{key}/previews/{stem}.png",
                "webp": f"assets/previews/{web_id}/{stem}.webp",
                "width": img.width,
                "height": img.height,
                "is_crop": crop is not None,
            })
        for d in doc_cache.values():
            d.close()
        manifest[key] = {"pdf": pdf_rel, "total_pages": total_pages, "previews": items}
        print(f"OK {key:36s} {len(items)} screenshots ({total_pages}p PDF)")

    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Saved manifest -> {out_path}")

if __name__ == "__main__":
    main()
