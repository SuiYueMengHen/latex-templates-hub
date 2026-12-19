#!/usr/bin/env python3
"""Generate catalog/templates.json, dual READMEs per template, root bilingual README.md,
and THIRD_PARTY_LICENSES.md from verified local build & preview manifests.
"""
import json
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_OWNER = "SuiYueMengHen"
REPO_NAME = "latex-templates-hub"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}"
PAGES_URL = f"https://{REPO_OWNER.lower()}.github.io/{REPO_NAME}/"

CATEGORIES = [
    {"id": "books", "name_zh": "书籍与教材", "name_en": "Books & Textbooks", "icon": "📘"},
    {"id": "thesis", "name_zh": "学位论文", "name_en": "Theses & Dissertations", "icon": "🎓"},
    {"id": "papers", "name_zh": "学术论文与预印本", "name_en": "Papers & Preprints", "icon": "📄"},
    {"id": "slides", "name_zh": "演示文稿", "name_en": "Beamer Slides", "icon": "🎞️"},
    {"id": "notes", "name_zh": "笔记与讲义", "name_en": "Notes & Handouts", "icon": "📝"},
    {"id": "resumes", "name_zh": "简历", "name_en": "Resumes & CVs", "icon": "👤"},
    {"id": "posters", "name_zh": "学术海报", "name_en": "Academic Posters", "icon": "🖼️"},
    {"id": "homework-exams", "name_zh": "作业与试卷", "name_en": "Homework & Exams", "icon": "📐"},
]

