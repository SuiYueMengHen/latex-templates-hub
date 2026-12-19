#!/usr/bin/env python3
"""Render crisp module screenshots from compiled LaTeX template PDFs.

Outputs:
  - <cat>/<slug>/previews/*.png       (for GitHub README_SHOWCASE.md)
  - docs/assets/previews/<id>/*.webp  (lightweight assets for GitHub Pages)
  - catalog/previews_manifest.json
"""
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
    manifest = {}
    for key, (pdf_rel, modules) in SPECS.items():
        pdf_path = os.path.join(BASE, key, pdf_rel)
        prev_dir = os.path.join(BASE, key, "previews")
        os.makedirs(prev_dir, exist_ok=True)
        web_id = key.replace("/", "--")
        web_dir = os.path.join(DOCS_PREV, web_id)
        os.makedirs(web_dir, exist_ok=True)

        doc = fitz.open(pdf_path)
        total_pages = len(doc)
        items = []
        for mod in modules:
            if len(mod) == 4:
                stem, pnum, label_zh, label_en = mod
                crop = None
            else:
                stem, pnum, label_zh, label_en, crop = mod
            if pnum > total_pages:
                pnum = total_pages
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
        doc.close()
        manifest[key] = {"pdf": pdf_rel, "total_pages": total_pages, "previews": items}
        print(f"OK {key:36s} {len(items)} screenshots ({total_pages}p PDF)")

    out_path = os.path.join(BASE, "catalog", "previews_manifest.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    print(f"Saved manifest -> {out_path}")

if __name__ == "__main__":
    main()