# Curated rich metadata for all 18 templates
TEMPLATES = [
    {
        "id": "books/gaoxian-classical-mechanics",
        "category": "books",
        "slug": "gaoxian-classical-mechanics",
        "name_zh": "经典力学（高显）风格教材模板",
        "name_en": "Gaoxian Classical Mechanics Textbook",
        "tagline_zh": "严格还原科学出版社《经典力学》版面风格的物理/理工教材模板",
        "tagline_en": "Science Press style Chinese physics textbook class based on ctexbook",
        "description_zh": "基于 ctexbook 原创制作的中文科技教材模板（gaoxian-cm.cls），复刻科学出版社《经典力学》的版面几何、字体体系、页眉页码、章节层次、浅灰徽章跨页例题框、框选核心公式、按页带圈脚注与章末习题排版。",
        "description_en": "An original Chinese STEM textbook class (gaoxian-cm.cls) built on ctexbook, recreating the layout geometry, typography, headers, gray-badge breakable example boxes, boxed key equations, circled footnotes, and chapter-end exercises of Science Press textbooks.",
        "lang": "zh",
        "engine": "XeLaTeX",
        "license": "MIT",
        "origin": "original",
        "author": "SuiYueMengHen (Original Local Template)",
        "upstream_url": REPO_URL,
        "stars": 0,
        "entry": "main.tex",
        "cls_file": "gaoxian-cm.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk",
        "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["教材", "物理", "科学出版社", "中文", "ctexbook", "原创"],
        "highlights_zh": [
            "严格复刻科学出版社科技教材版心、页眉页脚与章节标题层次",
            "内置 `example` 浅灰徽章跨页例题框、`exercises` 章末习题环境与 `\\keyeq` 框选核心公式",
            "符合 GB/T 3102 物理量符号规范：提供 `\\dd`、`\\ee`、`\\ii`、`\\vv`、`\\dv`、`\\pdv`、`\\fdv`",
            "支持 `fontset=auto/mac/fandol` 自动回退，macOS 使用 Songti SC / Heiti SC，其他系统回退 Fandol",
            "支持 `period=dot/circle` 切换中文句号为科技书实心圆点 `.` 或空心句号 `。`",
        ],
        "highlights_en": [
            "Faithfully reproduces Science Press textbook margins, headers, footers, and heading hierarchy",
            "Includes breakable `example` boxes, `exercises` lists, and boxed core equations (`\\keyeq`, `keyalign`)",
            "GB/T 3102 compliant physics macros: `\\dd`, `\\ee`, `\\ii`, `\\vv`, `\\dv`, `\\pdv`, `\\fdv`",
            "Automatic font fallback via `fontset=auto/mac/fandol` (macOS Songti/Heiti SC or Fandol)",
            "Toggle Chinese period style between dot `.` and circle `。` via `period=dot/circle`",
        ],
        "options_table": [
            ("`fontset`", "`auto` / `mac` / `fandol`", "`auto`", "自动选择 macOS 原生宋黑体或 TeX Live Fandol 字体"),
            ("`period`", "`dot` / `circle`", "`dot`", "科技书实心圆点句号或标准空心句号"),
            ("`openany` / `openright`", "—", "`openany`", "章可起于奇/偶页，或仅起于奇数页"),
            ("`colorlinks`", "`false` / `true`", "`false`", "纯黑印刷风（保留超链接）或彩色超链接"),
        ],
        "ai_tips_zh": [
            "必须使用 **XeLaTeX** 编译，切勿切换到 pdfLaTeX。",
            "保留 `gaoxian-cm.cls` 中的物理宏，正文中微分算子用 `\\dd`、自然底数用 `\\ee`、虚数单位用 `\\ii`、矢量用 `\\vv{F}`。",
            "扉页、版权页、前言、绪论、附录分别使用 `\\maketitlepage`、`bookinfopage`、`preface`、`\\introchapter`、`\\startappendix`。",
            "三线表表头统一用 `\\gxth{列名}`，表身建议开启 `\\gxtablefont`（10pt 宋体）。",
            "在 Linux / CI 环境若无 macOS 字体，请传 `\\documentclass[fontset=fandol]{gaoxian-cm}`。",
        ],
        "troubleshooting_zh": [
            "**字体报错**：非 macOS 系统改为 `\\documentclass[fontset=fandol]{gaoxian-cm}`。",
            "**目录或公式编号未更新**：运行两遍 `xelatex main.tex` 或直接使用 `latexmk`。",
        ],
    },
    {
        "id": "books/elegantbook",
        "category": "books",
        "slug": "elegantbook",
        "name_zh": "ElegantBook 优雅书籍模板",
        "name_en": "ElegantBook",
        "tagline_zh": "中文社区极具代表性的中英双语书籍与讲义模板",
        "tagline_en": "A refined bilingual LaTeX book template for textbooks and notes",
        "description_zh": "由 ElegantLaTeX 团队维护的经典书籍模板，内置多套配色主题（green/cyan/blue/gray/black）、fancy/simple 两种定理框模式、代码高亮、封面定制及中英文双模式切换。",
        "description_en": "One of the most popular Chinese/English book templates maintained by ElegantLaTeX, featuring 5 built-in color themes, fancy/simple theorem boxes, cover customization, and seamless CN/EN mode switching.",
        "lang": "bilingual",
        "engine": "XeLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "ElegantLaTeX",
        "upstream_url": "https://github.com/ElegantLaTeX/ElegantBook",
        "stars": 2665,
        "entry": "elegantbook-cn.tex",
        "cls_file": "elegantbook.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex elegantbook-cn.tex",
        "manual_cmd": "xelatex elegantbook-cn.tex && biber elegantbook-cn && xelatex elegantbook-cn.tex && xelatex elegantbook-cn.tex",
        "compile_status": "verified",
        "tags": ["书籍", "教材", "双语", "多主题", "定理框", "LPPL"],
        "highlights_zh": [
            "提供 `green` / `cyan` / `blue` / `gray` / `black` 五套精致主题配色",
            "内置 `theorem`、`definition`、`lemma`、`corollary`、`example`、`exercise`、`remark` 等完整数学环境",
            "同时附带 `elegantbook-cn.tex`（中文）与 `elegantbook-en.tex`（英文）两套开箱即用示例",
            "支持 `pad` / `normal` 纸张尺寸选项与 `biblatex` 参考文献管理",
        ],
        "highlights_en": [
            "Five curated color themes: `green`, `cyan`, `blue`, `gray`, and `black`",
            "Rich theorem/definition/example/exercise environments powered by `tcolorbox`",
            "Ships with both `elegantbook-cn.tex` (Chinese) and `elegantbook-en.tex` (English)",
            "Supports `pad`/`normal` device sizing and `biblatex` citations",
        ],
        "options_table": [
            ("`lang`", "`cn` / `en`", "`en`", "切换中英文引导词与标点规范"),
            ("`color`", "`green`/`cyan`/`blue`/`gray`/`black`", "`green`", "全局主色调主题"),
            ("`mode`", "`fancy` / `simple`", "`fancy`", "彩框定理模式或简洁排版模式"),
            ("`device`", "`normal` / `pad`", "`normal`", "普通印刷纸张或平板阅读比例"),
            ("`chinesefont`", "`ctexfont` / `founder` / `nofont`", "`ctexfont`", "中文字体方案"),
        ],
        "ai_tips_zh": [
            "中文版入口为 `elegantbook-cn.tex`，务必使用 **XeLaTeX** 编译，英文版 `elegantbook-en.tex` 亦可用 pdfLaTeX。",
            "定理类环境默认采用 `\\begin{theorem}{标题}{标签}` 语法（注意标签参数不是 `\\label{}`）。",
            "引用参考文献需配合 `biber`（如无参考文献变更可直接用 `latexmk -xelatex`）。",
            "本模板使用 LPPL-1.3c 协议，若大幅修改 `elegantbook.cls` 后再分发请按协议重命名。",
        ],
        "troubleshooting_zh": [
            "**中文字体缺失**：尝试设置 `chinesefont=ctexfont` 或检查系统字体。",
            "**引用显示 `[?]`**：确认已运行 `biber elegantbook-cn` 后再次运行 XeLaTeX。",
        ],
    },
    {
        "id": "books/kaobook",
        "category": "books",
        "slug": "kaobook",
        "name_zh": "kaobook 旁注风格学术书籍模板",
        "name_en": "kaobook",
        "tagline_zh": "融合 Tufte 风格旁注栏与现代排版美学的多功能学术书/讲义模板",
        "tagline_en": "A modern Tufte-inspired LaTeX book & report class with rich margin notes",
        "description_zh": "基于 KOMA-Script 打造的高级英文书籍与报告模板，主打宽边栏旁注（marginnote）、旁注图表（marginfigure/margintable）、侧边引用（sidecite）、章节目录与精美的 Part 扉页。",
        "description_en": "An advanced KOMA-Script based class ideal for textbooks, theses, and lecture notes, featuring wide margins for side notes, margin figures/tables, side citations, glossary, and alphabetical index.",
        "lang": "en",
        "engine": "pdfLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "Federico Marotta",
        "upstream_url": "https://github.com/fmarotta/kaobook",
        "stars": 1132,
        "entry": "examples/documentation/main.tex",
        "cls_file": "kaobook.cls",
        "work_dir": "examples/documentation",
        "compile_cmd": "TEXINPUTS=\"$(pwd)/../..//:\" latexmk -pdf main.tex",
        "manual_cmd": "export TEXINPUTS=\"$(pwd)/../..//:\" && pdflatex main.tex && biber main && makeindex main && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["书籍", "Tufte", "旁注", "英文", "讲义", "LPPL"],
        "highlights_zh": [
            "极具辨识度的 **Tufte 风格宽边栏**：正文旁直接放批注、小图、小表与参考文献",
            "同时附带 `minimal_book`、`minimal_report`、`machine_learning_project`、`documentation` 多个示例",
            "内置 `kaotheorems` 定理环境、`kaobiblio` 侧边引用、`glossary` 术语表与索引支持",
            "章节开头支持自动迷你目录（Mini-TOC），阅读长篇技术书非常友好",
        ],
        "highlights_en": [
            "Signature **Tufte-style wide margin** for sidenotes, margin figures/tables, and side citations",
            "Ships with multiple examples: `minimal_book`, `minimal_report`, `machine_learning_project`, and full docs",
            "Built-in `kaotheorems`, `kaobiblio`, glossary, and alphabetical index modules",
            "Automatic chapter-level mini table of contents for long-form technical books",
        ],
        "options_table": [
            ("`open`", "`any` / `right` / `left`", "`right`", "章节起始页奇偶规则"),
            ("`secnumdepth`", "整数", "`1`", "章节编号深度"),
            ("`bibliography`", "`biber`", "`biber`", "默认使用 biblatex + biber"),
        ],
        "ai_tips_zh": [
            "**关键路径提示**：编译 `examples/*/` 下的示例时必须将仓库根目录加入 `TEXINPUTS`（如 `TEXINPUTS=\"../../:\"`），否则会报 `kaobook.cls not found`！且使用 `&&` 连接多条命令时务必 `export TEXINPUTS=...`。",
            "新建个人项目时，建议直接把 `kao.sty`、`kaobook.cls`、`kao*.sty` 复制到你的项目根目录。",
            "旁注使用 `\\sidenote{...}` 或 `\\marginnote{...}`，侧边图片使用 `\\begin{marginfigure}`。",
        ],
        "troubleshooting_zh": [
            "**报 `kaobook.cls not found`**：在示例目录执行 `export TEXINPUTS=\"$(pwd)/../..//:\"` 后再运行 `latexmk -pdf main.tex`。",
            "**交叉引用或参考文献未生成**：按顺序跑 `pdflatex -> biber -> makeindex -> pdflatex`。",
        ],
    },
    {
        "id": "books/latex-mimosis",
        "category": "books",
        "slug": "latex-mimosis",
        "name_zh": "latex-mimosis 极简现代专著/论文模板",
        "name_en": "latex-mimosis",
        "tagline_zh": "受排版圣经启发、极简优雅的 LuaLaTeX 专著与学位论文模板",
        "tagline_en": "A minimal, modern LuaLaTeX package for books and theses",
        "description_zh": "受 Robert Bringhurst《The Elements of Typographic Style》启发打造的轻量现代模板，默认使用 LuaLaTeX + biblatex，留白舒适、线条克制，特别适合英文专著、技术报告与博士论文。",
        "description_en": "Inspired by Robert Bringhurst's typography principles, latex-mimosis provides generous whitespace, restrained styling, and clean LuaLaTeX + biblatex defaults for monographs, technical reports, and theses.",
        "lang": "en",
        "engine": "LuaLaTeX",
        "license": "MIT",
        "origin": "github",
        "author": "Bastian Rieck",
        "upstream_url": "https://github.com/Pseudomanifold/latex-mimosis",
        "stars": 1244,
        "entry": "Thesis.tex",
        "cls_file": "mimosis.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk -lualatex Thesis.tex",
        "manual_cmd": "lualatex Thesis.tex && biber Thesis && lualatex Thesis.tex && lualatex Thesis.tex",
        "compile_status": "verified",
        "tags": ["专著", "博士论文", "极简", "英文", "LuaLaTeX", "MIT"],
        "highlights_zh": [
            "MIT 协议，代码结构极度精简，非常容易二次魔改与 AI 协同维护",
            "默认配置优雅的留白比例、首行与段落节奏及微排版（`microtype`）",
            "自带多套名校风格标题页模板（如 ETH Zurich、Heidelberg 示例）",
            "原生配合 LuaLaTeX + Biber，字体替换与数学排版现代化",
        ],
        "highlights_en": [
            "MIT licensed with an ultra-clean, hackable codebase",
            "Tuned margins, vertical rhythm, and `microtype` defaults for long-form reading",
            "Includes multiple title page examples (including ETH Zurich and Heidelberg layouts)",
            "Modern LuaLaTeX + Biber workflow with straightforward OpenType font customization",
        ],
        "options_table": [
            ("`fontspec`", "系统字体", "默认", "在 `Thesis.tex` 中可取消注释自定义主/无衬线/等宽字体"),
            ("`biblatex`", "`biber`", "默认", "在 `Thesis.bib` 维护文献，运行 `biber Thesis`"),
        ],
        "ai_tips_zh": [
            "推荐使用 **LuaLaTeX** 编译（`latexmk -lualatex Thesis.tex`）。",
            "正文模块化放置在 `Sources/` 目录下（如 `Abstract.tex`、`Introduction.tex`、`Title.tex`）。",
            "新增章节时在 `Thesis.tex` 中通过 `\\include{Sources/...}` 或 `\\input{...}` 引入。",
        ],
        "troubleshooting_zh": [
            "**字体警告**：若取消注释示例字体，请确认本机已安装对应 OpenType 字体。",
            "**文献报错**：确认安装了 `biber` 并与当前 `biblatex` 版本匹配。",
        ],
    },
    {
        "id": "thesis/thuthesis",
        "category": "thesis",
        "slug": "thuthesis",
        "name_zh": "ThuThesis 清华大学学位论文模板",
        "name_en": "ThuThesis (Tsinghua University)",
        "tagline_zh": "国内最成熟、维护最活跃的高校学位论文 LaTeX 标杆模板",
        "tagline_en": "The flagship LaTeX thesis template for Tsinghua University",
        "description_zh": "由清华大学 TUNA 协会维护的本/硕/博学位论文模板，涵盖中英文封面、答辩委员会页、授权书、摘要、图表清单、符号说明、GB/T 7714 参考文献与附录等全套高校规范。",
        "description_en": "Maintained by TUNA, ThuThesis supports Tsinghua bachelor, master, and doctoral theses with bilingual covers, committee pages, declarations, notation tables, GB/T 7714 references, and complete compliance.",
        "lang": "bilingual",
        "engine": "XeLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "Tsinghua TUNA Association",
        "upstream_url": "https://github.com/tuna/thuthesis",
        "stars": 5515,
        "entry": "thuthesis-example.tex",
        "cls_file": "thuthesis.cls (由 thuthesis.ins 生成)",
        "work_dir": ".",
        "compile_cmd": "xetex thuthesis.ins && latexmk -xelatex thuthesis-example.tex",
        "manual_cmd": "xetex thuthesis.ins && xelatex thuthesis-example.tex && bibtex thuthesis-example && xelatex thuthesis-example.tex && xelatex thuthesis-example.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "清华", "本科", "硕博", "GB/T 7714", "LPPL"],
        "highlights_zh": [
            "完整支持本科、学术/专业硕士、学术/专业博士及博士后研究报告",
            "一键切换盲审模式、双面/单面打印及 BibTeX / BibLaTeX 参考文献",
            "内置规范的中英文封面、校徽矢量图、答辩决议页、符号表与成果清单",
            "可作为其他国内高校改造自己学位论文模板的工程参考典范",
        ],
        "highlights_en": [
            "Supports bachelor, master, doctoral, and postdoc report formats",
            "Built-in anonymous review mode, one/two-sided printing, and BibTeX/BibLaTeX options",
            "Complete frontmatter: covers, vector logos, committee page, notation, and achievements",
            "Widely referenced architecture for Chinese university thesis templates",
        ],
        "options_table": [
            ("`degree`", "`bachelor`/`master`/`doctor`/`postdoc`", "`master`", "学位类型"),
            ("`degree-type`", "`academic` / `professional`", "`academic`", "学术学位或专业学位"),
            ("`language`", "`chinese` / `english`", "`chinese`", "论文主语言"),
            ("`secret`", "布尔值", "`false`", "密级标注开关"),
        ],
        "ai_tips_zh": [
            "**首次编译前必做**：本仓库为源码版，须先执行 `xetex thuthesis.ins` 生成 `thuthesis.cls`，再编译 `thuthesis-example.tex`。",
            "个人信息与论文元数据统一在 `thusetup.tex` 中修改，正文章节放在 `data/` 目录中。",
            "修改参考文献条目在 `ref/refs.bib` 中进行，默认使用 GB/T 7714 样式。",
        ],
        "troubleshooting_zh": [
            "**提示找不到 `thuthesis.cls`**：运行 `xetex thuthesis.ins`（或 `make cls`）。",
            "**双面打印产生空白页**：属于高校印刷偶数页对齐规范，如需预览去掉空白页可查阅 `openany` 配置。",
        ],
    },
    {
        "id": "thesis/ustcthesis",
        "category": "thesis",
        "slug": "ustcthesis",
        "name_zh": "ustcthesis 中国科学技术大学学位论文模板",
        "name_en": "ustcthesis (USTC)",
        "tagline_zh": "现代 LaTeX3 架构编写、支持 unicode-math 的中科大学位论文模板",
        "tagline_en": "Modern LaTeX3 thesis template for USTC with unicode-math support",
        "description_zh": "由 USTC LUG 维护的本/硕/博学位论文模板，采用规范的 `ustcsetup.tex` 集中配置、清晰的 `chapters/` 分章结构与 `unicode-math` 现代数学字体方案，编译干净迅速。",
        "description_en": "Maintained by USTC LUG, ustcthesis features centralized configuration in `ustcsetup.tex`, clean chapter modularization, `unicode-math` typography, and fast XeLaTeX compilation.",
        "lang": "bilingual",
        "engine": "XeLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "USTC LUG",
        "upstream_url": "https://github.com/ustctug/ustcthesis",
        "stars": 2142,
        "entry": "main.tex",
        "cls_file": "ustcthesis.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "中科大", "LaTeX3", "unicode-math", "LPPL"],
        "highlights_zh": [
            "开箱即用，仓库已内置生成好的 `ustcthesis.cls` 与 GB/T 7714 引用样式",
            "清晰分离：`ustcsetup.tex` 填元数据，`chapters/` 写正文，`references.bib` 管文献",
            "完整展示外封面、中英扉页、中英摘要、插图/附表清单、创新点、致谢与成果",
            "内置 `unicode-math` 配置，兼容传统与现代数学命令",
        ],
        "highlights_en": [
            "Ready to compile out of the box with prebuilt `ustcthesis.cls` and GB/T 7714 styles",
            "Clean separation: `ustcsetup.tex` metadata, `chapters/` content, `references.bib`",
            "Full suite of front/back matter: covers, bilingual titles/abstracts, LOF/LOT, acknowledgments",
            "Modern `unicode-math` setup compatible with standard math notation",
        ],
        "options_table": [
            ("`degree`", "`bachelor`/`master`/`doctor`", "`doctor`", "学位类型"),
            ("`degree-type`", "`academic` / `professional`", "`academic`", "学术或专业学位"),
            ("`language`", "`chinese` / `english`", "`chinese`", "论文语言"),
            ("`bib-backend`", "`bibtex` / `biblatex`", "`bibtex`", "文献后端"),
        ],
        "ai_tips_zh": [
            "改论文标题、作者、导师、院系与分类号请统一编辑 `ustcsetup.tex`。",
            "章节文件位于 `chapters/`（如 `1-introduction.tex`、`2-figures-tables.tex`、`3-math.tex`）。",
            "使用 `unicode-math` 时请避免再手动加载 `amssymb`/`bm` 产生冲突。",
        ],
        "troubleshooting_zh": [
            "**`ustcthesis-doc.pdf` 与 `main.pdf`**：日常写作只需编译 `main.tex`。",
            "**数学字体警告**：建议在 macOS/Linux 上确保安装了 TeX Gyre Termes Math 或 XITS Math。",
        ],
    },
    {
        "id": "papers/arxiv-style",
        "category": "papers",
        "slug": "arxiv-style",
        "name_zh": "arxiv-style 经典预印本论文模板",
        "name_en": "arXiv Style Preprint",
        "tagline_zh": "基于 NeurIPS 美学、极简利落的 arXiv 预印本标准模板",
        "tagline_en": "A clean NeurIPS-inspired LaTeX preprint template for arXiv",
        "description_zh": "GitHub 上最受欢迎的轻量 arXiv 预印本样式（仅单文件 `arxiv.sty`），顶部横线标题区、多作者机构排版、居中摘要框、三线表与标准 BibTeX 引用，几乎零依赖、秒级编译。",
        "description_en": "An ultra-lightweight single-style (`arxiv.sty`) preprint template inspired by NeurIPS, offering clean title rules, multi-author blocks, centered abstract, ORCID badge support, and sub-second pdfLaTeX builds.",
        "lang": "en",
        "engine": "pdfLaTeX",
        "license": "MIT",
        "origin": "github",
        "author": "George Kour",
        "upstream_url": "https://github.com/kourgeorge/arxiv-style",
        "stars": 1642,
        "entry": "template.tex",
        "cls_file": "arxiv.sty (配合 article)",
        "work_dir": ".",
        "compile_cmd": "latexmk -pdf template.tex",
        "manual_cmd": "pdflatex template.tex && bibtex template && pdflatex template.tex && pdflatex template.tex",
        "compile_status": "verified",
        "tags": ["论文", "arXiv", "预印本", "NeurIPS风格", "MIT", "轻量"],
        "highlights_zh": [
            "单文件 `arxiv.sty`，直接复制进任何项目即可启用 NeurIPS 质感排版",
            "自带 `orcid.pdf` 图标支持，页眉可显示预印本标签与论文短标题",
            "编译飞快（约 1~2 秒），兼容 arXiv 官方在线编译环境",
            "MIT 协议，无额外商业版权顾虑",
        ],
        "highlights_en": [
            "Single drop-in `arxiv.sty` stylesheet giving NeurIPS-style polish",
            "Built-in ORCID icon support (`orcid.pdf`) and clean running headers",
            "Blazingly fast compilation (~1–2s) and arXiv-submission friendly",
            "MIT licensed with minimal package dependencies",
        ],
        "options_table": [
            ("`\\headeright{...}`", "文本", "`A Preprint`", "首页右上角标记"),
            ("`\\undertitle{...}`", "文本", "`A Preprint`", "标题下方副标"),
            ("`\\shorttitle{...}`", "文本", "—", "页眉短标题"),
        ],
        "ai_tips_zh": [
            "默认使用 **pdfLaTeX** 编译，保持包精简以确保直接打包上传 arXiv 零报错。",
            "表格建议用 `booktabs` 三线表，图片使用 PDF/PNG 矢量/高清图并保留 `\\label`。",
            "如果需要中文支持，可切换至 `ctex` + XeLaTeX 或使用同目录下的 `elegantpaper`。",
        ],
        "troubleshooting_zh": [
            "**`orcid.pdf` 缺失**：确保 `orcid.pdf` 与 `template.tex` 在同一目录。",
        ],
    },
    {
        "id": "papers/elegantpaper",
        "category": "papers",
        "slug": "elegantpaper",
        "name_zh": "ElegantPaper 工作论文模板",
        "name_en": "ElegantPaper",
        "tagline_zh": "优雅的中英文学术工作论文、课程论文与技术报告模板",
        "tagline_en": "A refined bilingual working paper and technical report template",
        "description_zh": "ElegantLaTeX 家族的论文成员，主打清爽的版面比例、开箱即用的中英文切换、美观的回归/学术三线表与简洁定理环境，非常适合课程论文、研究草稿与工作论文。",
        "description_en": "Part of the ElegantLaTeX suite, designed for working papers, term papers, and technical reports with clean proportions, bilingual CN/EN modes, sharp tables, and theorem environments.",
        "lang": "bilingual",
        "engine": "XeLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "ElegantLaTeX",
        "upstream_url": "https://github.com/ElegantLaTeX/ElegantPaper",
        "stars": 1491,
        "entry": "elegantpaper-cn.tex",
        "cls_file": "elegantpaper.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex elegantpaper-cn.tex",
        "manual_cmd": "xelatex elegantpaper-cn.tex && bibtex elegantpaper-cn && xelatex elegantpaper-cn.tex && xelatex elegantpaper-cn.tex",
        "compile_status": "verified",
        "tags": ["论文", "工作论文", "课程论文", "双语", "LPPL"],
        "highlights_zh": [
            "同时附带中文示例 `elegantpaper-cn.tex` 与英文示例 `elegantpaper-en.tex`",
            "简洁清晰的摘要、关键词、公式、三线表与附录布局",
            "相比学位论文类模板极其轻量，几秒即可出稿",
            "内置经济/社科/理工通用的实证表格与数学定理风格",
        ],
        "highlights_en": [
            "Ships with ready-to-use Chinese (`elegantpaper-cn.tex`) and English (`elegantpaper-en.tex`) demos",
            "Crisp abstract, keywords, equations, regression tables, and appendix layout",
            "Far lighter than full thesis classes—ideal for quick drafts and term papers",
            "Fits economics, social sciences, and STEM working papers alike",
        ],
        "options_table": [
            ("`lang`", "`cn` / `en`", "`en`", "中英文语言模式"),
            ("`chinesefont`", "`ctexfont` / `founder` / `nofont`", "`ctexfont`", "中文字体方案"),
            ("`bibstyle`", "`numeric` / `authoryear` 等", "默认", "文献引用风格"),
        ],
        "ai_tips_zh": [
            "写中文论文请从 `elegantpaper-cn.tex` 起步并用 **XeLaTeX** 编译；英文可从 `elegantpaper-en.tex` 起步。",
            "表格默认采用 `booktabs` 规范，避免使用多余竖线。",
            "引用使用 `reference.bib`，改完文献记得重新运行 `bibtex`。",
        ],
        "troubleshooting_zh": [
            "**中文字体报错**：如遇字体缺失，在 `\\documentclass` 中显式指定 `chinesefont=ctexfont` 或检查系统 CJK 字体。",
        ],
    },
    {
        "id": "slides/moloch",
        "category": "slides",
        "slug": "moloch",
        "name_zh": "Moloch 现代极简 Beamer 主题",
        "name_en": "Moloch Beamer Theme",
        "tagline_zh": "经典 Metropolis Beamer 主题的现代活跃维护版，极简高级",
        "tagline_en": "A modern, actively maintained fork of the Metropolis Beamer theme",
        "description_zh": "由 Johan Larsson 维护的 Metropolis 现代继承者，保留极简清爽的设计美学，同时重构并大幅增强了色彩主题切换、标题页变体、章节进度条、Block 样式与 Standout 高亮页。",
        "description_en": "The modern successor to Metropolis Beamer, featuring refined typography, flexible color theme switching, multiple title page variants, section progress bars, cleaner block styles, and bold standout frames.",
        "lang": "en",
        "engine": "LuaLaTeX",
        "license": "CC-BY-SA-4.0",
        "origin": "github",
        "author": "Johan Larsson",
        "upstream_url": "https://github.com/jolars/moloch",
        "stars": 282,
        "entry": "examples/demo.tex",
        "cls_file": "source/beamerthememoloch.sty",
        "work_dir": "examples",
        "compile_cmd": "TEXINPUTS=\"$(pwd)/../source//:\" lualatex demo.tex",
        "manual_cmd": "export TEXINPUTS=\"$(pwd)/../source//:\" && lualatex demo.tex && lualatex demo.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "极简", "Metropolis", "LuaLaTeX", "CC-BY-SA"],
        "highlights_zh": [
            "相比老旧停更的 Metropolis，持续修复 Beamer 新版兼容性并提供更多开关",
            "提供多种标题页变体（`plain` / `moloch` / `split`）与丰富的主题色演示",
            "极具设计感的章节过渡页进度条与 `standout` 金句过渡页",
            "适合国际学术会议报告、组会汇报与技术分享",
        ],
        "highlights_en": [
            "Actively maintained fork solving legacy Metropolis compatibility issues",
            "Multiple title page styles (`plain`, `moloch`, `split`) and color switching",
            "Sleek section progress bars and high-impact `standout` frames",
            "Ideal for conference talks, lab seminars, and engineering presentations",
        ],
        "options_table": [
            ("`\\usetheme{moloch}`", "选项如 `progressbar=frametitle`", "默认", "启用 Moloch 主题并控制进度条位置"),
            ("`sectionpage`", "`progressbar` / `simple` / `none`", "`progressbar`", "章节过渡页样式"),
            ("`aspectratio`", "`169` / `43`", "`43`", "推荐在 `\\documentclass[aspectratio=169]{beamer}` 使用宽屏"),
        ],
        "ai_tips_zh": [
            "本仓库示例需要把 `source//` 加入 `TEXINPUTS`（如 `export TEXINPUTS=\"$(pwd)/../source//:\"`）。",
            "TeX Live 2025+ 若已全局安装 `moloch`，可直接 `\\usetheme{moloch}` 而无需手动指定路径。",
            "如需中文幻灯片，将引擎改为 LuaLaTeX/XeLaTeX 并加载 `ctex` 宏包即可。",
        ],
        "troubleshooting_zh": [
            "**提示找不到 `beamerthememoloch.sty`**：先执行 `export TEXINPUTS=\"$(pwd)/../source//:\"`。",
        ],
    },
    {
        "id": "slides/sjtubeamer",
        "category": "slides",
        "slug": "sjtubeamer",
        "name_zh": "SJTUBeamer 上海交通大学 Beamer 主题",
        "name_en": "SJTUBeamer (SJTU)",
        "tagline_zh": "视觉设计极其惊艳的 16:9 高校中英文 Beamer 演示主题",
        "tagline_en": "A visually stunning 16:9 bilingual Beamer theme from SJTUG",
        "description_zh": "由上海交通大学 Linux 用户组（SJTUG）打造的学术幻灯片主题，内置交大红/蓝配色与 VI 规范、优雅的 16:9 宽屏排版、丰富的数学/TikZ 示例及多种封面与过渡页。",
        "description_en": "Created by SJTUG, SJTUBeamer delivers polished 16:9 slides with official SJTU visual identity, red/blue color palettes, multiple cover options, TikZ vector diagrams, and crisp Chinese/English typesetting.",
        "lang": "bilingual",
        "engine": "XeLaTeX",
        "license": "Apache-2.0",
        "origin": "github",
        "author": "SJTUG (Alexara Wu et al.)",
        "upstream_url": "https://github.com/sjtug/SJTUBeamer",
        "stars": 844,
        "entry": "main.tex",
        "cls_file": "beamerthemesjtubeamer.sty",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "交大", "16:9", "中文", "Apache-2.0"],
        "highlights_zh": [
            "原生 16:9 宽屏比例，视觉质感与组件丰富度堪称国内高校 Beamer 天花板",
            "Apache-2.0 协议，可自由改编为本组/本校专属学术汇报风格",
            "内置完整示例（66 页 LaTeX 教学幻灯片），涵盖公式、TikZ 3D 绘图、代码、分栏",
            "支持 `min` / `max` / `my` 等多种导航栏与封面风格",
        ],
        "highlights_en": [
            "Native 16:9 widescreen layout with top-tier visual polish among university themes",
            "Apache-2.0 licensed, easy to adapt into custom lab or institution decks",
            "Rich 66-slide demo covering math, TikZ 3D figures, code, and columns",
            "Multiple navigation bar and cover layout options",
        ],
        "options_table": [
            ("`\\usetheme[style=...]{sjtubeamer}`", "`red`/`blue`/`light`/`dark`", "默认", "配色与明暗风格"),
            ("`aspectratio`", "`169` / `43`", "`169`", "幻灯片画幅比例"),
        ],
        "ai_tips_zh": [
            "示例文档已模块化拆分到 `contents/` 目录，修改内容时优先编辑 `contents/*.tex`。",
            "虽然上游 Makefile 带 `-shell-escape`（用于 minted），普通编译直接用 `latexmk -xelatex main.tex` 即可成功。",
            "使用 `sjtubeamer` 做日常答辩时，可参考 `contents/thesis.tex` 精简保留自己需要的章节。",
        ],
        "troubleshooting_zh": [
            "**编译耗时较长**：示例包含 66 页与大量矢量图，删减至个人幻灯片后通常只需数秒。",
        ],
    },
    {
        "id": "slides/thu-beamer-theme",
        "category": "slides",
        "slug": "thu-beamer-theme",
        "name_zh": "THU-Beamer-Theme 清华大学 Beamer 主题",
        "name_en": "THU Beamer Theme (Tsinghua)",
        "tagline_zh": "简洁耐看、开箱即用的经典清华紫中文答辩/开题 Beamer 模板",
        "tagline_en": "Classic Tsinghua-purple Chinese Beamer theme for defenses and talks",
        "description_zh": "非常经典的单样式文件（`Tsinghua.sty`）高校演示文稿模板，顶部自带章节进度导航栏、清华紫学术配色、目录自动高亮、数学公式与代码展示环境，轻量易上手。",
        "description_en": "A clean, lightweight single-style (`Tsinghua.sty`) university presentation theme featuring Tsinghua purple palette, top section navigation bar, automatic outline highlighting, math, and code listings.",
        "lang": "zh",
        "engine": "XeLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "Trinkle23897 / TUNA",
        "upstream_url": "https://github.com/tuna/THU-Beamer-Theme",
        "stars": 472,
        "entry": "slide.tex",
        "cls_file": "Tsinghua.sty",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex slide.tex",
        "manual_cmd": "xelatex slide.tex && xelatex slide.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "清华", "开题答辩", "中文", "LPPL"],
        "highlights_zh": [
            "单文件 `Tsinghua.sty` + 单入口 `slide.tex`，上手门槛极低",
            "顶部清晰呈现章节导航与当前小节进度，非常适合开题与毕业答辩",
            "内置多行公式、代码高亮、参考文献（`ref.bib`）与致谢页示例",
            "体积仅约 500 KB，几秒完成编译",
        ],
        "highlights_en": [
            "Single `Tsinghua.sty` + single `slide.tex` setup with near-zero learning curve",
            "Clear top navigation bar ideal for thesis proposals and defenses",
            "Includes multi-line equations, code blocks, BibTeX refs, and thank-you slide",
            "Compact (~500 KB) and compiles in seconds",
        ],
        "options_table": [
            ("`\\usepackage{Tsinghua}`", "—", "默认", "加载清华紫主题样式与校徽页眉"),
            ("`aspectratio`", "`43` / `169`", "`43`", "可在 documentclass 添加 `aspectratio=169` 改为宽屏"),
        ],
        "ai_tips_zh": [
            "必须使用 **XeLaTeX** 编译以支持中文。",
            "切换章节时在 `\\section{...}` 中保持标题简短（2~4 字），避免顶部导航栏换行拥挤。",
            "若希望使用 16:9 现代投影比例，给 `\\documentclass` 增加 `aspectratio=169`。",
        ],
        "troubleshooting_zh": [
            "**顶部导航栏缺失章节圆点**：连跑两遍 `xelatex slide.tex` 即可刷新 aux 目录信息。",
        ],
    },
    {
        "id": "notes/elegantnote",
        "category": "notes",
        "slug": "elegantnote",
        "name_zh": "ElegantNote 优雅笔记与讲义模板",
        "name_en": "ElegantNote",
        "tagline_zh": "专为 Pad/Kindle 阅读与日常课程笔记优化的护眼双语模板",
        "tagline_en": "Bilingual note-taking template optimized for iPad, Kindle, and eye comfort",
        "description_zh": "ElegantLaTeX 系列中专为笔记、讲义、阅读摘录设计的模板，支持 `pad` / `kindle` / `screen` 等设备比例以及护眼绿豆沙（`mode=geye`）、朦胧淡蓝（`mode=hazy`）纸张底色。",
        "description_en": "Designed specifically for lecture notes and study guides, offering device-tailored page sizes (iPad/Kindle/screen), eye-care background modes (`geye`, `hazy`), and clean math/table styling.",
        "lang": "bilingual",
        "engine": "XeLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "ElegantLaTeX",
        "upstream_url": "https://github.com/ElegantLaTeX/ElegantNote",
        "stars": 1077,
        "entry": "elegantnote-cn.tex",
        "cls_file": "elegantnote.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex elegantnote-cn.tex",
        "manual_cmd": "xelatex elegantnote-cn.tex && xelatex elegantnote-cn.tex",
        "compile_status": "verified",
        "tags": ["笔记", "讲义", "iPad", "护眼模式", "双语", "LPPL"],
        "highlights_zh": [
            "横版/平板友好比例（`device=pad` / `kindle` / `normal`），电子屏幕阅读舒适度满分",
            "内置 `mode=geye`（护眼绿）与 `mode=hazy`（淡蓝）背景色调",
            "开箱即用 `elegantnote-cn.tex` 与 `elegantnote-en.tex` 双版本",
            "极速编译（约 3 秒），非常适配课程实时记笔记或 AI 自动整理课堂讲义",
        ],
        "highlights_en": [
            "Tablet-friendly dimensions (`device=pad`, `kindle`, `normal`) for digital reading",
            "Eye-care color modes: `mode=geye` (soft green) and `mode=hazy` (pale blue)",
            "Includes both Chinese and English starter documents",
            "Fast compilation (~3s), great for course notes and structured summaries",
        ],
        "options_table": [
            ("`device`", "`pad` / `kindle` / `normal` / `screen`", "`pad`", "输出纸张/设备比例"),
            ("`mode`", "`normal` / `geye` / `hazy`", "`normal`", "纸张背景护眼色调"),
            ("`lang`", "`cn` / `en`", "`en`", "语言模式"),
            ("`chinesefont`", "`ctexfont` / `founder` / `nofont`", "`ctexfont`", "中文字体配置"),
        ],
        "ai_tips_zh": [
            "中文笔记使用 `elegantnote-cn.tex` + **XeLaTeX**。",
            "如需打印请改用 `device=normal` 并关闭有色护眼背景（`mode=normal`）。",
            "特别适合作为 AI 课程笔记导出模板：结构简洁、宏包冲突少。",
        ],
        "troubleshooting_zh": [
            "**文字在 PDF 阅读器里偏大/偏小**：这是 `device=pad` 默认针对平板屏幕缩放的结果，切换 `device=normal` 即可回归 A4。",
        ],
    },
    {
        "id": "resumes/awesome-cv",
        "category": "resumes",
        "slug": "awesome-cv",
        "name_zh": "Awesome-CV 现代高颜值简历模板",
        "name_en": "Awesome-CV",
        "tagline_zh": "GitHub 近 3 万星现象级简历、学术 CV 与求职信套装",
        "tagline_en": "The ~29k-star flagship modern resume, CV, and cover letter template",
        "description_zh": "GitHub 上最负盛名的 LaTeX 简历项目，涵盖简洁现代的求职简历（`resume.tex`）、多页学术 CV（`cv.tex`）与配套求职信（`coverletter.tex`），排版极具现代科技感与识别度。",
        "description_en": "One of the most starred LaTeX repositories on GitHub, providing a unified design language across a concise resume (`resume.tex`), an academic CV (`cv.tex`), and a matching cover letter (`coverletter.tex`).",
        "lang": "en",
        "engine": "LuaLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "Byungjin Park (posquit0)",
        "upstream_url": "https://github.com/posquit0/Awesome-CV",
        "stars": 29139,
        "entry": "examples/resume.tex",
        "cls_file": "awesome-cv.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk (需安装 fontawesome6 宏包)",
        "manual_cmd": "tlmgr install fontawesome6 && latexmk",
        "compile_status": "needs_pkg",
        "tags": ["简历", "CV", "求职信", "英文", "高星", "LPPL"],
        "highlights_zh": [
            "一体化视觉体系：同一份 `.cls` 同时搞定 Resume、Academic CV 与 Cover Letter",
            "醒目的彩色首字母/章节标题线（支持 emerald、skyblue、red、awesome-darknight 等多色）",
            "高度模块化：`examples/resume/` 按教育、经历、项目、荣誉等拆分为独立小文件",
            "本仓库保留了上游预编译的高清示例 PDF 用于预览（`examples/resume.pdf`、`cv.pdf`）",
        ],
        "highlights_en": [
            "Unified design across Resume, Academic CV, and Cover Letter",
            "Distinctive accent colors and clean typographic hierarchy",
            "Modular section files under `examples/resume/` and `examples/cv/`",
            "Includes upstream compiled reference PDFs for instant visual inspection",
        ],
        "options_table": [
            ("`\\colorlet{awesome}{...}`", "`awesome-emerald`/`awesome-skyblue`/`awesome-red` 等", "`awesome-red`", "简历主题强调色"),
            ("`\\photo[...]{...}`", "路径", "—", "可选圆形/方形证件照"),
            ("`a4paper` / `letterpaper`", "—", "`a4paper`", "纸张尺寸"),
        ],
        "ai_tips_zh": [
            "**重要依赖说明**：上游最新版 `awesome-cv.cls` 第 85 行依赖 `fontawesome6.sty`（TeX Live 2025 默认可能仅预装了 `fontawesome5`）。本地若报缺包，请先执行 `tlmgr install fontawesome6`（或参考上游 Docker 镜像）后再在**仓库根目录**运行 `latexmk`。",
            "务必在仓库根目录运行 `latexmk`（其 `latexmkrc` 默认使用 **LuaLaTeX** 并将输出写入 `build/`）。",
            "如需中文简历，可优先选用本仓库同分类下的 `resumes/billryan-resume`。",
        ],
        "troubleshooting_zh": [
            "**报错 `File fontawesome6.sty not found`**：运行 `sudo tlmgr update --self && sudo tlmgr install fontawesome6`；或使用 Overleaf / 上游 Dockerfile 编译。",
            "**切勿在 `examples/` 子目录直接跑**：需从 `awesome-cv/` 根目录执行以保证路径正确。",
        ],
    },
    {
        "id": "resumes/billryan-resume",
        "category": "resumes",
        "slug": "billryan-resume",
        "name_zh": "billryan/resume 中英文优雅 XeLaTeX 简历",
        "name_en": "Bill Ryan Resume (CN/EN)",
        "tagline_zh": "超 1.1 万星的经典中英文双语简历模板，支持照片位与技能条",
        "tagline_en": "Classic 11k+ star bilingual XeLaTeX resume with photo and skill bars",
        "description_zh": "由 Bill Ryan 创建的高星经典简历模板，原生支持中文/英文（XeLaTeX + FontAwesome 图标），自带无照片版 `resume.tex` 与带照片+技能进度条版 `resume_photo.tex`，单页紧凑干练。",
        "description_en": "A beloved 11k+ star bilingual resume template using XeLaTeX and bundled FontAwesome icons. Offers both clean text (`resume.tex`) and photo + skill-bar (`resume_photo.tex`) single-page layouts.",
        "lang": "bilingual",
        "engine": "XeLaTeX",
        "license": "MIT",
        "origin": "github",
        "author": "Bill Ryan",
        "upstream_url": "https://github.com/billryan/resume",
        "stars": 11617,
        "entry": "resume_photo.tex",
        "cls_file": "resume.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex resume_photo.tex",
        "manual_cmd": "xelatex resume_photo.tex",
        "compile_status": "verified",
        "tags": ["简历", "双语", "照片位", "技能条", "MIT", "高星"],
        "highlights_zh": [
            "MIT 协议，1.1 万+ 星经过海量求职者长期实战检验",
            "自带 `fonts/` 目录与 FontAwesome 图标，离线编译极快（约 1 秒）",
            "双版本选择：简洁纯文本版 `resume.tex` 与带头像+技能条版 `resume_photo.tex`",
            "可轻松扩展中文支持（`zh_CN-Adobefonts_external.sty` / `ctex`）",
        ],
        "highlights_en": [
            "MIT licensed, battle-tested by 11k+ developers and graduates",
            "Bundled `fonts/` and FontAwesome icons compile offline in ~1 second",
            "Two ready layouts: `resume.tex` (minimal) and `resume_photo.tex` (avatar + skill bars)",
            "Includes built-in Chinese font helper stylesheets for CJK resumes",
        ],
        "options_table": [
            ("`\\name{...}`", "文本", "—", "顶部姓名"),
            ("`\\email{...}` / `\\phone{...}` / `\\github{...}`", "文本", "—", "带图标的联系方式"),
            ("`\\datedsubsection{...}{...}`", "标题 / 时间", "—", "左对齐经历标题 + 右对齐时间"),
        ],
        "ai_tips_zh": [
            "必须使用 **XeLaTeX** 编译，保持 `fonts/` 目录与 `.tex` 同级。",
            "使用 `\\datedsubsection` 与 `itemize` 控制严格一页纸长度（如溢出到第 2 页请微调行距或精简描述）。",
            "中文内容请引入 `ctex` 或仓库自带 `zh_CN-Adobefonts_*.sty` 并配置本机中文字体。",
        ],
        "troubleshooting_zh": [
            "**照片未显示或报错**：替换同目录下的 `avatar.jpg`，或改用无照片版 `resume.tex`。",
        ],
    },
    {
        "id": "resumes/sb2nov-resume",
        "category": "resumes",
        "slug": "sb2nov-resume",
        "name_zh": "sb2nov/resume 极简工程师单页简历",
        "name_en": "sb2nov Software Engineer Resume",
        "tagline_zh": "硅谷程序员与 ATS 机筛最爱用的单文件极简一页简历",
        "tagline_en": "Minimalist, ATS-friendly single-file resume favored by software engineers",
        "description_zh": "大名鼎鼎的 Jake's Resume 鼻祖模板，仅一个 `.tex` 文件、纯黑白高密度排版、对 ATS（招聘系统自动解析）极其友好，pdfLaTeX 不到 1 秒出稿。",
        "description_en": "The renowned minimalist single-file resume that inspired Jake's Resume. Pure black-and-white, ATS-friendly typography, zero external class dependencies, compiling in under a second with pdfLaTeX.",
        "lang": "en",
        "engine": "pdfLaTeX",
        "license": "MIT",
        "origin": "github",
        "author": "Sourabh Bajaj (sb2nov)",
        "upstream_url": "https://github.com/sb2nov/resume",
        "stars": 7104,
        "entry": "sourabh_bajaj_resume.tex",
        "cls_file": "单文件（基于 article）",
        "work_dir": ".",
        "compile_cmd": "latexmk -pdf sourabh_bajaj_resume.tex",
        "manual_cmd": "pdflatex sourabh_bajaj_resume.tex",
        "compile_status": "verified",
        "tags": ["简历", "程序员", "ATS友好", "极简", "单文件", "MIT"],
        "highlights_zh": [
            "真正零依赖单文件 `.tex`，直接拷走就能用，最适合 AI 自动定制修改",
            "极致 ATS 机筛友好：无多栏错位、无花哨背景、文本提取顺序 100% 正确",
            "信息密度高，一页纸轻松放下教育、多段实习、核心项目与完整技术栈",
            "MIT 协议，编译耗时仅 **0.7 秒**",
        ],
        "highlights_en": [
            "Zero-dependency single `.tex` file—perfect for quick editing and AI tailoring",
            "Highly ATS-friendly: clean single-column hierarchy with accurate PDF text extraction",
            "High information density fits education, internships, projects, and skills on 1 page",
            "MIT licensed and compiles in **0.7 seconds**",
        ],
        "options_table": [
            ("`\\resumeSubheading`", "4 个参数", "—", "公司/学校、地点、职位/学位、时间"),
            ("`\\resumeItem`", "标题 / 内容", "—", "精炼的 STAR 法则经历要点"),
            ("`\\resumeSubItem`", "标题 / 内容", "—", "项目或技能子项"),
        ],
        "ai_tips_zh": [
            "使用 **pdfLaTeX** 编译，保持所有内容严格控制在 **1 页** 内。",
            "帮用户定制简历时，优先改写 `\\resumeItem` 里的量化成果，不要随意破坏页边距参数。",
            "如需输入特殊字符（如 `%`、`$`、`&`、`#`、`_`），务必进行 LaTeX 转义。",
        ],
        "troubleshooting_zh": [
            "**意外变成 2 页**：略微缩短项目要点文案，或微调 `\\addtolength{\\textheight}{...}` 与 `\\vspace`。",
        ],
    },
    {
        "id": "posters/gemini-poster",
        "category": "posters",
        "slug": "gemini-poster",
        "name_zh": "gemini 现代极简学术海报模板",
        "name_en": "Gemini Academic Poster",
        "tagline_zh": "基于 beamerposter 的现代大气 A0 学术会议海报，内置 16+ 高校配色",
        "tagline_en": "Modern A0 landscape conference poster theme with 16+ university palettes",
        "description_zh": "由 Anish Athalye 打造的极简学术海报模板，抛弃传统圆角框堆砌，采用清爽的顶栏标题 + 三栏网格 + 留白分割线 + 柔和提示框，并内置 MIT、KIT、Rochester、Bristol 等十余套配色主题。",
        "description_en": "A clean, modern alternative to cluttered academic posters. Features a bold banner header, crisp 3-column grid, subtle callout boxes, and over 16 built-in university color themes (MIT, KIT, Warwick, etc.).",
        "lang": "en",
        "engine": "LuaLaTeX",
        "license": "MIT",
        "origin": "github",
        "author": "Anish Athalye",
        "upstream_url": "https://github.com/anishathalye/gemini",
        "stars": 1289,
        "entry": "poster.tex",
        "cls_file": "beamerthemegemini.sty",
        "work_dir": ".",
        "compile_cmd": "latexmk -lualatex poster.tex",
        "manual_cmd": "lualatex poster.tex && lualatex poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "A0", "beamerposter", "多配色", "会议", "MIT"],
        "highlights_zh": [
            "现代极简学术审美，在顶会海报展区（NeurIPS/CVPR/ICML 等）辨识度极高",
            "`colorthemes/` 内置 **16+ 套现成配色主题**，一行命令换肤",
            "标准 A0 横版尺寸（`120cm × 84cm`），轻松适配印刷厂出图",
            "MIT 协议，LuaLaTeX 原生编译，完美兼容矢量 TikZ / pgfplots 图表",
        ],
        "highlights_en": [
            "Clean, contemporary aesthetic that stands out at major conferences",
            "Ships with **16+ color themes** under `colorthemes/` for one-line restyling",
            "Standard A0 landscape dimensions ready for print shops",
            "MIT licensed with native LuaLaTeX + TikZ/pgfplots vector support",
        ],
        "options_table": [
            ("`\\usecolortheme{...}`", "`gemini`/`mit`/`kit`/`rochester` 等", "`gemini`", "切换配色方案"),
            ("`size`", "`a0` / `a1` / `customwidth=...`", "`a0`", "在 `beamerposter` 选项中调整物理尺寸"),
        ],
        "ai_tips_zh": [
            "必须使用 **LuaLaTeX** 编译（`latexmk -lualatex poster.tex`）。",
            "使用三栏 `columns` 布局时，确保栏宽比例之和留出适当 `\\sepwidth` 间隙，避免左右贴边。",
            "如需竖版海报，将 `beamerposter` 的 `orientation=landscape` 改为 `orientation=portrait` 并改为双栏。",
        ],
        "troubleshooting_zh": [
            "**海报字体偏小**：通过 `scale=1.2`（`beamerposter` 选项）整体等比缩放字号。",
        ],
    },
    {
        "id": "homework-exams/latex-homework",
        "category": "homework-exams",
        "slug": "latex-homework",
        "name_zh": "latex-homework 经典课程作业模板",
        "name_en": "LaTeX Homework Template",
        "tagline_zh": "清晰规范的理工科课程作业、证明题与解答单文件模板",
        "tagline_en": "Clean single-file LaTeX template for STEM homework and problem sets",
        "description_zh": "GitHub 上广受欢迎的轻量课程作业模板（MIT 协议），自带大气的封面标题页、自动页眉页脚、结构化的 `homeworkProblem` 与解答环境，支持插图与多步公式推导。",
        "description_en": "A popular MIT-licensed single-file template for university problem sets, featuring a clean cover page, automatic running headers/footers, numbered problem environments, and multi-step proof/math examples.",
        "lang": "en",
        "engine": "pdfLaTeX",
        "license": "MIT",
        "origin": "github",
        "author": "Josh Davis (jdavis)",
        "upstream_url": "https://github.com/jdavis/latex-homework-template",
        "stars": 1211,
        "entry": "homework.tex",
        "cls_file": "单文件（基于 article）",
        "work_dir": ".",
        "compile_cmd": "latexmk -pdf homework.tex",
        "manual_cmd": "pdflatex homework.tex && pdflatex homework.tex",
        "compile_status": "verified",
        "tags": ["作业", "习题", "数学", "单文件", "pdfLaTeX", "MIT"],
        "highlights_zh": [
            "单文件极简架构，修改顶部课程名、作业编号、姓名与截止日期即可交作业",
            "每道题目支持自定义题号（跳过教材中未布置的题）与自动换页",
            "内置 `\\part` 小问环境与丰富的微积分/线性代数推导范例",
            "MIT 协议，编译仅需 **0.8 秒**",
        ],
        "highlights_en": [
            "Single-file structure—edit course, assignment number, due date, and name at the top",
            "Supports arbitrary problem numbering matching textbook assignments",
            "Built-in multi-part problem helpers and math derivation examples",
            "MIT licensed and compiles in **0.8 seconds**",
        ],
        "options_table": [
            ("`\\hmwkTitle`", "文本", "`Homework\\ #2`", "作业标题"),
            ("`\\hmwkClass`", "文本", "`Calculus`", "课程名称"),
            ("`\\hmwkDueDate`", "文本", "日期", "截止时间"),
            ("`\\hmwkAuthorName`", "文本", "姓名", "学生姓名"),
        ],
        "ai_tips_zh": [
            "使用 **pdfLaTeX** 编译；如需写中文作业，将 `\\documentclass{article}` 替换为 `ctexart` 并改用 XeLaTeX。",
            "用 `\\begin{homeworkProblem}[Problem N]` 可以手动指定任意题号。",
        ],
        "troubleshooting_zh": [
            "**缺少 `images/` 示例图**：删掉示例中的图片引用或替换为自己的图片路径即可。",
        ],
    },
    {
        "id": "homework-exams/exam-zh",
        "category": "homework-exams",
        "slug": "exam-zh",
        "name_zh": "exam-zh 中文标准试卷模板",
        "name_en": "exam-zh (Chinese Exam Class)",
        "tagline_zh": "高度还原国内高考/期末标准排版的中文试卷与答题排版宏包",
        "tagline_en": "Standardized Chinese exam paper LaTeX class modeled on Gaokao layouts",
        "description_zh": "采用现代 LaTeX3 开发的中文试卷模板（`exam-zh.cls`），自带“绝密★启用前”卷头、注意事项、自动对齐选择题选项、填空横线、解答题分值标注、带圈数字与试卷密封线支持。",
        "description_en": "A modern LaTeX3 class designed for Chinese exams and quizzes, featuring authentic exam headers, aligned multiple-choice options, fill-in-the-blank rules, scoring markers, and circled numbering.",
        "lang": "zh",
        "engine": "XeLaTeX",
        "license": "LPPL-1.3c",
        "origin": "github",
        "author": "xkwxdyy",
        "upstream_url": "https://github.com/xkwxdyy/exam-zh",
        "stars": 59,
        "entry": "example-single.tex",
        "cls_file": "exam-zh.cls",
        "work_dir": ".",
        "compile_cmd": "latexmk -xelatex example-single.tex",
        "manual_cmd": "xelatex example-single.tex && xelatex example-single.tex",
        "compile_status": "verified",
        "tags": ["试卷", "高考", "中文", "选择题", "LaTeX3", "LPPL"],
        "highlights_zh": [
            "高度还原国内高考与高校期末考卷的卷头、字体层级、页码与注意事项格式",
            "智能 `choices` 选择题环境：根据选项长度自动排成 1/2/4 列",
            "内置 `\\fillin` 填空横线、解答题自动分值统计与参考答案/解析开关",
            "同时附带单栏 `example-single.tex` 与双栏/多栏 `example-multiple.tex` 示例",
        ],
        "highlights_en": [
            "Authentic Chinese standardized exam headers, typography, and instructions",
            "Smart `choices` environment that auto-arranges options into 1, 2, or 4 columns",
            "Built-in `\\fillin` blanks, scoring markers, and toggleable solution keys",
            "Ships with both single-column (`example-single.tex`) and multi-column demos",
        ],
        "options_table": [
            ("`solution`", "`show-stay` / `hide`", "默认", "控制是否输出参考答案与解析"),
            ("`font`", "`mac` / `windows` / `fandol`", "自动", "中文字体方案"),
        ],
        "ai_tips_zh": [
            "必须使用 **XeLaTeX** 编译。",
            "选择题统一用 `\\begin{choices} \\item ... \\end{choices}`，勿手工敲空格对齐选项。",
            "生成试卷时建议同步保留 `\\begin{solution}...\\end{solution}` 方便一键导出教师答案卷与学生空白卷。",
        ],
        "troubleshooting_zh": [
            "**总页数或题号显示异常**：运行两遍 `xelatex` 以刷新交叉引用与题号计数器。",
        ],
    },
]

def build_template_readme(t, prev_info, commit_info):
    cat = next(c for c in CATEGORIES if c["id"] == t["category"])
    sha_short = commit_info.get("commit", "")[:8] if commit_info else ""
    upstream_line = (
        "本仓库原创模板（用户本地收集）"
        if t["origin"] == "original"
        else f"[{t['upstream_url'].replace('https://github.com/', '')}]({t['upstream_url']})"
        + (f" (`{sha_short}`)" if sha_short else "")
    )
    status_badge = (
        "✅ 本地编译通过（`rc=0`）"
        if t["compile_status"] == "verified"
        else "⚠️ 上游依赖 `fontawesome6`（详见下方环境说明；仓库附带上游预编译 PDF）"
    )
    opts_rows = "\n".join(
        f"| {a} | {b} | {c} | {d} |" for a, b, c, d in t["options_table"]
    )
    ai_bullets = "\n".join(f"- {tip}" for tip in t["ai_tips_zh"])
    faq_bullets = "\n".join(f"- {f}" for f in t["troubleshooting_zh"])
    pages = prev_info["total_pages"]

    return f"""# {t['name_zh']} — 使用与编译指南

> **English Title**: {t['name_en']}  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票]({PAGES_URL})

{t['description_zh']}

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | {cat['icon']} {cat['name_zh']}（{cat['name_en']}） |
| **语言支持** | `{t['lang']}` |
| **推荐编译引擎** | **{t['engine']}** |
| **主入口文件** | `{t['entry']}` |
| **核心类/样式** | `{t['cls_file']}` |
| **示例页数** | {pages} 页 |
| **开源协议** | `{t['license']}` |
| **作者 / 来源** | {t['author']} · {upstream_line} |
| **本地编译状态** | {status_badge} |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd {t['id']}{('/' + t['work_dir']) if t['work_dir'] != '.' else ''}
{t['compile_cmd']}
```

### 方式二：手动分步编译

```bash
cd {t['id']}{('/' + t['work_dir']) if t['work_dir'] != '.' else ''}
{t['manual_cmd']}
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`{t['engine'].lower()}` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
{opts_rows}

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

{ai_bullets}
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `{t['license']}`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

{faq_bullets}

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览]({PAGES_URL})**
"""


def build_showcase_readme(t, prev_info):
    cat = next(c for c in CATEGORIES if c["id"] == t["category"])
    hl_zh = "\n".join(f"- {h}" for h in t["highlights_zh"])
    hl_en = "\n".join(f"- {h}" for h in t["highlights_en"])

    mod_sections = []
    for idx, p in enumerate(prev_info["previews"], start=1):
        mod_type = "局部模块特写" if p.get("is_crop") else f"第 {p['page']} 页预览"
        mod_sections.append(
            f"""### {idx}. {p['label_zh']}（{p['label_en']}）

> 对应来源：{mod_type} · 分辨率：{p['width']}×{p['height']}

![{p['label_zh']}](./previews/{p['stem']}.png)
"""
        )
    mods_md = "\n---\n\n".join(mod_sections)

    return f"""# {t['name_zh']} — 模块截图与特点展示

> **English Title**: {t['name_en']}  
> **快速跳转**：[📖 使用与 AI 编译指南 (`README.md`)](./README.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票]({PAGES_URL})

![封面预览](./previews/{prev_info['previews'][0]['stem']}.png)

---

## 核心亮点与设计特点

### 中文说明
{hl_zh}

### English Highlights
{hl_en}

**推荐场景**：{cat['name_zh']}（`{', '.join(t['tags'])}`） · **引擎**：`{t['engine']}` · **协议**：`{t['license']}`

---

## 各模块高清截图

以下截图全部由真实编译输出的 PDF（`{prev_info['pdf']}`，共 {prev_info['total_pages']} 页）通过 PyMuPDF 渲染生成：

{mods_md}

---

## 如何使用本模板？

请前往 👉 **[`README.md`（完整编译命令、参数表与 AI 改写规范）](./README.md)**。  
如果这个模板帮到了你，欢迎在 **[GitHub Pages 模板站]({PAGES_URL})** 为它投票点赞 👍！
"""


def build_root_readme(catalog):
    total_tpl = len(catalog)
    total_cats = len(CATEGORIES)
    total_shots = sum(len(t["previews"]) for t in catalog)

    # Bilingual category sections
    zh_tables = []
    en_tables = []
    for cat in CATEGORIES:
        items = [t for t in catalog if t["category"] == cat["id"]]
        if not items:
            continue
        rows_zh = []
        rows_en = []
        for t in items:
            cover = t["previews"][0]["png"]
            status = "✅" if t["compile_status"] == "verified" else "⚠️"
            rows_zh.append(
                f"| <img src=\"{cover}\" width=\"110\" alt=\"{t['name_zh']}\"/> "
                f"| **{t['name_zh']}**<br/><sub>{t['tagline_zh']}</sub> "
                f"| `{t['engine']}` | `{t['license']}` | {status} "
                f"| [📖 使用/AI指南](./{t['id']}/README.md)<br/>[🖼️ 模块截图](./{t['id']}/README_SHOWCASE.md) |"
            )
            rows_en.append(
                f"| <img src=\"{cover}\" width=\"110\" alt=\"{t['name_en']}\"/> "
                f"| **{t['name_en']}**<br/><sub>{t['tagline_en']}</sub> "
                f"| `{t['engine']}` | `{t['license']}` | {status} "
                f"| [📖 Guide](./{t['id']}/README.md)<br/>[🖼️ Showcase](./{t['id']}/README_SHOWCASE.md) |"
            )
        zh_tables.append(
            f"### {cat['icon']} {cat['name_zh']}（{len(items)}）\n\n"
            "| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |\n"
            "| :---: | --- | :---: | :---: | :---: | :---: |\n"
            + "\n".join(rows_zh)
        )
        en_tables.append(
            f"### {cat['icon']} {cat['name_en']} ({len(items)})\n\n"
            "| Preview | Template | Engine | License | Build | Docs |\n"
            "| :---: | --- | :---: | :---: | :---: | :---: |\n"
            + "\n".join(rows_en)
        )

    zh_dir_md = "\n\n".join(zh_tables)
    en_dir_md = "\n\n".join(en_tables)

    return f"""# 📚 Awesome LaTeX Templates Hub · 精选开源 LaTeX 模板库

<div align="center">

**精选 {total_tpl} 套高质量 LaTeX 模板 · {total_cats} 大分类 · {total_shots} 张真实编译模块截图 · 双 README（人类/AI 编译指南 + 截图展示）**

[![GitHub Pages](https://img.shields.io/badge/🌐_GitHub_Pages-可视化浏览与投票-2563eb?style=for-the-badge)]({PAGES_URL})
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge)](./LICENSE)
[![Templates](https://img.shields.io/badge/Templates-{total_tpl}-f59e0b?style=for-the-badge)](#模板总目录)
[![Screenshots](https://img.shields.io/badge/Previews-{total_shots}_PNGs-8b5cf6?style=for-the-badge)](#模板总目录)

**[🇨🇳 中文说明](#中文说明)** · **[🇺🇸 English Documentation](#english-documentation)** · **[🌐 在线可视化检索与排行榜]({PAGES_URL})**

</div>

---

<a id="中文说明"></a>
## 🇨🇳 中文说明

这是一个面向**人类研究者/学生与 AI Agent** 的精选开源 LaTeX 模板集合仓库。所有模板均已分类整理、本地验证编译并生成真实 PDF 模块截图；**每个模板目录都配备两份独立文档**：

1. **`README.md`**：完整的编译命令、文档类选项、目录结构、AI 改写防踩坑规范与常见问题排查。
2. **`README_SHOWCASE.md`**：高清封面与各个核心模块（目录、例题框、公式、三线表、旁注、幻灯片、简历分区等）的真实渲染截图与亮点总结。

同时提供 **[GitHub Pages 可视化模板库]({PAGES_URL})**，支持按分类/引擎/语言/协议检索、预览各模块高清轮播图、一键复制编译命令，并基于 **GitHub Issues Reactions（👍）** 提供真实共享的模板投票与热门排行榜！

### 目录结构

```text
latex-templates-hub/
├── books/              # 📘 书籍与教材（含原创「经典力学（高显）风格教材模板」）
├── thesis/             # 🎓 学位论文（ThuThesis / ustcthesis）
├── papers/             # 📄 学术论文与预印本（arxiv-style / ElegantPaper）
├── slides/             # 🎞️ 演示文稿 Beamer（Moloch / SJTUBeamer / THU-Beamer）
├── notes/              # 📝 笔记与讲义（ElegantNote）
├── resumes/            # 👤 简历（Awesome-CV / billryan / sb2nov）
├── posters/            # 🖼️ 学术海报（gemini）
├── homework-exams/     # 📐 作业与试卷（latex-homework / exam-zh）
├── catalog/            # 结构化 JSON 元数据与编译/截图清单
├── docs/               # GitHub Pages 静态可视化站点（含投票榜单）
├── scripts/            # 截图渲染与文档生成自动化脚本
├── LICENSE             # 仓库主体 MIT 协议
└── THIRD_PARTY_LICENSES.md  # 第三方开源模板协议与致谢清单
```

<a id="模板总目录"></a>
### 模板总目录

> 状态说明：`✅` 表示已在本地 TeX Live 2025 完整编译通过（`rc=0`）；`⚠️` 表示需额外安装 `fontawesome6`（仓库已保留上游高清预编译 PDF 与截图）。

{zh_dir_md}

### 快速开始

```bash
# 克隆仓库
git clone {REPO_URL}.git
cd {REPO_NAME}

# 进入任意模板目录查看使用指南并编译（示例：高显经典力学教材模板）
cd books/gaoxian-classical-mechanics
latexmk
```

### 协议说明

本仓库的编排结构、脚本、双语文档、GitHub Pages 站点及原创模板 `books/gaoxian-classical-mechanics` 采用 **[MIT 协议](./LICENSE)**。各第三方开源模板保留其各自原始开源协议（LPPL-1.3c / MIT / Apache-2.0 / CC-BY-SA-4.0），详见 **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)** 与各模板目录下的 `LICENSE` 文件。

---

<a id="english-documentation"></a>
## 🇺🇸 English Documentation

**Awesome LaTeX Templates Hub** is a curated, categorized collection of **{total_tpl} high-quality open-source LaTeX templates** across **{total_cats} categories**, locally built and verified with **{total_shots} rendered module screenshots**.

Every single template directory ships with **two dedicated README files**:

1. **`README.md`** — Complete human- and **AI-agent-friendly** build guide (engine, one-line & manual compile commands, class options, editing conventions, and troubleshooting).
2. **`README_SHOWCASE.md`** — Visual showcase featuring highlights and high-resolution rendered screenshots of every core module (cover, TOC, equations, tables, margin notes, slides, resume blocks, poster columns, etc.).

Explore, filter, preview, and **vote for your favorite templates** on the **[Interactive GitHub Pages Site]({PAGES_URL})** (powered by live GitHub Issues 👍 reactions with zero external backend).

### Template Directory

> Status legend: `✅` verified local build (`rc=0` on TeX Live 2025); `⚠️` requires an extra package (`fontawesome6`, upstream compiled PDFs included for preview).

{en_dir_md}

### Quick Start

```bash
git clone {REPO_URL}.git
cd {REPO_NAME}

# Build any template (e.g., arXiv-style preprint)
cd papers/arxiv-style
latexmk -pdf template.tex
```

### License & Attribution

This repository's curation, scripts, bilingual documentation, GitHub Pages site, and original template (`books/gaoxian-classical-mechanics`) are released under the **[MIT License](./LICENSE)**. Third-party templates remain under their respective upstream open-source licenses (`LPPL-1.3c`, `MIT`, `Apache-2.0`, `CC-BY-SA-4.0`). See **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)** for full attribution and commit SHAs.

---

<div align="center">
  <sub>Built with TeX Live, PyMuPDF & GitHub Pages · Star & vote for your favorite templates! ⭐</sub>
</div>
"""


def build_third_party_licenses(catalog, commits):
    rows = []
    for t in catalog:
        c = commits.get(t["id"], {})
        sha = c.get("commit", "—")[:10] if c else "original"
        src = "Original local template" if t["origin"] == "original" else f"[{t['upstream_url']}]({t['upstream_url']})"
        rows.append(f"| `{t['id']}` | {t['author']} | `{t['license']}` | `{sha}` | {src} |")
    return """# Third-Party Licenses & Attribution · 第三方协议与致谢

The curation, directory layout, build & preview scripts, bilingual READMEs, GitHub Pages site, and the original template `books/gaoxian-classical-mechanics` are licensed under the **[MIT License](./LICENSE)**.

Each collected third-party template remains under its own upstream open-source license listed below. Please respect the corresponding license terms (especially LPPL-1.3c file renaming rules if you redistribute modified `.cls`/`.sty` files, and CC-BY-SA-4.0 attribution/share-alike for `moloch`).

| Template Path | Upstream Author | License | Upstream Commit | Source |
| --- | --- | :---: | :---: | --- |
""" + "\n".join(rows) + "\n"


def main():
    commits = json.load(open(os.path.join(BASE, "catalog", "upstream_commits.json"), encoding="utf-8"))
    previews = json.load(open(os.path.join(BASE, "catalog", "previews_manifest.json"), encoding="utf-8"))
    compile_rep = json.load(open(os.path.join(BASE, "catalog", "compile_report.json"), encoding="utf-8"))

    catalog = []
    for t in TEMPLATES:
        tid = t["id"]
        prev_info = previews[tid]
        commit_info = commits.get(tid)
        build_info = compile_rep.get(tid, {})

        # Write template README.md
        t_dir = os.path.join(BASE, tid)
        with open(os.path.join(t_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(build_template_readme(t, prev_info, commit_info))

        # Write template README_SHOWCASE.md
        with open(os.path.join(t_dir, "README_SHOWCASE.md"), "w", encoding="utf-8") as f:
            f.write(build_showcase_readme(t, prev_info))

        entry = dict(t)
        entry["pages"] = prev_info["total_pages"]
        entry["pdf"] = prev_info["pdf"]
        entry["previews"] = prev_info["previews"]
        entry["cover_webp"] = prev_info["previews"][0]["webp"]
        entry["cover_png"] = prev_info["previews"][0]["png"]
        entry["readme_url"] = f"{REPO_URL}/blob/main/{tid}/README.md"
        entry["showcase_url"] = f"{REPO_URL}/blob/main/{tid}/README_SHOWCASE.md"
        entry["folder_url"] = f"{REPO_URL}/tree/main/{tid}"
        entry["upstream_commit"] = commit_info.get("commit", "") if commit_info else ""
        entry["build_time_s"] = build_info.get("time_s")
        entry["vote_issue_number"] = None  # filled automatically after creating GitHub Issues
        catalog.append(entry)

    # Write catalog/templates.json and docs/data/templates.json
    cat_payload = {
        "repo_owner": REPO_OWNER,
        "repo_name": REPO_NAME,
        "repo_url": REPO_URL,
        "pages_url": PAGES_URL,
        "categories": CATEGORIES,
        "templates": catalog,
    }
    with open(os.path.join(BASE, "catalog", "templates.json"), "w", encoding="utf-8") as f:
        json.dump(cat_payload, f, indent=2, ensure_ascii=False)

    os.makedirs(os.path.join(BASE, "docs", "data"), exist_ok=True)
    with open(os.path.join(BASE, "docs", "data", "templates.json"), "w", encoding="utf-8") as f:
        json.dump(cat_payload, f, indent=2, ensure_ascii=False)

    # Write root bilingual README.md
    with open(os.path.join(BASE, "README.md"), "w", encoding="utf-8") as f:
        f.write(build_root_readme(catalog))

    # Write THIRD_PARTY_LICENSES.md
    with open(os.path.join(BASE, "THIRD_PARTY_LICENSES.md"), "w", encoding="utf-8") as f:
        f.write(build_third_party_licenses(catalog, commits))

    print(f"Generated docs for {len(catalog)} templates across {len(CATEGORIES)} categories.")

if __name__ == "__main__":
    main()
