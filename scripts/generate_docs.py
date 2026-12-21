#!/usr/bin/env python3
"""Generate catalog/templates.json, zero-emoji dual READMEs per template,
bilingual root README.md, and THIRD_PARTY_LICENSES.md for all 39 templates.
"""
import json
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_OWNER = "SuiYueMengHen"
REPO_NAME = "latex-templates-hub"
REPO_URL = f"https://github.com/{REPO_OWNER}/{REPO_NAME}"
PAGES_URL = f"https://{REPO_OWNER.lower()}.github.io/{REPO_NAME}/"

# Zero emojis in categories — icon field stores an SVG icon key used by GitHub Pages
CATEGORIES = [
    {"id": "slides", "icon": "presentation", "name_zh": "演示文稿 (Beamer)", "name_en": "Beamer Slides"},
    {"id": "thesis", "icon": "graduation", "name_zh": "学位论文", "name_en": "Theses & Dissertations"},
    {"id": "books", "icon": "book", "name_zh": "书籍与教材", "name_en": "Books & Textbooks"},
    {"id": "papers", "icon": "file-text", "name_zh": "学术论文与预印本", "name_en": "Papers & Preprints"},
    {"id": "resumes", "icon": "user", "name_zh": "简历与 CV", "name_en": "Resumes & CVs"},
    {"id": "posters", "icon": "layout", "name_zh": "学术海报", "name_en": "Academic Posters"},
    {"id": "notes", "icon": "edit", "name_zh": "笔记与讲义", "name_en": "Notes & Handouts"},
    {"id": "homework-exams", "icon": "check-square", "name_zh": "作业与试卷", "name_en": "Homework & Exams"},
    {"id": "diagrams", "icon": "layers", "name_zh": "科研绘图与 TikZ", "name_en": "Diagrams & TikZ"},
]

# Full 39-template metadata. Every non-original entry includes exact upstream_url.
TEMPLATES = [
    # --- BOOKS (5) ---
    {
        "id": "books/gaoxian-classical-mechanics",
        "category": "books", "slug": "gaoxian-classical-mechanics",
        "name_zh": "经典力学（高显）风格教材模板",
        "name_en": "Gaoxian Classical Mechanics Textbook",
        "tagline_zh": "复刻科学出版社《经典力学》版面风格的物理教材模板",
        "tagline_en": "Science Press style Chinese physics textbook class on ctexbook",
        "description_zh": "基于 ctexbook 原创制作的中文科技教材模板（gaoxian-cm.cls），还原科学出版社《经典力学》的版面几何、字体体系、页眉页码、章节层次、浅灰徽章跨页例题框、框选核心公式、按页带圈脚注与章末习题排版。",
        "description_en": "An original Chinese STEM textbook class (gaoxian-cm.cls) built on ctexbook, recreating the layout geometry, typography, headers, breakable example boxes, boxed key equations, circled footnotes, and chapter exercises of Science Press textbooks.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "original",
        "author": "SuiYueMengHen", "upstream_url": REPO_URL, "stars": 0,
        "entry": "main.tex", "cls_file": "gaoxian-cm.cls", "work_dir": ".",
        "compile_cmd": "latexmk", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["教材", "物理", "科学出版社", "中文", "ctexbook", "原创"],
        "highlights_zh": [
            "严格复刻科学出版社科技教材版心、页眉页脚与章节标题层次",
            "内置 example 浅灰徽章跨页例题框、exercises 章末习题与 \\keyeq 框选核心公式",
            "符合 GB/T 3102 物理量符号规范：\\dd、\\ee、\\ii、\\vv、\\dv、\\pdv、\\fdv",
            "支持 fontset=auto/mac/fandol 自动字体回退",
            "支持 period=dot/circle 切换实心圆点句号或空心句号",
        ],
        "highlights_en": [
            "Reproduces Science Press textbook margins, headers, footers, and heading hierarchy",
            "Breakable example boxes, exercises lists, and boxed equations (\\keyeq, keyalign)",
            "GB/T 3102 physics macros: \\dd, \\ee, \\ii, \\vv, \\dv, \\pdv, \\fdv",
            "Automatic font fallback via fontset=auto/mac/fandol",
            "Switch period style between dot and circle via period=dot/circle",
        ],
        "options_table": [
            ("fontset", "auto / mac / fandol", "auto", "macOS 宋黑体或 Fandol 字体"),
            ("period", "dot / circle", "dot", "科技书实心圆点或标准空心句号"),
            ("openany / openright", "-", "openany", "章起始页奇偶规则"),
            ("colorlinks", "false / true", "false", "纯黑印刷风或彩色超链接"),
        ],
        "ai_tips_zh": [
            "必须使用 XeLaTeX 编译，切勿切换到 pdfLaTeX。",
            "保留 gaoxian-cm.cls 物理宏：微分用 \\dd、自然底数用 \\ee、虚数单位用 \\ii、矢量用 \\vv{F}。",
            "非 macOS 环境请传入 \\documentclass[fontset=fandol]{gaoxian-cm}。",
            "三线表表头统一用 \\gxth{列名}，表身启用 \\gxtablefont。",
        ],
        "troubleshooting_zh": [
            "非 macOS 字体缺失：指定 fontset=fandol。",
            "目录或公式编号未更新：连续运行两遍 xelatex 或使用 latexmk。",
        ],
    },
    {
        "id": "books/cntextbook",
        "category": "books", "slug": "cntextbook",
        "name_zh": "cntextbook 中文理工教材模板",
        "name_en": "cntextbook",
        "tagline_zh": "基于 ctexbook 的现代中文教材模板，支持 B5/A4 与 TikZ 封面",
        "tagline_en": "Modern Chinese textbook template with B5/A4 sizing and TikZ cover",
        "description_zh": "轻量级中文高校教材/讲义模板（cntextbook.cls），支持 B5/A4 版心切换、TikZ 矢量封面、按章编号的定理与证明环境、以及清晰简洁的参考文献列表。",
        "description_en": "A clean XeLaTeX template for Chinese textbooks built on ctexbook, offering B5/A4 paper options, TikZ vector cover, chapter-based theorem numbering, and concise bibliography layout.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "SuiYueMengHen", "upstream_url": "https://github.com/SuiYueMengHen/cntextbook", "stars": 1,
        "entry": "main.tex", "cls_file": "cntextbook.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["教材", "中文", "TikZ封面", "B5", "A4", "MIT"],
        "highlights_zh": [
            "MIT 协议，代码极其精简（约 224 KB），适合直接二开定制课程讲义",
            "内置 TikZ 几何矢量封面，无需外部图片素材",
            "支持定理、定义、例题与证明按章自动编号",
            "支持 B5（教材印刷）与 A4（打印分发）版面切换",
        ],
        "highlights_en": [
            "MIT licensed and ultra-compact (~224 KB), easy to customize for course texts",
            "Built-in TikZ geometric vector cover requiring no raster images",
            "Chapter-based numbering for theorems, definitions, examples, and proofs",
            "Supports both B5 textbook and A4 handout paper formats",
        ],
        "options_table": [
            ("paper", "b5 / a4", "b5", "纸张规格"),
            ("fontset", "auto / mac / fandol", "auto", "中文字体方案"),
        ],
        "ai_tips_zh": [
            "必须使用 XeLaTeX 编译。",
            "章节正文保持简洁结构，数学定理优先复用类文件已定义的环境。",
        ],
        "troubleshooting_zh": [
            "封面几何元素偏移：运行两遍 xelatex 以确保 TikZ remember picture 定位完成。",
        ],
    },
    {
        "id": "books/elegantbook",
        "category": "books", "slug": "elegantbook",
        "name_zh": "ElegantBook 优雅书籍模板",
        "name_en": "ElegantBook",
        "tagline_zh": "中文社区极具代表性的中英双语书籍与讲义模板",
        "tagline_en": "Refined bilingual LaTeX book template with 5 color themes",
        "description_zh": "由 ElegantLaTeX 团队维护的经典书籍模板，内置五套配色主题（green/cyan/blue/gray/black）、fancy/simple 两种定理框模式、封面定制与中英文双模式。",
        "description_en": "One of the most widely adopted Chinese/English book templates from ElegantLaTeX, featuring 5 color themes, fancy/simple theorem boxes, cover customization, and CN/EN switching.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "ElegantLaTeX", "upstream_url": "https://github.com/ElegantLaTeX/ElegantBook", "stars": 2665,
        "entry": "elegantbook-cn.tex", "cls_file": "elegantbook.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex elegantbook-cn.tex",
        "manual_cmd": "xelatex elegantbook-cn.tex && biber elegantbook-cn && xelatex elegantbook-cn.tex",
        "compile_status": "verified",
        "tags": ["书籍", "教材", "双语", "多主题", "定理框", "LPPL"],
        "highlights_zh": [
            "提供 green / cyan / blue / gray / black 五套配色主题",
            "基于 tcolorbox 的 theorem / definition / lemma / example 等完整数学环境",
            "附带 elegantbook-cn.tex 与 elegantbook-en.tex 双版本示例",
            "支持 pad / normal 设备尺寸与 biblatex 文献管理",
        ],
        "highlights_en": [
            "Five built-in color themes: green, cyan, blue, gray, and black",
            "tcolorbox-powered theorem, definition, lemma, and example environments",
            "Ships with both Chinese and English starter files",
            "Supports pad/normal sizing and biblatex bibliographies",
        ],
        "options_table": [
            ("lang", "cn / en", "en", "语言与标点引导词"),
            ("color", "green/cyan/blue/gray/black", "green", "主题配色"),
            ("mode", "fancy / simple", "fancy", "彩框或简洁定理样式"),
            ("device", "normal / pad", "normal", "纸张或平板比例"),
        ],
        "ai_tips_zh": [
            "中文版使用 XeLaTeX 编译 elegantbook-cn.tex。",
            "定理环境语法为 \\begin{theorem}{标题}{标签}，标签作为第二参数传入。",
            "遵守 LPPL-1.3c，若修改 elegantbook.cls 后再分发需重命名。",
        ],
        "troubleshooting_zh": [
            "引用显示问号：执行 biber elegantbook-cn 后再编译。",
        ],
    },
    {
        "id": "books/kaobook",
        "category": "books", "slug": "kaobook",
        "name_zh": "kaobook 旁注风格学术书籍模板",
        "name_en": "kaobook",
        "tagline_zh": "融合 Tufte 风格宽边栏旁注的学术书与讲义模板",
        "tagline_en": "Modern Tufte-inspired book and lecture-notes class with margin notes",
        "description_zh": "基于 KOMA-Script 的高级英文书籍模板，主打宽边栏旁注（sidenote/marginnote）、旁注图表、侧边引用（sidecite）、章节迷你目录、术语表与索引。",
        "description_en": "An advanced KOMA-Script class for textbooks and theses featuring wide margins for sidenotes, margin figures/tables, side citations, mini-TOCs, glossary, and index.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Federico Marotta", "upstream_url": "https://github.com/fmarotta/kaobook", "stars": 1132,
        "entry": "examples/documentation/main.tex", "cls_file": "kaobook.cls", "work_dir": "examples/documentation",
        "compile_cmd": "TEXINPUTS=\"$(pwd)/../..//:\" latexmk -pdf main.tex",
        "manual_cmd": "export TEXINPUTS=\"$(pwd)/../..//:\" && pdflatex main.tex && biber main && makeindex main && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["书籍", "Tufte", "旁注", "英文", "讲义", "LPPL"],
        "highlights_zh": [
            "Tufte 风格宽边栏：正文旁直接放置注释、图表与引用",
            "附带 minimal_book、minimal_report、machine_learning_project 等多套示例",
            "内置 kaotheorems、kaobiblio、glossary 与字母索引模块",
            "支持章节开篇迷你目录（Mini-TOC）",
        ],
        "highlights_en": [
            "Signature Tufte-style wide margin for sidenotes, figures, and citations",
            "Multiple examples: minimal_book, minimal_report, ML project, full docs",
            "Integrated theorem, bibliography, glossary, and index packages",
            "Chapter-level mini table of contents",
        ],
        "options_table": [
            ("open", "any / right / left", "right", "章节起始页奇偶规则"),
            ("secnumdepth", "整数", "1", "编号深度"),
        ],
        "ai_tips_zh": [
            "编译 examples/ 下示例时必须 export TEXINPUTS=\"$(pwd)/../..//:\"，否则找不到 kaobook.cls。",
            "新建项目推荐把 kaobook.cls 与 kao*.sty 复制到项目根目录。",
        ],
        "troubleshooting_zh": [
            "报错 kaobook.cls not found：设置 TEXINPUTS 包含仓库根目录后再执行 latexmk。",
        ],
    },
    {
        "id": "books/latex-mimosis",
        "category": "books", "slug": "latex-mimosis",
        "name_zh": "latex-mimosis 极简现代专著模板",
        "name_en": "latex-mimosis",
        "tagline_zh": "受排版圣经启发、极简优雅的 LuaLaTeX 专著与博士论文模板",
        "tagline_en": "Minimal, modern LuaLaTeX package for books and dissertations",
        "description_zh": "受 Robert Bringhurst《The Elements of Typographic Style》启发，留白舒适、线条克制，默认 LuaLaTeX + biblatex，适合英文专著、报告与博士论文。",
        "description_en": "Inspired by Bringhurst's typographic style principles, providing restrained styling, generous whitespace, and a clean LuaLaTeX + Biber workflow.",
        "lang": "en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Bastian Rieck", "upstream_url": "https://github.com/Pseudomanifold/latex-mimosis", "stars": 1244,
        "entry": "Thesis.tex", "cls_file": "mimosis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -lualatex Thesis.tex",
        "manual_cmd": "lualatex Thesis.tex && biber Thesis && lualatex Thesis.tex",
        "compile_status": "verified",
        "tags": ["专著", "博士论文", "极简", "英文", "LuaLaTeX", "MIT"],
        "highlights_zh": [
            "MIT 协议，代码极简清晰，便于二次修改",
            "舒适留白与微排版（microtype）默认配置",
            "内置多套名校标题页示例（ETH Zurich、Heidelberg）",
            "原生 LuaLaTeX + Biber 现代化工具链",
        ],
        "highlights_en": [
            "MIT licensed with an ultra-clean, hackable codebase",
            "Tuned margins, vertical rhythm, and microtype defaults",
            "Includes title page templates (ETH Zurich, Heidelberg)",
            "Modern LuaLaTeX + Biber workflow",
        ],
        "options_table": [
            ("fontspec", "OpenType 字体", "默认", "在 Thesis.tex 中按需取消注释切换字体"),
            ("biblatex", "biber", "默认", "维护 Thesis.bib 并运行 biber"),
        ],
        "ai_tips_zh": [
            "使用 LuaLaTeX 编译 Thesis.tex。",
            "正文章节拆分在 Sources/ 目录，按需 \\include 引入。",
        ],
        "troubleshooting_zh": [
            "字体警告：确认本机已安装取消注释的 OpenType 字体。",
        ],
    },

    # --- THESIS (7) ---
    {
        "id": "thesis/thuthesis",
        "category": "thesis", "slug": "thuthesis",
        "name_zh": "ThuThesis 清华大学学位论文模板",
        "name_en": "ThuThesis (Tsinghua)",
        "tagline_zh": "国内维护最成熟的本/硕/博学位论文 LaTeX 标杆模板",
        "tagline_en": "Flagship LaTeX thesis template for Tsinghua University",
        "description_zh": "清华大学 TUNA 协会维护的学位论文模板，涵盖中英封面、答辩委员会页、授权书、摘要、图表清单、符号说明、GB/T 7714 参考文献与附录。",
        "description_en": "Maintained by TUNA, supporting bachelor, master, doctoral, and postdoc theses with full formatting compliance and GB/T 7714 citations.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Tsinghua TUNA", "upstream_url": "https://github.com/tuna/thuthesis", "stars": 5515,
        "entry": "thuthesis-example.tex", "cls_file": "thuthesis.cls (由 thuthesis.ins 生成)", "work_dir": ".",
        "compile_cmd": "xetex thuthesis.ins && latexmk -xelatex thuthesis-example.tex",
        "manual_cmd": "xetex thuthesis.ins && xelatex thuthesis-example.tex && bibtex thuthesis-example && xelatex thuthesis-example.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "清华", "硕博", "GB/T 7714", "LPPL"],
        "highlights_zh": [
            "覆盖本科、学术/专业硕士、博士及博士后报告",
            "内置盲审模式、双面/单面打印与 BibTeX/BibLaTeX 切换",
            "规范的中英文封面、校徽矢量图、答辩决议页与符号表",
            "适合作为其他高校改造学位论文模板的工程参考",
        ],
        "highlights_en": [
            "Supports bachelor, master, doctor, and postdoc report formats",
            "Includes anonymous review mode and BibTeX/BibLaTeX switching",
            "Complete frontmatter: covers, logos, committee page, notation",
            "Reference architecture for Chinese university thesis classes",
        ],
        "options_table": [
            ("degree", "bachelor/master/doctor/postdoc", "master", "学位类型"),
            ("degree-type", "academic / professional", "academic", "学术或专业学位"),
            ("language", "chinese / english", "chinese", "论文主语言"),
        ],
        "ai_tips_zh": [
            "首次编译须先执行 xetex thuthesis.ins 生成 thuthesis.cls。",
            "论文元数据统一在 thusetup.tex 修改，正文位于 data/ 目录。",
        ],
        "troubleshooting_zh": [
            "找不到 thuthesis.cls：执行 xetex thuthesis.ins。",
        ],
    },
    {
        "id": "thesis/sjtuthesis",
        "category": "thesis", "slug": "sjtuthesis",
        "name_zh": "SJTUThesis 上海交通大学学位论文模板",
        "name_en": "SJTUThesis (SJTU)",
        "tagline_zh": "Apache-2.0 协议、开箱即用的上海交大本硕博论文模板",
        "tagline_en": "Apache-2.0 licensed SJTU bachelor, master, and doctoral thesis class",
        "description_zh": "由 SJTUG 维护的高星学位论文模板（近 4000 星），结构清晰、支持本硕博及开题报告，配置集中于 setup.tex，编译稳定流畅。",
        "description_en": "Maintained by SJTUG with nearly 4,000 stars, supporting bachelor, master, and doctoral dissertations with centralized setup.tex configuration.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "SJTUG", "upstream_url": "https://github.com/sjtug/SJTUThesis", "stars": 3928,
        "entry": "main.tex", "cls_file": "sjtuthesis (TeX Live 内置或源码)", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && biber main && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "交大", "硕博", "Apache-2.0", "高星"],
        "highlights_zh": [
            "Apache-2.0 协议，清晰易扩展",
            "仓库极轻量（约 292 KB），直接调用 TeX Live 内置 sjtuthesis 宏包",
            "完整的封面、原创性声明、中英摘要、公式与个人简历页",
            "配置统一在 setup.tex，适合 AI 批量填写元数据",
        ],
        "highlights_en": [
            "Apache-2.0 licensed and easy to adapt",
            "Ultra-lightweight repository (~292 KB) using standard sjtuthesis package",
            "Full covers, declaration, bilingual abstracts, math, and author CV",
            "Centralized setup.tex configuration",
        ],
        "options_table": [
            ("type", "bachelor/master/doctor", "master", "学位类型"),
            ("lang", "zh / en", "zh", "论文语言"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译 main.tex。",
            "元数据在 setup.tex 中维护，请勿修改宏包核心命令。",
        ],
        "troubleshooting_zh": [
            "提示缺少 sjtuthesis.cls：执行 tlmgr install sjtuthesis。",
        ],
    },
    {
        "id": "thesis/zjuthesis",
        "category": "thesis", "slug": "zjuthesis",
        "name_zh": "zjuthesis 浙江大学学位论文模板",
        "name_en": "zjuthesis (Zhejiang Univ.)",
        "tagline_zh": "MIT 协议、覆盖全学部与本科/硕博的浙大学位论文模板",
        "tagline_en": "MIT-licensed Zhejiang University thesis template for all degrees",
        "description_zh": "由 TheNetAdmin 维护的高星浙大毕业论文模板，支持本科设计、硕士、博士以及文献综述与开题考核表，MIT 协议方便二次定制。",
        "description_en": "Popular MIT-licensed thesis template for Zhejiang University supporting undergraduate, master, and doctoral degrees plus proposal review forms.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "TheNetAdmin", "upstream_url": "https://github.com/TheNetAdmin/zjuthesis", "stars": 3869,
        "entry": "zjuthesis.tex", "cls_file": "zjuthesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex zjuthesis.tex",
        "manual_cmd": "xelatex -output-directory=out zjuthesis.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "浙大", "本科", "硕博", "MIT", "高星"],
        "highlights_zh": [
            "MIT 协议，3800+ 星，持续适配浙大各学院格式细节",
            "包含承诺书、致谢、作者简历及文献综述/开题考核完整表格",
            "编译产物默认整齐输出至 out/ 目录，不污染源码",
        ],
        "highlights_en": [
            "MIT licensed with 3,800+ stars and active college-level support",
            "Includes pledge, acknowledgements, author CV, and proposal review pages",
            "Outputs compiled artifacts cleanly into out/",
        ],
        "options_table": [
            ("Degree", "undergraduate / graduate", "undergraduate", "学位级别"),
            ("Major", "cs / ee / 等", "默认", "学院专业配置"),
        ],
        "ai_tips_zh": [
            "主入口为 zjuthesis.tex，默认输出 PDF 位于 out/zjuthesis.pdf。",
            "使用 XeLaTeX 编译，个人信息在 config/ 或导言区修改。",
        ],
        "troubleshooting_zh": [
            "在根目录找不到 PDF：请查看 out/zjuthesis.pdf。",
        ],
    },
    {
        "id": "thesis/ustcthesis",
        "category": "thesis", "slug": "ustcthesis",
        "name_zh": "ustcthesis 中国科学技术大学学位论文模板",
        "name_en": "ustcthesis (USTC)",
        "tagline_zh": "现代 LaTeX3 架构、支持 unicode-math 的中科大学位论文模板",
        "tagline_en": "Modern LaTeX3 USTC thesis template with unicode-math",
        "description_zh": "USTC LUG 维护的本/硕/博学位论文模板，配置集中于 ustcsetup.tex，chapters/ 分章清晰，自带预编译好的 ustcthesis.cls。",
        "description_en": "Maintained by USTC LUG with centralized ustcsetup.tex, modular chapters/, unicode-math support, and prebuilt ustcthesis.cls.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "USTC LUG", "upstream_url": "https://github.com/ustctug/ustcthesis", "stars": 2142,
        "entry": "main.tex", "cls_file": "ustcthesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "中科大", "LaTeX3", "unicode-math", "LPPL"],
        "highlights_zh": [
            "内置现成的 ustcthesis.cls 与 GB/T 7714 引用样式，开箱即用",
            "清晰分离 ustcsetup.tex、chapters/ 与 references.bib",
            "完整展示外封面、中英扉页、摘要、清单与参考文献",
        ],
        "highlights_en": [
            "Ready to build with bundled ustcthesis.cls and GB/T 7714 styles",
            "Clean separation of metadata, chapters, and bibliography",
            "Full suite of front/back matter pages",
        ],
        "options_table": [
            ("degree", "bachelor/master/doctor", "doctor", "学位类型"),
            ("language", "chinese / english", "chinese", "论文语言"),
            ("bib-backend", "bibtex / biblatex", "bibtex", "参考文献后端"),
        ],
        "ai_tips_zh": [
            "元数据统一改 ustcsetup.tex，避免再加载 amssymb/bm 以防与 unicode-math 冲突。",
        ],
        "troubleshooting_zh": [
            "数学字体警告：建议安装 TeX Gyre Termes Math 或 XITS Math。",
        ],
    },
    {
        "id": "thesis/whu-thesis",
        "category": "thesis", "slug": "whu-thesis",
        "name_zh": "whu-thesis 武汉大学学位论文模板",
        "name_en": "whu-thesis (Wuhan Univ.)",
        "tagline_zh": "符合武汉大学最新排版规范的本/硕/博学位论文模板",
        "tagline_en": "Official-style LaTeX thesis class for Wuhan University",
        "description_zh": "由 WHUTUG 维护的武汉大学学位论文模板，提供分类号/密级/UDC 封面、英文扉页、原创性声明、中英摘要及规范的正文数学与参考文献排版。",
        "description_en": "Maintained by WHUTUG, providing Wuhan University compliant covers, bilingual title pages, originality declarations, abstracts, and formatted chapters.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "WHUTUG", "upstream_url": "https://github.com/whutug/whu-thesis", "stars": 1364,
        "entry": "demo.tex", "cls_file": "whu-thesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex demo.tex",
        "manual_cmd": "xelatex demo.tex && bibtex demo && xelatex demo.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "武汉大学", "硕博", "LPPL"],
        "highlights_zh": [
            "自带现成 whu-thesis.cls 与完整 31 页 demo.tex 示例",
            "规范包含中图分类号、UDC、学校代码 10486 与原创性声明",
            "5 秒内即可完成本地 XeLaTeX 编译",
        ],
        "highlights_en": [
            "Prebuilt whu-thesis.cls with a complete 31-page demo.tex",
            "Includes CLC, UDC, university code 10486, and declaration pages",
            "Fast local XeLaTeX builds in ~5 seconds",
        ],
        "options_table": [
            ("type", "bachelor/master/doctor", "master", "学位类型"),
            ("degree", "academic/professional", "academic", "学术或专业学位"),
        ],
        "ai_tips_zh": [
            "示例入口为 demo.tex，请使用 XeLaTeX 编译。",
        ],
        "troubleshooting_zh": [
            "中文字体提示缺失时请指定系统对应 fontset 参数。",
        ],
    },
    {
        "id": "thesis/fduthesis",
        "category": "thesis", "slug": "fduthesis",
        "name_zh": "fduthesis 复旦大学学位论文模板",
        "name_en": "fduthesis (Fudan Univ.)",
        "tagline_zh": "高规范性、设计优雅的复旦大学本硕博学位论文模板",
        "tagline_en": "Clean, compliant LaTeX thesis class for Fudan University",
        "description_zh": "由 stone-zeng 维护的复旦大学学位论文类，采用现代 LaTeX3 架构编写，附带完整的指导小组页、目录、插图/表格目录、符号表与独创性声明。",
        "description_en": "A polished LaTeX3 thesis class for Fudan University maintained by stone-zeng, featuring committee pages, lists of figures/tables, notation, and originality declaration.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "stone-zeng", "upstream_url": "https://github.com/stone-zeng/fduthesis", "stars": 1065,
        "entry": "test/test.tex", "cls_file": "source/fduthesis.cls (由 fduthesis.ins 生成)", "work_dir": "test",
        "compile_cmd": "TEXINPUTS=\"$(pwd)/../source//:\" latexmk -xelatex test.tex",
        "manual_cmd": "cd source && xetex fduthesis.ins && cd ../test && TEXINPUTS=\"../source//:\" xelatex test.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "复旦", "LaTeX3", "LPPL"],
        "highlights_zh": [
            "复旦社区公认最规范的 LaTeX3 学位论文模板",
            "39 页完整测试文档覆盖脚注、定理、图表与 biblatex 引用",
            "支持本科、硕士与博士多种学位配置",
        ],
        "highlights_en": [
            "Premier LaTeX3 thesis template for Fudan University",
            "39-page test suite covering footnotes, theorems, floats, and biblatex",
            "Supports bachelor, master, and doctoral formats",
        ],
        "options_table": [
            ("type", "bachelor/master/doctor", "bachelor", "学位类型"),
            ("bib-backend", "biblatex / bibtex", "biblatex", "文献后端"),
        ],
        "ai_tips_zh": [
            "源码版需先在 source/ 下运行 xetex fduthesis.ins 生成 .cls，编译 test/ 时加 TEXINPUTS=\"../source//:\"。",
        ],
        "troubleshooting_zh": [
            "找不到 fduthesis.cls：先执行 xetex source/fduthesis.ins 或直接 tlmgr install fduthesis。",
        ],
    },
    {
        "id": "thesis/njuthesis",
        "category": "thesis", "slug": "njuthesis",
        "name_zh": "NJUThesis 南京大学学位论文模板",
        "name_en": "NJUThesis (Nanjing Univ.)",
        "tagline_zh": "南大 LUG 维护、带校徽矢量图与多字库选项的学位论文模板",
        "tagline_en": "Nanjing University thesis class maintained by NJU-LUG",
        "description_zh": "由南大 LUG 维护的本/硕/博学位论文模板，支持 win/mac/fandol 字体切换、盲审模式、国图封面与模块化 njuthesis-setup.def 配置。",
        "description_en": "Maintained by NJU-LUG, supporting bachelor, master, doctoral, and postdoc theses with configurable fontsets, anonymous mode, and clean setup file.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "NJU-LUG", "upstream_url": "https://github.com/nju-lug/NJUThesis", "stars": 723,
        "entry": "template/njuthesis-sample.tex", "cls_file": "njuthesis.cls (由 l3build unpack 生成)", "work_dir": "template",
        "compile_cmd": "TEXINPUTS=\"$(pwd)/../build/local//:\" latexmk -xelatex njuthesis-sample.tex",
        "manual_cmd": "l3build unpack && cd template && TEXINPUTS=\"../build/local//:../source//:\" xelatex njuthesis-sample.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "南大", "LaTeX3", "LPPL"],
        "highlights_zh": [
            "已将示例模板调整为跨平台 fontset = fandol，避免非 Windows 系统出现乱码方框",
            "清晰拆分 njuthesis-sample.tex、njuthesis-setup.def 与 .bib",
            "内置黑白与南大紫两套官方校徽及校名矢量 PDF",
        ],
        "highlights_en": [
            "Sample configured with cross-platform fontset=fandol (no tofu boxes on macOS/Linux)",
            "Cleanly separated sample, setup definitions, and BibLaTeX file",
            "Bundled black and purple Nanjing University vector emblems",
        ],
        "options_table": [
            ("type", "bachelor/master/doctor/postdoc", "bachelor", "学位类型"),
            ("fontset", "win / mac / fandol / none", "fandol", "中文字体方案"),
            ("anonymous", "布尔值", "false", "盲审模式"),
        ],
        "ai_tips_zh": [
            "本仓库源码版需先在根目录执行 l3build unpack 生成 build/local/njuthesis.cls。",
            "在 macOS/Linux 上请保持 fontset = fandol 或 mac，不要改回 win。",
        ],
        "troubleshooting_zh": [
            "封面中文变成方框：检查 \\documentclass 中是否误设 fontset = win。",
        ],
    },
    {
        "id": "thesis/cambridge-phd-thesis",
        "category": "thesis", "slug": "cambridge-phd-thesis",
        "name_zh": "Cambridge PhD Thesis 剑桥博士论文模板",
        "name_en": "Cambridge University PhD Thesis",
        "tagline_zh": "经典的国际英文 PhD 博士论文排版模板（CUED）",
        "tagline_en": "Classic Cambridge University Engineering Dept. PhD thesis class",
        "description_zh": "广受全球理工科博士生欢迎的 MIT 协议英文学位论文模板（PhDThesisPSnPDF.cls），涵盖题献、声明、致谢、缩略语、索引与完整章节排版。",
        "description_en": "Popular MIT-licensed English dissertation template (PhDThesisPSnPDF.cls) featuring dedication, declaration, acknowledgements, lists, and index.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Krishna Kumar (kks32)", "upstream_url": "https://github.com/kks32/phd-thesis-template", "stars": 908,
        "entry": "thesis.tex", "cls_file": "PhDThesisPSnPDF.cls", "work_dir": ".",
        "compile_cmd": "latexmk -pdf thesis.tex",
        "manual_cmd": "pdflatex thesis.tex && bibtex thesis && makeindex thesis.idx && pdflatex thesis.tex",
        "compile_status": "verified",
        "tags": ["博士论文", "英文", "剑桥", "MIT"],
        "highlights_zh": [
            "MIT 协议，900+ 星，英文博士/硕士论文久经考验的经典选择",
            "信息配置集中于 thesis-info.tex，章节独立成目录",
            "pdfLaTeX 编译极快（约 3 秒）",
        ],
        "highlights_en": [
            "MIT licensed and battle-tested across international STEM dissertations",
            "Metadata isolated in thesis-info.tex with modular chapter directories",
            "Fast pdfLaTeX builds (~3 seconds)",
        ],
        "options_table": [
            ("times / fourier", "字体选项", "默认", "英文正文与数学字体切换"),
            ("print / online", "输出模式", "online", "打印装订或电子阅览模式"),
        ],
        "ai_tips_zh": [
            "个人信息修改 thesis-info.tex，章节按 Chapter1/Chapter2... 目录组织。",
        ],
        "troubleshooting_zh": [
            "索引未生成：运行 makeindex thesis.idx 后再次运行 pdflatex。",
        ],
    },

    # --- PAPERS (4) ---
    {
        "id": "papers/arxiv-style",
        "category": "papers", "slug": "arxiv-style",
        "name_zh": "arxiv-style 经典预印本论文模板",
        "name_en": "arXiv Style Preprint",
        "tagline_zh": "基于 NeurIPS 美学、极简利落的 arXiv 预印本模板",
        "tagline_en": "Clean NeurIPS-inspired LaTeX preprint template for arXiv",
        "description_zh": "最受欢迎的轻量 arXiv 预印本单文件样式（arxiv.sty），横线标题区、多作者排版、居中摘要、ORCID 徽标与三线表，秒级编译。",
        "description_en": "Ultra-lightweight single-file arxiv.sty preprint style inspired by NeurIPS, with ORCID icon, clean title rules, and fast pdfLaTeX compilation.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "George Kour", "upstream_url": "https://github.com/kourgeorge/arxiv-style", "stars": 1642,
        "entry": "template.tex", "cls_file": "arxiv.sty", "work_dir": ".",
        "compile_cmd": "latexmk -pdf template.tex",
        "manual_cmd": "pdflatex template.tex && bibtex template && pdflatex template.tex",
        "compile_status": "verified",
        "tags": ["论文", "arXiv", "预印本", "NeurIPS", "MIT"],
        "highlights_zh": [
            "单文件 arxiv.sty 即插即用，兼容 arXiv 官方提交",
            "自带 orcid.pdf 图标与页眉预印本标签",
            "编译耗时不到 2 秒",
        ],
        "highlights_en": [
            "Drop-in arxiv.sty compatible with arXiv submission servers",
            "Includes ORCID badge support and running header controls",
            "Compiles in under 2 seconds",
        ],
        "options_table": [
            ("\\headeright", "文本", "A Preprint", "右上角标记"),
            ("\\shorttitle", "文本", "-", "页眉短标题"),
        ],
        "ai_tips_zh": [
            "保持 pdfLaTeX 编译与精简宏包依赖，确保 arXiv 打包上传零错误。",
        ],
        "troubleshooting_zh": [
            "缺少 orcid.pdf：确保其与 template.tex 位于同一目录。",
        ],
    },
    {
        "id": "papers/arxiv-template-pro",
        "category": "papers", "slug": "arxiv-template-pro",
        "name_zh": "arXiv-Template 现代资源栏论文模板",
        "name_en": "arXiv Template (with Resource Links)",
        "tagline_zh": "带 GitHub/HuggingFace/主页资源徽标与 Teaser 图的现代 AI 论文模板",
        "tagline_en": "Modern AI/ML arXiv preprint with GitHub/HF links and teaser figure",
        "description_zh": "针对机器学习/计算机视觉/AI 研究者优化的现代预印本模板，标题下方直接呈现代码仓库、HuggingFace 模型与项目主页图标链接。",
        "description_en": "Tailored for modern ML/CV/AI papers, featuring polished title block with GitHub, HuggingFace, and homepage vector icon badges plus teaser figure support.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "choucisan", "upstream_url": "https://github.com/choucisan/arXiv-Template", "stars": 19,
        "entry": "paper.tex", "cls_file": "onethree.cls", "work_dir": ".",
        "compile_cmd": "latexmk -pdf paper.tex",
        "manual_cmd": "pdflatex paper.tex && bibtex paper && pdflatex paper.tex",
        "compile_status": "verified",
        "tags": ["论文", "arXiv", "AI/ML", "Teaser图", "MIT"],
        "highlights_zh": [
            "自带 github-logo.pdf、hf-logo.pdf、internet-icon.pdf 矢量图标",
            "清晰的 sections/ 分节架构与附录支持",
            "非常适合作为开源 AI 项目技术报告模板",
        ],
        "highlights_en": [
            "Includes vector badges for GitHub, HuggingFace, and project website",
            "Modular sections/ layout with appendix support",
            "Ideal for open-source AI/ML technical reports",
        ],
        "options_table": [
            ("sections/", "目录", "-", "分章节维护正文内容"),
        ],
        "ai_tips_zh": [
            "已清理上游演示用 21MB 冗余 pngs/ 目录；编译使用 pdfLaTeX，确保 assets/ 图标完整。",
        ],
        "troubleshooting_zh": [
            "已将缺失的 pngs/image*.png 示例引用替换为 TeX Live 内置 mwe 占位图（example-image-a/b/c），pdfLaTeX 干净编译（rc=0，11 页，629.6 KB）。",
        ],
    },
    {
        "id": "papers/elegantpaper",
        "category": "papers", "slug": "elegantpaper",
        "name_zh": "ElegantPaper 工作论文模板",
        "name_en": "ElegantPaper",
        "tagline_zh": "优雅的中英文学术工作论文、课程论文与技术报告模板",
        "tagline_en": "Refined bilingual working paper and term-paper template",
        "description_zh": "ElegantLaTeX 家族成员，版面清爽克制，支持中英文无缝切换、美观回归表/三线表与简洁数学定理环境。",
        "description_en": "Part of the ElegantLaTeX suite with clean proportions, CN/EN modes, sharp tables, and theorem styling for drafts and working papers.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "ElegantLaTeX", "upstream_url": "https://github.com/ElegantLaTeX/ElegantPaper", "stars": 1491,
        "entry": "elegantpaper-cn.tex", "cls_file": "elegantpaper.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex elegantpaper-cn.tex",
        "manual_cmd": "xelatex elegantpaper-cn.tex && bibtex elegantpaper-cn && xelatex elegantpaper-cn.tex",
        "compile_status": "verified",
        "tags": ["论文", "工作论文", "课程论文", "双语", "LPPL"],
        "highlights_zh": [
            "附带中英文两套开箱即用示例",
            "轻量快速，适合课程报告与研究草稿",
            "内置规范的 booktabs 三线表与定理排版",
        ],
        "highlights_en": [
            "Includes both Chinese and English starter files",
            "Lightweight and ideal for term papers and working drafts",
            "Clean booktabs tables and theorem environments",
        ],
        "options_table": [
            ("lang", "cn / en", "en", "语言模式"),
            ("chinesefont", "ctexfont / founder / nofont", "ctexfont", "中文字体选项"),
        ],
        "ai_tips_zh": [
            "中文版使用 XeLaTeX 编译 elegantpaper-cn.tex。",
        ],
        "troubleshooting_zh": [
            "字体缺失时显式传 chinesefont=ctexfont。",
        ],
    },
    {
        "id": "papers/scientific-article",
        "category": "papers", "slug": "scientific-article",
        "name_zh": "scientific-article 极简科学文章模板",
        "name_en": "Scientific Article Template",
        "tagline_zh": "轻量干净的英文期刊/实验文章双页即用模板",
        "tagline_en": "Compact, MIT-licensed scientific article template",
        "description_zh": "结构极其简洁的英文科技文章模板（publication.sty），内置摘要、双栏/单栏可读布局、图表与 BibTeX 参考文献，适合短篇科研论文与实验简报。",
        "description_en": "A minimalist MIT-licensed article template (publication.sty) with clean abstract, figures, and BibTeX setup for concise scientific notes.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "David Kowalk", "upstream_url": "https://github.com/davidkowalk/latex_paper_template", "stars": 28,
        "entry": "template/template.tex", "cls_file": "template/publication.sty", "work_dir": "template",
        "compile_cmd": "latexmk -pdf template.tex",
        "manual_cmd": "pdflatex template.tex && bibtex template && pdflatex template.tex",
        "compile_status": "verified",
        "tags": ["论文", "短文", "英文", "极简", "MIT"],
        "highlights_zh": [
            "MIT 协议，单目录即拷即用，学习成本几乎为零",
            "pdfLaTeX 编译速度极快",
        ],
        "highlights_en": [
            "MIT licensed, single-folder drop-in template",
            "Sub-second pdfLaTeX builds",
        ],
        "options_table": [
            ("publication.sty", "样式文件", "默认", "自定义标题、页眉与版心"),
        ],
        "ai_tips_zh": [
            "进入 template/ 目录运行 latexmk -pdf template.tex。",
        ],
        "troubleshooting_zh": [
            "无参考文献时可直接跳过 bibtex 步骤。",
        ],
    },

    # --- SLIDES / BEAMER (10!) ---
    {
        "id": "slides/moloch",
        "category": "slides", "slug": "moloch",
        "name_zh": "Moloch 现代极简 Beamer 主题",
        "name_en": "Moloch Beamer Theme",
        "tagline_zh": "经典 Metropolis Beamer 的现代活跃维护版",
        "tagline_en": "Modern, actively maintained fork of Metropolis Beamer",
        "description_zh": "由 Johan Larsson 维护的 Metropolis 现代继承者，保留极简美学并强化了色彩切换、多种标题页变体、章节进度条与 standout 强调页。",
        "description_en": "The modern successor to Metropolis Beamer with refined typography, color switching, multiple title slide variants, section progress bars, and standout frames.",
        "lang": "en", "engine": "LuaLaTeX", "license": "CC-BY-SA-4.0", "origin": "github",
        "author": "Johan Larsson", "upstream_url": "https://github.com/jolars/moloch", "stars": 282,
        "entry": "examples/demo.tex", "cls_file": "source/beamerthememoloch.sty", "work_dir": "examples",
        "compile_cmd": "TEXINPUTS=\"$(pwd)/../source//:\" lualatex demo.tex",
        "manual_cmd": "export TEXINPUTS=\"$(pwd)/../source//:\" && lualatex demo.tex && lualatex demo.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "极简", "Metropolis", "LuaLaTeX", "CC-BY-SA"],
        "highlights_zh": [
            "持续兼容新版 Beamer，修复老版 Metropolis 各类历史问题",
            "提供 plain / moloch / split 多种标题页样式与丰富配色示例",
            "章节过渡进度条与 standout 金句页极具辨识度",
        ],
        "highlights_en": [
            "Actively maintained compatibility with modern Beamer releases",
            "Multiple title slide layouts and built-in color switching",
            "Signature progress bars and bold standout frames",
        ],
        "options_table": [
            ("progressbar", "frametitle / head / foot / none", "none", "进度条位置"),
            ("sectionpage", "progressbar / simple / none", "progressbar", "章节过渡页"),
        ],
        "ai_tips_zh": [
            "编译本仓库示例时需设置 TEXINPUTS=\"$(pwd)/../source//:\"。",
        ],
        "troubleshooting_zh": [
            "找不到 beamerthememoloch.sty：导出 TEXINPUTS 包含 source// 目录。",
        ],
    },
    {
        "id": "slides/sjtubeamer",
        "category": "slides", "slug": "sjtubeamer",
        "name_zh": "SJTUBeamer 上海交通大学 Beamer 主题",
        "name_en": "SJTUBeamer (SJTU)",
        "tagline_zh": "视觉设计极其出色的 16:9 高校中英文 Beamer 主题",
        "tagline_en": "Polished 16:9 bilingual Beamer theme from SJTUG",
        "description_zh": "上海交通大学 Linux 用户组（SJTUG）打造的学术幻灯片主题，内置交大红/蓝配色与 VI 规范、16:9 宽屏排版及丰富的公式与 TikZ 示例。",
        "description_en": "Created by SJTUG with official SJTU visual identity, red/blue palettes, multiple cover options, TikZ vector diagrams, and crisp CN/EN typography.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "SJTUG", "upstream_url": "https://github.com/sjtug/SJTUBeamer", "stars": 844,
        "entry": "main.tex", "cls_file": "beamerthemesjtubeamer.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "交大", "16:9", "中文", "Apache-2.0"],
        "highlights_zh": [
            "原生 16:9 比例，组件完整度与视觉质感极高",
            "Apache-2.0 协议，方便改编为其他高校或课题组风格",
            "自带 66 页完整 LaTeX 教学幻灯片示例",
        ],
        "highlights_en": [
            "Native 16:9 widescreen with high-polish university styling",
            "Apache-2.0 licensed, easy to adapt into custom lab decks",
            "66-slide sample covering math, TikZ 3D, and layouts",
        ],
        "options_table": [
            ("style", "red/blue/light/dark", "默认", "配色与明暗风格"),
            ("aspectratio", "169 / 43", "169", "画幅比例"),
        ],
        "ai_tips_zh": [
            "正文模块化于 contents/ 目录；日常使用可直接精简保留所需章节。",
        ],
        "troubleshooting_zh": [
            "完整示例含 66 页编译约 40s；删减后只需数秒。",
        ],
    },
    {
        "id": "slides/thu-beamer-theme",
        "category": "slides", "slug": "thu-beamer-theme",
        "name_zh": "THU-Beamer-Theme 清华大学 Beamer 主题",
        "name_en": "THU Beamer Theme (TUNA)",
        "tagline_zh": "简洁耐看、开箱即用的经典清华紫中文答辩 Beamer",
        "tagline_en": "Classic Tsinghua-purple Chinese Beamer theme for defenses",
        "description_zh": "经典的单样式文件（Tsinghua.sty）演示模板，顶部带章节导航栏、目录自动高亮、公式与代码展示环境，轻量易上手。",
        "description_en": "Lightweight single-style (Tsinghua.sty) presentation theme featuring Tsinghua purple palette, top navigation bar, math, and code listings.",
        "lang": "zh", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Trinkle23897 / TUNA", "upstream_url": "https://github.com/tuna/THU-Beamer-Theme", "stars": 472,
        "entry": "slide.tex", "cls_file": "Tsinghua.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex slide.tex",
        "manual_cmd": "xelatex slide.tex && xelatex slide.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "清华", "开题答辩", "中文", "LPPL"],
        "highlights_zh": [
            "单文件 Tsinghua.sty + 单入口 slide.tex，门槛极低",
            "顶部清晰呈现章节导航进度，适配开题与答辩",
        ],
        "highlights_en": [
            "Single-style setup with near-zero learning curve",
            "Top progress navigation bar suited for thesis defenses",
        ],
        "options_table": [
            ("aspectratio", "43 / 169", "43", "可在 documentclass 改为 169 宽屏"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译，保持 \\section 标题简短以避免导航栏拥挤。",
        ],
        "troubleshooting_zh": [
            "导航圆点缺失：连跑两遍 xelatex。",
        ],
    },
    {
        "id": "slides/thubeamer-yang",
        "category": "slides", "slug": "thubeamer-yang",
        "name_zh": "thubeamer (YangLaTeX) 清华开题答辩 Beamer",
        "name_en": "thubeamer (YangLaTeX)",
        "tagline_zh": "另一套高完成度的清华紫学术报告与开题 Beamer 模板",
        "tagline_en": "Alternative Tsinghua Beamer theme for proposals and talks",
        "description_zh": "由 YangLaTeX 维护的清华主题 Beamer，提供中英文双版 main.tex / main-en.tex、清晰的研究进度框架与干净的插图与致谢页。",
        "description_en": "Maintained by YangLaTeX with bilingual main.tex and main-en.tex demos, clean research progress slides, figures, and thank-you frame.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "YangLaTeX", "upstream_url": "https://github.com/YangLaTeX/thubeamer", "stars": 106,
        "entry": "main.tex", "cls_file": "macros.tex", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "清华", "双语", "答辩", "LPPL"],
        "highlights_zh": [
            "同时附带中文 main.tex 与英文 main-en.tex",
            "结构直接面向学术开题与进展汇报，5 秒出稿",
        ],
        "highlights_en": [
            "Includes both Chinese and English presentation starters",
            "Structured for thesis proposals and progress reviews",
        ],
        "options_table": [
            ("main.tex / main-en.tex", "入口切换", "main.tex", "中英文演示入口"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译；可在 macros.tex 中集中调整配色与字号。",
        ],
        "troubleshooting_zh": [
            "目录进度未更新：运行两遍 xelatex。",
        ],
    },
    {
        "id": "slides/ustcbeamer",
        "category": "slides", "slug": "ustcbeamer",
        "name_zh": "ustcbeamer 中国科学技术大学 Beamer 主题",
        "name_en": "ustcbeamer (USTC)",
        "tagline_zh": "清爽干净的 16:9 中科大蓝白学术汇报 Beamer 模板",
        "tagline_en": "Clean 16:9 USTC blue-and-white Beamer presentation theme",
        "description_zh": "由 USTC LUG 维护的 16:9 宽屏 Beamer 主题，内置校徽与科大气质蓝白配色，适合组会、物理/数学公式报告与毕业答辩。",
        "description_en": "Maintained by USTC LUG, offering a crisp 16:9 widescreen layout, official USTC palette, and clean math slides.",
        "lang": "zh", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "USTC LUG", "upstream_url": "https://github.com/ustctug/ustcbeamer", "stars": 362,
        "entry": "main.tex", "cls_file": "ustcbeamer.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "中科大", "16:9", "中文", "LPPL"],
        "highlights_zh": [
            "体积仅约 256 KB，编译仅需 2 秒",
            "16:9 现代比例，底部导航简洁克制",
            "自带开放量子体系理论公式排版范例",
        ],
        "highlights_en": [
            "Compact (~256 KB) and compiles in ~2 seconds",
            "Modern 16:9 layout with restrained bottom navigation",
            "Includes physics/quantum equation demo slides",
        ],
        "options_table": [
            ("aspectratio", "169 / 43", "169", "画幅比例"),
        ],
        "ai_tips_zh": [
            "在 ustctheme.tex 调整配色选项，使用 XeLaTeX 编译 main.tex。",
        ],
        "troubleshooting_zh": [
            "确保目录中保留 ustctheme.tex 与校徽资源。",
        ],
    },
    {
        "id": "slides/scu-beamer",
        "category": "slides", "slug": "scu-beamer",
        "name_zh": "SCU-Beamer-Theme 四川大学 Beamer 主题",
        "name_en": "SCU Beamer Theme (Sichuan Univ.)",
        "tagline_zh": "内容极其丰富、川大红风格的 16:9 学术汇报 Beamer 模板",
        "tagline_en": "Feature-rich 16:9 Sichuan University red Beamer theme",
        "description_zh": "由社区维护的川大主题 Beamer，配备 45 页完整示例与独立手册 manual.pdf，涵盖目录、公式推导、分段函数、附录与中英文 main.tex / main-en.tex。",
        "description_en": "Community-maintained 16:9 Sichuan University theme with a 45-slide demo, bilingual entry points, rich math examples, and appendix styling.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "FvNCCR228", "upstream_url": "https://github.com/FvNCCR228/SCU-Beamer-Theme", "stars": 204,
        "entry": "main.tex", "cls_file": "beamerthemescu.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex",
        "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "川大", "16:9", "双语", "LPPL"],
        "highlights_zh": [
            "45 页详尽示例，覆盖公式、图文、附录与双语版本",
            "川大红经典学术配色，顶部进度清晰",
        ],
        "highlights_en": [
            "Comprehensive 45-slide bilingual demo with equations and appendices",
            "Classic Sichuan University crimson palette",
        ],
        "options_table": [
            ("aspectratio", "169 / 43", "169", "幻灯片比例"),
        ],
        "ai_tips_zh": [
            "注意示例第 1 页部分旧字体选项在 TeX Live 2025 下会打印调试字样，使用时检查首页字体设置即可。",
        ],
        "troubleshooting_zh": [
            "引用缺失警告不影响 PDF 生成，可按需删减示例页。",
        ],
    },
    {
        "id": "slides/simpleplus-beamer",
        "category": "slides", "slug": "simpleplus-beamer",
        "name_zh": "SimplePlus-BeamerTheme 极简清新 Beamer",
        "name_en": "SimplePlus Beamer Theme",
        "tagline_zh": "Unlicense 公有领域、清爽克制的英文 16:9 汇报模板",
        "tagline_en": "Minimalist Unlicense 16:9 Beamer theme for clean talks",
        "description_zh": "备受好评的极简清爽 Beamer 主题（完全公有领域 Unlicense），重点突出三线表、高亮内容块、定理框与简洁标题页，非常适合日常学术汇报。",
        "description_en": "A minimalist public-domain (Unlicense) Beamer theme featuring clean tables, callout blocks, theorem boxes, and generous breathing room.",
        "lang": "en", "engine": "pdfLaTeX", "license": "Unlicense", "origin": "github",
        "author": "pm25", "upstream_url": "https://github.com/pm25/SimplePlus-BeamerTheme", "stars": 285,
        "entry": "sample.tex", "cls_file": "beamerthemeSimplePlus.sty", "work_dir": ".",
        "compile_cmd": "latexmk -pdf sample.tex",
        "manual_cmd": "pdflatex sample.tex && pdflatex sample.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "极简", "16:9", "Unlicense", "英文"],
        "highlights_zh": [
            "Unlicense 公有领域协议，完全无限制自由改编商用",
            "编译飞快（约 2 秒），零复杂字体依赖",
            "清晰的高亮块、三线表与定理环境设计",
        ],
        "highlights_en": [
            "Unlicense public domain—completely unrestricted reuse",
            "Fast ~2s pdfLaTeX builds with zero custom font hassle",
            "Clean blocks, tables, and theorem frames",
        ],
        "options_table": [
            ("beamerthemeSimplePlus.sty", "主题文件", "默认", "搭配 colortheme 定制色调"),
        ],
        "ai_tips_zh": [
            "可直接改用 XeLaTeX + ctex 即可排中文 16:9 幻灯片。",
        ],
        "troubleshooting_zh": [
            "确认同目录下包含四个 beamer*SimplePlus.sty 文件。",
        ],
    },
    {
        "id": "slides/simpledarkblue-beamer",
        "category": "slides", "slug": "simpledarkblue-beamer",
        "name_zh": "SimpleDarkBlue-BeamerTheme 深蓝商务学术 Beamer",
        "name_en": "SimpleDarkBlue Beamer Theme",
        "tagline_zh": "Unlicense 深海蓝极简 Beamer，稳重大气适合答辩与汇报",
        "tagline_en": "Deep-blue minimalist Unlicense Beamer theme",
        "description_zh": "SimplePlus 的深蓝配色姊妹款，配色稳重专业，提供相同的简洁块、三线表、定理框与无干扰页面布局。",
        "description_en": "Deep-blue sister theme to SimplePlus, delivering calm, executive academic styling with clean blocks, tables, and theorems.",
        "lang": "en", "engine": "pdfLaTeX", "license": "Unlicense", "origin": "github",
        "author": "pm25", "upstream_url": "https://github.com/pm25/SimpleDarkBlue-BeamerTheme", "stars": 102,
        "entry": "sample.tex", "cls_file": "beamerthemeSimpleDarkBlue.sty", "work_dir": ".",
        "compile_cmd": "latexmk -pdf sample.tex",
        "manual_cmd": "pdflatex sample.tex && pdflatex sample.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "深蓝", "16:9", "Unlicense", "英文"],
        "highlights_zh": [
            "Unlicense 公有领域协议",
            "深蓝商务学术配色，投影对比度出色",
            "2 秒极速编译",
        ],
        "highlights_en": [
            "Unlicense public domain",
            "High-contrast deep-blue palette great for projectors",
            "Fast ~2s compilation",
        ],
        "options_table": [
            ("beamerthemeSimpleDarkBlue.sty", "主题文件", "默认", "深蓝主色配置"),
        ],
        "ai_tips_zh": [
            "如需中文幻灯片，将编译命令切换为 xelatex 并引入 ctex。",
        ],
        "troubleshooting_zh": [
            "保持所有 SimpleDarkBlue*.sty 文件在同级目录。",
        ],
    },
    {
        "id": "slides/arguelles-beamer",
        "category": "slides", "slug": "arguelles-beamer",
        "name_zh": "Arguelles 排版美学 Beamer 主题",
        "name_en": "Arguelles Beamer Theme",
        "tagline_zh": "深黑封面 + 衬线/无衬线精妙混排的现代文艺学术 Beamer",
        "tagline_en": "Simple, typographic dark-cover Beamer theme",
        "description_zh": "以极致字体排版著称的 MIT 协议 Beamer 主题，深炭黑封面配合图标联系信息、优雅公式展示、全屏背景图帧与极简尾页，气质独树一帜。",
        "description_en": "A distinctive MIT-licensed typographic Beamer theme featuring a dark charcoal title slide, clean contact icons, crisp equations, and full-bleed background frames.",
        "lang": "en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Michele Piazzai", "upstream_url": "https://github.com/piazzai/arguelles", "stars": 291,
        "entry": "demo-arguelles.tex", "cls_file": "beamerthemeArguelles.sty", "work_dir": ".",
        "compile_cmd": "latexmk -lualatex demo-arguelles.tex",
        "manual_cmd": "lualatex demo-arguelles.tex && lualatex demo-arguelles.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "排版美学", "深色封面", "LuaLaTeX", "MIT"],
        "highlights_zh": [
            "极具辨识度的深色排版封面与极简内页节奏",
            "MIT 协议，自带高质量字体搭配（Alegreya / Sans）",
            "完美支持全屏背景图与干净定理框",
        ],
        "highlights_en": [
            "Striking dark charcoal typographic cover and clean interior frames",
            "MIT licensed with refined font pairing",
            "Supports full-bleed image frames and minimalist theorems",
        ],
        "options_table": [
            ("beamerthemeArguelles.sty", "主题文件", "默认", "配合 LuaLaTeX 或 XeLaTeX 编译"),
        ],
        "ai_tips_zh": [
            "务必使用 LuaLaTeX 编译 demo-arguelles.tex。",
        ],
        "troubleshooting_zh": [
            "pdfLaTeX 下字体配置会报错，请使用 LuaLaTeX。",
        ],
    },
    {
        "id": "slides/execushares-beamer",
        "category": "slides", "slug": "execushares-beamer",
        "name_zh": "Execushares 现代暗红极简 Beamer 主题",
        "name_en": "Execushares Beamer Theme",
        "tagline_zh": "大色块撞色标题页 + 底部细进度条的经典现代 Beamer",
        "tagline_en": "Bold crimson-and-cream minimalist Beamer theme",
        "description_zh": "深受工程与数据团队喜爱的 MIT 协议 Beamer 主题，标志性暗红/米白撞色封面、章节过渡大字页与克制的底部进度条；本仓库已为其添加系统字体自动回退。",
        "description_en": "A bold, modern MIT-licensed Beamer theme with crimson-and-cream title slide, section banners, and subtle progress bar. Includes automatic font fallback.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Kenton Hamaluik", "upstream_url": "https://github.com/hamaluik/Beamer-Theme-Execushares", "stars": 298,
        "entry": "sample.tex", "cls_file": "beamerthemeExecushares.sty", "work_dir": ".",
        "compile_cmd": "xelatex sample.tex && xelatex sample.tex",
        "manual_cmd": "xelatex sample.tex && xelatex sample.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "撞色", "极简", "XeLaTeX", "MIT"],
        "highlights_zh": [
            "MIT 协议，强烈红白撞色视觉冲击力极佳",
            "已增加 \\IfFontExistsTF 字体回退（未装 Source Pro 时自动回退 Georgia / Helvetica Neue / Menlo）",
            "自带备份页（Backup slide）与章节进度提示",
        ],
        "highlights_en": [
            "MIT licensed with striking crimson-and-cream cover contrast",
            "Patched with graceful font fallback when Adobe Source Pro fonts are absent",
            "Includes backup slides and clean section progress indicators",
        ],
        "options_table": [
            ("beamerthemeExecushares.sty", "主题文件", "默认", "内置配色与字体自动回退"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译；如希望还原原作者字体请安装 Source Serif/Sans/Code Pro。",
        ],
        "troubleshooting_zh": [
            "首次编译后须再跑一遍 xelatex 以刷新页码与进度条。",
        ],
    },

    # --- NOTES (1) ---
    {
        "id": "notes/elegantnote",
        "category": "notes", "slug": "elegantnote",
        "name_zh": "ElegantNote 优雅笔记与讲义模板",
        "name_en": "ElegantNote",
        "tagline_zh": "专为 Pad/Kindle 阅读与日常课程笔记优化的护眼双语模板",
        "tagline_en": "Bilingual note-taking template for iPad, Kindle, and eye comfort",
        "description_zh": "ElegantLaTeX 专为笔记和讲义打造的模板，支持 pad/kindle/screen 比例以及护眼绿豆沙（geye）与朦胧淡蓝（hazy）纸张底色。",
        "description_en": "Built for lecture notes and study guides with device-tailored page ratios and eye-care color modes (geye, hazy).",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "ElegantLaTeX", "upstream_url": "https://github.com/ElegantLaTeX/ElegantNote", "stars": 1077,
        "entry": "elegantnote-cn.tex", "cls_file": "elegantnote.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex elegantnote-cn.tex",
        "manual_cmd": "xelatex elegantnote-cn.tex && xelatex elegantnote-cn.tex",
        "compile_status": "verified",
        "tags": ["笔记", "讲义", "iPad", "护眼", "双语", "LPPL"],
        "highlights_zh": [
            "横版平板友好比例（device=pad / kindle / normal）",
            "内置 mode=geye 护眼绿与 mode=hazy 淡蓝背景模式",
            "约 3 秒极速编译，适配课堂笔记整理",
        ],
        "highlights_en": [
            "Tablet-friendly sizing options (pad, kindle, normal)",
            "Eye-care background modes (geye, hazy)",
            "Fast ~3s builds for structured course notes",
        ],
        "options_table": [
            ("device", "pad / kindle / normal", "pad", "输出设备比例"),
            ("mode", "normal / geye / hazy", "normal", "纸张底色"),
            ("lang", "cn / en", "en", "语言模式"),
        ],
        "ai_tips_zh": [
            "中文使用 XeLaTeX 编译 elegantnote-cn.tex；打印请改为 device=normal。",
        ],
        "troubleshooting_zh": [
            "字号视觉偏大：系 device=pad 默认缩放所致，切换 normal 即为 A4。",
        ],
    },

    # --- RESUMES (6) ---
    {
        "id": "resumes/awesome-cv",
        "category": "resumes", "slug": "awesome-cv",
        "name_zh": "Awesome-CV 现代高颜值简历套装",
        "name_en": "Awesome-CV",
        "tagline_zh": "GitHub 近 3 万星现象级简历、学术 CV 与求职信套装",
        "tagline_en": "Flagship ~29k-star modern resume, CV, and cover letter suite",
        "description_zh": "GitHub 最高星 LaTeX 简历项目，同一套 .cls 覆盖单页求职简历、多页学术 CV 与配套求职信。",
        "description_en": "One of the highest-starred LaTeX repos on GitHub, unifying resume, academic CV, and cover letter design.",
        "lang": "en", "engine": "LuaLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Byungjin Park (posquit0)", "upstream_url": "https://github.com/posquit0/Awesome-CV", "stars": 29139,
        "entry": "examples/resume.tex", "cls_file": "awesome-cv.cls", "work_dir": ".",
        "compile_cmd": "tlmgr install fontawesome6 && latexmk",
        "manual_cmd": "tlmgr install fontawesome6 && latexmk",
        "compile_status": "needs_pkg",
        "tags": ["简历", "CV", "求职信", "英文", "高星", "LPPL"],
        "highlights_zh": [
            "一体化设计覆盖 Resume / Academic CV / Cover Letter",
            "多套强调色主题与高度模块化内容目录",
            "本仓库保留上游预编译高清 PDF 供预览",
        ],
        "highlights_en": [
            "Unified layout for Resume, Academic CV, and Cover Letter",
            "Accent color presets and modular section files",
            "Includes upstream compiled reference PDFs",
        ],
        "options_table": [
            ("\\colorlet{awesome}", "awesome-red/emerald/skyblue 等", "awesome-red", "主题强调色"),
            ("a4paper / letterpaper", "-", "a4paper", "纸张尺寸"),
        ],
        "ai_tips_zh": [
            "最新版 awesome-cv.cls 依赖 fontawesome6.sty，编译前请先运行 tlmgr install fontawesome6 并在根目录执行 latexmk。",
        ],
        "troubleshooting_zh": [
            "File fontawesome6.sty not found：运行 sudo tlmgr install fontawesome6，或使用上游 Dockerfile。",
        ],
    },
    {
        "id": "resumes/billryan-resume",
        "category": "resumes", "slug": "billryan-resume",
        "name_zh": "billryan/resume 中英文优雅 XeLaTeX 简历",
        "name_en": "Bill Ryan Resume (CN/EN)",
        "tagline_zh": "1.1 万星经典中英双语简历，支持照片位与技能条",
        "tagline_en": "Classic 11k+ star bilingual XeLaTeX resume with photo and skill bars",
        "description_zh": "MIT 协议经典简历模板，原生支持 XeLaTeX 与内置 FontAwesome 图标，提供无照片版与带照片+技能进度条双版本。",
        "description_en": "MIT-licensed bilingual XeLaTeX resume with bundled icons and both minimal text and photo+skill-bar layouts.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Bill Ryan", "upstream_url": "https://github.com/billryan/resume", "stars": 11617,
        "entry": "resume_photo.tex", "cls_file": "resume.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex resume_photo.tex",
        "manual_cmd": "xelatex resume_photo.tex",
        "compile_status": "verified",
        "tags": ["简历", "双语", "照片位", "技能条", "MIT", "高星"],
        "highlights_zh": [
            "自带 fonts/ 离线图标，约 1 秒出稿",
            "双版本选择：resume.tex 与 resume_photo.tex",
            "内置中文字体适配样式表",
        ],
        "highlights_en": [
            "Bundled offline fonts and icons compile in ~1 second",
            "Includes both minimal and photo+skill-bar variants",
            "Includes Chinese font helper stylesheets",
        ],
        "options_table": [
            ("\\datedsubsection", "标题 / 时间", "-", "经历条目"),
            ("\\email / \\phone / \\github", "文本", "-", "带图标联系方式"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译，保持内容紧凑在单页内。",
        ],
        "troubleshooting_zh": [
            "照片未显示：替换同目录 avatar.jpg 或改用 resume.tex。",
        ],
    },
    {
        "id": "resumes/sb2nov-resume",
        "category": "resumes", "slug": "sb2nov-resume",
        "name_zh": "sb2nov/resume 极简工程师单页简历",
        "name_en": "sb2nov Software Engineer Resume",
        "tagline_zh": "程序员与 ATS 机筛最爱用的单文件极简一页简历",
        "tagline_en": "Minimalist, ATS-friendly single-file software engineer resume",
        "description_zh": "Jake's Resume 鼻祖模板，纯黑白单文件零依赖，ATS 解析友好度极高，pdfLaTeX 不到 1 秒完成编译。",
        "description_en": "The renowned single-file resume that inspired Jake's Resume—clean, dense, ATS-friendly, and compiles in 0.7 seconds.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Sourabh Bajaj (sb2nov)", "upstream_url": "https://github.com/sb2nov/resume", "stars": 7104,
        "entry": "sourabh_bajaj_resume.tex", "cls_file": "单文件 (article)", "work_dir": ".",
        "compile_cmd": "latexmk -pdf sourabh_bajaj_resume.tex",
        "manual_cmd": "pdflatex sourabh_bajaj_resume.tex",
        "compile_status": "verified",
        "tags": ["简历", "程序员", "ATS友好", "单文件", "MIT"],
        "highlights_zh": [
            "零依赖单文件，极易配合 AI 自动定制岗位关键词",
            "极致 ATS 友好，单栏文本提取顺序准确",
            "编译耗时仅 0.7 秒",
        ],
        "highlights_en": [
            "Zero-dependency single .tex file ideal for AI tailoring",
            "ATS-friendly single-column structure",
            "Compiles in 0.7 seconds",
        ],
        "options_table": [
            ("\\resumeSubheading", "4 参数", "-", "机构、地点、职位、时间"),
            ("\\resumeItem", "标题 / 要点", "-", "量化成果描述"),
        ],
        "ai_tips_zh": [
            "严格控制在 1 页内；注意转义 % $ & # _。",
        ],
        "troubleshooting_zh": [
            "溢出第 2 页：精简文案或微调 \\vspace。",
        ],
    },
    {
        "id": "resumes/deedy-resume",
        "category": "resumes", "slug": "deedy-resume",
        "name_zh": "Deedy-Resume 经典双栏单页简历",
        "name_en": "Deedy Resume",
        "tagline_zh": "5000+ 星高信息密度双栏设计，CS/理工求职经典",
        "tagline_en": "5k+ star high-density two-column single-page resume",
        "description_zh": "硅谷与高校极为流行的双栏单页简历模板（Apache-2.0），左栏放教育、课程、链接与技能，右栏放实习、项目与获奖，自带 OpenFonts 开源字体包。",
        "description_en": "Iconic Apache-2.0 two-column resume separating education/skills on the left and experience/projects on the right, bundled with OpenFonts.",
        "lang": "en", "engine": "XeLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "Debarghya Das (deedy)", "upstream_url": "https://github.com/deedy/Deedy-Resume", "stars": 5069,
        "entry": "OpenFonts/deedy_resume-openfont.xtx", "cls_file": "OpenFonts/deedy-resume-openfont.cls", "work_dir": "OpenFonts",
        "compile_cmd": "xelatex deedy_resume-openfont.xtx",
        "manual_cmd": "xelatex deedy_resume-openfont.xtx",
        "compile_status": "verified",
        "tags": ["简历", "双栏", "程序员", "Apache-2.0", "高星"],
        "highlights_zh": [
            "Apache-2.0 协议，5000+ 星超高知名度",
            "自带 OpenFonts/fonts 开源字体，离线即编译",
            "双栏结构在单页内呈现极高信息密度",
        ],
        "highlights_en": [
            "Apache-2.0 licensed, 5,000+ stars",
            "Bundled OpenFonts for reproducible offline builds",
            "High-density two-column layout on a single page",
        ],
        "options_table": [
            ("OpenFonts / MacFonts", "目录变体", "OpenFonts", "跨平台推荐 OpenFonts"),
        ],
        "ai_tips_zh": [
            "注意主文件扩展名为 .xtx，在 OpenFonts/ 目录下使用 xelatex 编译。",
        ],
        "troubleshooting_zh": [
            "latexmk 默认可能不识别 .xtx，请直接调用 xelatex。",
        ],
    },
    {
        "id": "resumes/twenty-seconds-cv",
        "category": "resumes", "slug": "twenty-seconds-cv",
        "name_zh": "TwentySecondsCV 侧边栏现代简历",
        "name_en": "Twenty Seconds Curriculum Vitae",
        "tagline_zh": "浅灰侧边栏 + 圆形头像 + 技能条的 20 秒速读设计简历",
        "tagline_en": "Modern sidebar CV designed to be scanned in 20 seconds",
        "description_zh": "MIT 协议视觉系简历模板（twentysecondcv.cls），左侧集中展示头像、联系方式、简介与可视化技能条，右侧用彩色强调标题呈现时间线经历。",
        "description_en": "MIT-licensed visual CV (twentysecondcv.cls) pairing a tinted profile/skills sidebar with a crisp chronological main column.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Carmine Spagnuolo", "upstream_url": "https://github.com/spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex", "stars": 622,
        "entry": "Twenty-Seconds_cv.tex", "cls_file": "twentysecondcv.cls", "work_dir": ".",
        "compile_cmd": "latexmk -pdf Twenty-Seconds_cv.tex",
        "manual_cmd": "pdflatex Twenty-Seconds_cv.tex",
        "compile_status": "verified",
        "tags": ["简历", "侧边栏", "技能条", "MIT", "现代"],
        "highlights_zh": [
            "MIT 协议，1 秒 pdfLaTeX 出稿",
            "醒目的彩色首段标题胶囊与可视化技能条",
            "内置带图标变体 Twenty-Seconds-Icons_cv.tex",
        ],
        "highlights_en": [
            "MIT licensed with 1-second pdfLaTeX build",
            "Distinctive accented section headers and skill bars",
            "Includes an icon-enhanced variant file",
        ],
        "options_table": [
            ("\\skills{...}", "名称/分值(0-6)", "-", "生成左侧可视化技能条"),
            ("\\profilepic", "图片路径", "-", "圆形头像文件"),
        ],
        "ai_tips_zh": [
            "使用 pdfLaTeX 编译；控制经历条数在 1 页内避免右侧溢出。",
        ],
        "troubleshooting_zh": [
            "头像比例失真：建议使用正方形裁剪图片。",
        ],
    },
    {
        "id": "resumes/simple-resume-cv",
        "category": "resumes", "slug": "simple-resume-cv",
        "name_zh": "simple-resume-cv 公有领域极简简历/CV",
        "name_en": "Simple Resume / CV",
        "tagline_zh": "Unlicense 公有领域、结构严谨清爽的多页学术/求职 CV",
        "tagline_en": "Clean Unlicense multi-page resume and academic CV template",
        "description_zh": "采用 XeLaTeX 编译的完全公有领域简历与学术 CV 类（simpleresumecv.cls），自带详尽的排版说明页，非常适合需要多页展示发表论文与奖项的学者。",
        "description_en": "A crisp public-domain (Unlicense) XeLaTeX resume/CV class suitable for both concise resumes and multi-page academic CVs.",
        "lang": "en", "engine": "XeLaTeX", "license": "Unlicense", "origin": "github",
        "author": "Zach Scrivena", "upstream_url": "https://github.com/zachscrivena/simple-resume-cv", "stars": 558,
        "entry": "CV.tex", "cls_file": "simpleresumecv.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex CV.tex",
        "manual_cmd": "xelatex CV.tex && xelatex CV.tex",
        "compile_status": "verified",
        "tags": ["简历", "CV", "学术", "Unlicense", "XeLaTeX"],
        "highlights_zh": [
            "Unlicense 公有领域，零版权束缚",
            "示例第 3 页内置详细排版参数用法说明",
            "多页自动分页与清晰左栏标签对齐",
        ],
        "highlights_en": [
            "Unlicense public domain",
            "Page 3 ships with inline typography usage notes",
            "Clean left-margin section headers across multiple pages",
        ],
        "options_table": [
            ("LetterPaper / A4Paper", "纸张选项", "LetterPaper", "切换纸张尺寸"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译 CV.tex。",
        ],
        "troubleshooting_zh": [
            "无明显依赖坑，1 秒左右即可完成编译。",
        ],
    },

    # --- POSTERS (2) ---
    {
        "id": "posters/gemini-poster",
        "category": "posters", "slug": "gemini-poster",
        "name_zh": "gemini 现代极简学术海报模板",
        "name_en": "Gemini Academic Poster",
        "tagline_zh": "基于 beamerposter 的大气 A0 学术会议海报，内置 16+ 高校配色",
        "tagline_en": "Modern A0 conference poster theme with 16+ university palettes",
        "description_zh": "Anish Athalye 打造的极简学术海报，清爽顶栏 + 三栏网格 + 留白分割线 + 柔和提示框，内置 MIT、KIT、Rochester、Bristol 等十余套主题色。",
        "description_en": "Clean modern academic poster theme featuring bold header banner, 3-column grid, subtle alert boxes, and 16+ university color themes.",
        "lang": "en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Anish Athalye", "upstream_url": "https://github.com/anishathalye/gemini", "stars": 1289,
        "entry": "poster.tex", "cls_file": "beamerthemegemini.sty", "work_dir": ".",
        "compile_cmd": "latexmk -lualatex poster.tex",
        "manual_cmd": "lualatex poster.tex && lualatex poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "A0", "beamerposter", "多配色", "MIT"],
        "highlights_zh": [
            "colorthemes/ 内置 16+ 套现成主题配色，一行切换",
            "标准 A0 横版尺寸，直接送印无压力",
            "LuaLaTeX 原生兼容矢量 TikZ / pgfplots",
        ],
        "highlights_en": [
            "16+ built-in university color themes under colorthemes/",
            "Print-ready A0 landscape layout",
            "Native LuaLaTeX + TikZ/pgfplots vector rendering",
        ],
        "options_table": [
            ("\\usecolortheme", "gemini/mit/kit/rochester 等", "gemini", "配色主题"),
            ("size", "a0 / a1", "a0", "物理尺寸"),
        ],
        "ai_tips_zh": [
            "必须使用 LuaLaTeX 编译；三栏宽度之和预留适当 \\sepwidth。",
        ],
        "troubleshooting_zh": [
            "整体字号偏小：在 beamerposter 选项调整 scale。",
        ],
    },
    {
        "id": "posters/china3dv-poster",
        "category": "posters", "slug": "china3dv-poster",
        "name_zh": "china3dv-poster 计算机视觉会议海报",
        "name_en": "China3DV Conference Poster",
        "tagline_zh": "清爽宽幅横版 3D/CV 学术海报模板（MIT）",
        "tagline_en": "Clean landscape computer-vision conference poster template",
        "description_zh": "面向 3D 视觉与 AI 会议设计的横版学术海报模板（china3dv_poster.sty），布局直观紧凑，LuaLaTeX 约 2.6 秒极速出图。",
        "description_en": "MIT-licensed landscape poster template tailored for computer vision and 3D/AI conferences, compiling cleanly in ~2.6 seconds with LuaLaTeX.",
        "lang": "en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "yxlao", "upstream_url": "https://github.com/yxlao/china3dv-poster-template", "stars": 3,
        "entry": "main.tex", "cls_file": "china3dv_poster.sty", "work_dir": ".",
        "compile_cmd": "latexmk -lualatex main.tex",
        "manual_cmd": "lualatex main.tex && lualatex main.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "会议", "CV", "横版", "MIT"],
        "highlights_zh": [
            "MIT 协议，单样式文件极易修改配色与栏数",
            "约 2.6 秒完成 LuaLaTeX 编译",
        ],
        "highlights_en": [
            "MIT licensed and easy to restyle",
            "Fast ~2.6s LuaLaTeX build",
        ],
        "options_table": [
            ("china3dv_poster.sty", "样式文件", "默认", "海报标题栏与版面样式"),
        ],
        "ai_tips_zh": [
            "使用 LuaLaTeX 编译 main.tex。",
        ],
        "troubleshooting_zh": [
            "替换为自己会议尺寸时修改 beamerposter 物理宽高参数。",
        ],
    },

    # --- HOMEWORK & EXAMS (7) ---
    {
        "id": "homework-exams/latex-homework",
        "category": "homework-exams", "slug": "latex-homework",
        "name_zh": "latex-homework 经典课程作业模板",
        "name_en": "LaTeX Homework Template",
        "tagline_zh": "清晰规范的理工科课程作业、证明题与解答单文件模板",
        "tagline_en": "Clean single-file LaTeX template for STEM homework sets",
        "description_zh": "MIT 协议单文件课程作业模板，含封面页、自动页眉页脚、灵活题号 homeworkProblem 环境与多步公式推导示例。",
        "description_en": "Popular MIT-licensed single-file problem-set template with cover page, running headers, flexible numbering, and math proof examples.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Josh Davis (jdavis)", "upstream_url": "https://github.com/jdavis/latex-homework-template", "stars": 1211,
        "entry": "homework.tex", "cls_file": "单文件 (article)", "work_dir": ".",
        "compile_cmd": "latexmk -pdf homework.tex",
        "manual_cmd": "pdflatex homework.tex && pdflatex homework.tex",
        "compile_status": "verified",
        "tags": ["作业", "习题", "数学", "单文件", "MIT"],
        "highlights_zh": [
            "单文件极简架构，修改头部信息即可提交作业",
            "支持自定义题号跳过未布置习题",
            "0.8 秒极速编译",
        ],
        "highlights_en": [
            "Single-file structure with editable metadata block",
            "Supports arbitrary problem numbering",
            "Compiles in 0.8 seconds",
        ],
        "options_table": [
            ("\\hmwkTitle", "文本", "Homework #2", "作业标题"),
            ("\\hmwkClass", "文本", "Calculus", "课程名"),
            ("\\hmwkAuthorName", "文本", "姓名", "学生姓名"),
        ],
        "ai_tips_zh": [
            "中文作业可将 article 改为 ctexart 并用 XeLaTeX 编译。",
        ],
        "troubleshooting_zh": [
            "删减示例图引用即可在无 images/ 时独立编译。",
        ],
    },
    {
        "id": "homework-exams/exam-zh",
        "category": "homework-exams", "slug": "exam-zh",
        "name_zh": "exam-zh 中文标准试卷模板",
        "name_en": "exam-zh (Chinese Exam Class)",
        "tagline_zh": "高度还原国内高考/期末标准排版的中文试卷与解答宏包",
        "tagline_en": "Standardized Chinese exam paper class modeled on Gaokao layouts",
        "description_zh": "现代 LaTeX3 开发的中文试卷模板，含标准卷头、注意事项、自动分列选择题选项、填空横线、解答题分值标注与参考答案开关。",
        "description_en": "Modern LaTeX3 Chinese exam class featuring authentic headers, auto-aligned choices, fill-in-the-blank lines, scoring markers, and solution toggles.",
        "lang": "zh", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "xkwxdyy", "upstream_url": "https://github.com/xkwxdyy/exam-zh", "stars": 59,
        "entry": "example-single.tex", "cls_file": "exam-zh.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex example-single.tex",
        "manual_cmd": "xelatex example-single.tex && xelatex example-single.tex",
        "compile_status": "verified",
        "tags": ["试卷", "高考", "中文", "选择题", "LPPL"],
        "highlights_zh": [
            "智能 choices 环境根据选项长度自动排列 1/2/4 列",
            "同时附带单栏与多栏试卷示例",
            "支持一键隐藏或显示参考答案与解析",
        ],
        "highlights_en": [
            "Smart choices environment auto-arranges 1, 2, or 4 columns",
            "Ships with both single- and multi-column demos",
            "Toggleable teacher solution keys",
        ],
        "options_table": [
            ("solution", "show-stay / hide", "默认", "答案显示开关"),
            ("font", "mac / windows / fandol", "自动", "中文字体方案"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译；选择题统一使用 choices 环境。",
        ],
        "troubleshooting_zh": [
            "页数或题号异常：连跑两遍 xelatex。",
        ],
    },
    {
        "id": "homework-exams/gaokaotex",
        "category": "homework-exams", "slug": "gaokaotex",
        "name_zh": "GaokaoTeX 模拟试卷与答题卡套装",
        "name_en": "GaokaoTeX (Exams & Answer Sheets)",
        "tagline_zh": "支持 A3/A4 试卷、A/B 答题卡、双栏与密封线的中文试卷模板",
        "tagline_en": "XeLaTeX suite for A3/A4 exams, A/B answer sheets, and sealing lines",
        "description_zh": "开源 MIT 协议中文考试全套模板，同时提供 A3/A4 试卷（exam-a3/a4.tex）及配套 A/B 答题卡（answer-a3/a4*.tex），支持双栏排版、密封线与自定义题目环境。",
        "description_en": "MIT-licensed Chinese exam toolkit providing A3/A4 exam papers plus matching A/B answer sheets with sealing lines and two-column layouts.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "SuiYueMengHen", "upstream_url": "https://github.com/SuiYueMengHen/GaokaoTeX", "stars": 0,
        "entry": "exam-a4.tex", "cls_file": "gaokao*.sty/cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex exam-a4.tex",
        "manual_cmd": "xelatex exam-a4.tex && xelatex exam-a4.tex",
        "compile_status": "verified",
        "tags": ["试卷", "答题卡", "A3", "A4", "密封线", "MIT"],
        "highlights_zh": [
            "MIT 协议，体积极轻（约 68 KB），编译仅 1.4 秒",
            "同时覆盖 A3 双栏试卷、A4 单栏试卷及对应 A/B 答题卡",
            "内容与版式分离（exam-content.tex / answer-*-content.tex）",
        ],
        "highlights_en": [
            "MIT licensed, ultra-light (~68 KB), builds in 1.4 seconds",
            "Covers A3/A4 exams plus matching A/B answer sheets",
            "Separates content from layout files cleanly",
        ],
        "options_table": [
            ("exam-a3.tex / exam-a4.tex", "试卷入口", "exam-a4.tex", "选择 A3 双栏或 A4 单栏"),
            ("answer-a3.tex / answer-a4.tex", "答题卡入口", "-", "生成配套答题卡"),
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 编译；录题时编辑 exam-content.tex，版式无需改动。",
        ],
        "troubleshooting_zh": [
            "密封线与页码错位：运行两遍 xelatex 刷新绝对定位。",
        ],
    },
    # --- WAVE 3 EXPANSION (+18 templates -> 57 total) ---
    {
        "id": "notes/songti-morandi-note",
        "category": "notes", "slug": "songti-morandi-note",
        "name_zh": "宋体莫兰迪高颜值笔记模板",
        "name_en": "Songti Morandi Note Template",
        "tagline_zh": "宋体排版搭配莫兰迪低饱和度色块的中文复习笔记模板",
        "tagline_en": "Aesthetic Chinese note template with Songti serif and Morandi palette",
        "description_zh": "基于宋体与低饱和度莫兰迪配色的中文笔记模板，自带柔和定理框、概念框与目录排版，本仓库已添加 macOS / 系统字体自动回退。",
        "description_en": "Refined Chinese review notes using Songti serif and muted Morandi color boxes. Patched with graceful font fallback for macOS/Linux.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "hongyulyu714-prog", "upstream_url": "https://github.com/hongyulyu714-prog/LaTeX-Songti-Morandi-Template", "stars": 2,
        "entry": "main.tex", "cls_file": "单文件 (article + babel)", "work_dir": ".",
        "compile_cmd": "xelatex main.tex && xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["笔记", "莫兰迪", "宋体", "中文", "MIT"],
        "highlights_zh": [
            "MIT 协议，柔和莫兰迪配色适合长时间复习阅读",
            "已配置 Noto Serif CJK SC 不存在时自动回退至 Songti SC",
        ],
        "highlights_en": [
            "MIT licensed with calm, low-saturation Morandi accent boxes",
            "Includes automatic font fallback to Songti SC when Noto Serif CJK is unavailable",
        ],
        "options_table": [("babelfont", "字体名", "Noto Serif CJK SC / Songti SC", "中英混排字体")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 main.tex，Linux 环境若无 Songti SC 可改为 FandolSong-Regular。"],
        "troubleshooting_zh": ["字体报错：确保已安装 Noto Serif CJK SC 或 Songti SC。"],
    },
    {
        "id": "notes/traviscj-notes",
        "category": "notes", "slug": "traviscj-notes",
        "name_zh": "traviscj 极简英文课程笔记模板",
        "name_en": "Travis C. Johnson Notes Template",
        "tagline_zh": "Unlicense 公有领域、仅 16 KB 的清爽单文件学术笔记模板",
        "tagline_en": "Minimalist Unlicense single-file LaTeX notes template",
        "description_zh": "零冗余、极速编译的英文课堂/技术笔记模板，适合日常速记与公式整理。",
        "description_en": "An ultra-lightweight public-domain notes template ideal for quick technical write-ups and lecture summaries.",
        "lang": "en", "engine": "pdfLaTeX", "license": "Unlicense", "origin": "github",
        "author": "Travis C. Johnson", "upstream_url": "https://github.com/traviscj/latex-notes-template", "stars": 6,
        "entry": "latex_notes_template.tex", "cls_file": "单文件 (article)", "work_dir": ".",
        "compile_cmd": "latexmk -pdf latex_notes_template.tex", "manual_cmd": "pdflatex latex_notes_template.tex",
        "compile_status": "verified",
        "tags": ["笔记", "单文件", "极简", "Unlicense", "英文"],
        "highlights_zh": ["Unlicense 公有领域，体积仅 16 KB，1 秒出稿"],
        "highlights_en": ["Public domain (Unlicense), 16 KB, compiles in ~1 second"],
        "options_table": [("geometry", "页边距", "默认", "紧凑单页笔记布局")],
        "ai_tips_zh": ["使用 pdfLaTeX 编译即可，非常适合 AI 直接生成单篇笔记。"],
        "troubleshooting_zh": ["如需中文请改用 ctexart + XeLaTeX。"],
    },
    {
        "id": "notes/thu-ama-cheatsheet",
        "category": "notes", "slug": "thu-ama-cheatsheet",
        "name_zh": "清华应用近世代数考试速查表模板",
        "name_en": "THU AMA Exam Cheatsheet",
        "tagline_zh": "高密度多栏公式卡片排版，专为开卷考试 A4 小抄/知识速查设计",
        "tagline_en": "High-density multi-column Chinese/math exam cheatsheet template",
        "description_zh": "CC-BY-4.0 协议的高密度中文数学速查表模板（仅 64 KB），极紧凑多栏布局在一两页内清晰容纳大量定义、引理与公式。",
        "description_en": "Compact CC-BY-4.0 multi-column cheatsheet template packing algebraic definitions, lemmas, and formulas neatly onto two dense pages.",
        "lang": "zh", "engine": "XeLaTeX", "license": "CC-BY-4.0", "origin": "github",
        "author": "duskmoon314", "upstream_url": "https://github.com/duskmoon314/thu-ama-cheatsheet", "stars": 3,
        "entry": "main.tex", "cls_file": "单文件 (ctexart + multicol)", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex",
        "compile_status": "verified",
        "tags": ["速查表", "Cheatsheet", "数学", "多栏", "中文", "CC-BY-4.0"],
        "highlights_zh": ["极高信息密度，非常适合制作期末开卷速查卡与公式总表", "CC-BY-4.0 协议，XeLaTeX 约 2 秒完成编译"],
        "highlights_en": ["Ultra-dense multi-column layout ideal for open-book exam sheets", "CC-BY-4.0 licensed, builds in ~2s with XeLaTeX"],
        "options_table": [("multicols", "栏数", "默认", "按内容密度调节栏数")],
        "ai_tips_zh": ["保持每条定理简短紧凑，尽量使用行内公式节省纵向空间。"],
        "troubleshooting_zh": ["内容溢出页脚：适当缩减字号或精简表述。"],
    },
    {
        "id": "posters/lu-tikzposter",
        "category": "posters", "slug": "lu-tikzposter",
        "name_zh": "LU-tikzposter 隆德大学 TikZ 学术海报",
        "name_en": "Lund University TikZ Poster",
        "tagline_zh": "基于 tikzposter 的 A0 横版/竖版双规格科研会议海报模板",
        "tagline_en": "A0 landscape & portrait academic poster built on tikzposter",
        "description_zh": "MIT 协议 tikzposter 会议海报主题，同时附带横版与竖版示例 PDF（example_landscape.pdf / example_portrait.pdf），色块层次分明。",
        "description_en": "MIT-licensed tikzposter conference theme with distinct block styling and landscape/portrait A0 examples.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "David Gillsjo", "upstream_url": "https://github.com/DavidGillsjo/LU-tikzposter", "stars": 5,
        "entry": "luposter.tex", "cls_file": "lutheme.sty + tikzposter.cls", "work_dir": ".",
        "compile_cmd": "pdflatex luposter.tex", "manual_cmd": "pdflatex luposter.tex",
        "compile_status": "needs_pkg",
        "tags": ["学术海报", "tikzposter", "A0", "横竖双版", "MIT"],
        "highlights_zh": ["MIT 协议，自带横版与竖版 A0 高清示例 PDF", "基于 tikzposter 原生矢量绘制色块与圆角"],
        "highlights_en": ["MIT licensed with bundled landscape and portrait A0 examples", "Pure vector blocks powered by tikzposter"],
        "options_table": [("landscape / portrait", "方向", "landscape", "切换横竖版 A0")],
        "ai_tips_zh": ["编译前请检查 luposter.tex 中示例图片路径并替换为个人图表；仓库内含 example_landscape.pdf 供预览。"],
        "troubleshooting_zh": ["已将 lutheme.sty 中未附带的商业字体 AGaramondPro/FrutigerLTStd 切换为可移植字体回退，使用 XeLaTeX 干净编译（rc=0，1 页，856.3 KB）。"],
    },
    {
        "id": "posters/tudoposter",
        "category": "posters", "slug": "tudoposter",
        "name_zh": "tudoposter 多特蒙德工大 A0 竖版学术海报",
        "name_en": "TU Dortmund A0 Portrait Poster",
        "tagline_zh": "清爽现代的 A0 竖版 beamerposter 会议海报（LuaLaTeX）",
        "tagline_en": "Clean A0 portrait conference poster using beamerposter",
        "description_zh": "MIT 协议竖版学术海报模板，排版干净大气、留白考究，与横版 gemini 形成互补。",
        "description_en": "MIT-licensed portrait A0 conference poster complementing landscape themes like gemini.",
        "lang": "en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Maximilian Noethe", "upstream_url": "https://github.com/maxnoe/tudoposter", "stars": 6,
        "entry": "poster.tex", "cls_file": "beamerthemetudoposter.sty", "work_dir": ".",
        "compile_cmd": "latexmk -lualatex poster.tex", "manual_cmd": "lualatex poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "A0", "竖版", "beamerposter", "MIT"],
        "highlights_zh": ["MIT 协议，标准 A0 竖版尺寸，补充竖版海报缺口", "LuaLaTeX 编译干净稳定"],
        "highlights_en": ["MIT licensed, standard A0 portrait layout", "Clean LuaLaTeX compilation"],
        "options_table": [("size", "a0", "a0", "物理尺寸")],
        "ai_tips_zh": ["使用 LuaLaTeX 编译 poster.tex。"],
        "troubleshooting_zh": ["如更换单位配色，直接修改 beamerthemetudoposter.sty 颜色定义。"],
    },
    {
        "id": "slides/sunyancn-beamer",
        "category": "slides", "slug": "sunyancn-beamer",
        "name_zh": "SunYanCN 中文学术 Beamer 模板",
        "name_en": "SunYanCN Chinese Academic Beamer",
        "tagline_zh": "MIT 协议高星中文学术汇报 Beamer 幻灯片模板",
        "tagline_en": "Popular MIT-licensed Chinese academic Beamer theme",
        "description_zh": "GitHub 近 300 星的实用中文学术汇报 Beamer 模板，涵盖目录、研究方法、实验数据、算法代码与 Future Work 完整框架。",
        "description_en": "A popular 280+ star MIT-licensed Chinese academic presentation template structured for research talks and group meetings.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "SunYanCN", "upstream_url": "https://github.com/SunYanCN/Latex-Beamer-Template", "stars": 287,
        "entry": "slides.tex", "cls_file": "beamercolorthemesustech.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex slides.tex", "manual_cmd": "xelatex slides.tex && xelatex slides.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "中文", "组会", "学术汇报", "MIT"],
        "highlights_zh": ["MIT 协议，287 星，结构直接面向 AI/CS 组会汇报", "附带 25 页完整示例含算法与代码展示"],
        "highlights_en": ["MIT licensed, 287 stars, structured for ML/CS research talks", "25-slide sample covering algorithms and code"],
        "options_table": [("aspectratio", "43 / 169", "43", "按需切换宽屏比例")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 slides.tex；部分字体警告不影响 PDF 输出。"],
        "troubleshooting_zh": ["已将 Windows 专有字体 SimHei/Microsoft YaHei 替换为跨平台 ctex Fandol 字体，XeLaTeX 干净编译（rc=0，25 页，844 KB）。"],
    },
    {
        "id": "slides/pku-beamer-2026",
        "category": "slides", "slug": "pku-beamer-2026",
        "name_zh": "minimalist-pku-beamer-2026 极简北大红 Beamer",
        "name_en": "Minimalist PKU Beamer 2026",
        "tagline_zh": "2026 新锐极简北京大学风 16:9 Beamer，原生支持中文宋体",
        "tagline_en": "Modern 2026 minimalist PKU-style 16:9 Beamer theme",
        "description_zh": "MIT 协议 16:9 宽屏极简北大风格幻灯片（PekingU.sty），视觉克制现代，原生适配 macOS Songti SC 中文排版。",
        "description_en": "Clean 2026 minimalist Peking University inspired 16:9 Beamer theme with native Chinese Songti support.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "rexera", "upstream_url": "https://github.com/rexera/minimalist-pku-beamer-2026", "stars": 66,
        "entry": "main.tex", "cls_file": "PekingU.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "北大", "16:9", "极简", "双语", "MIT"],
        "highlights_zh": ["MIT 协议，现代极简 16:9 北大红配色", "5 秒快速编译，中英文混排清爽"],
        "highlights_en": ["MIT licensed minimalist 16:9 PKU crimson palette", "Fast ~5s build with crisp CN/EN typography"],
        "options_table": [("PekingU.sty", "主题文件", "默认", "自定义配色与页眉页脚")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 main.tex；Linux 上将 Songti SC 替换为 FandolSong 即可。"],
        "troubleshooting_zh": ["导航栏拥挤时缩短 \\section 标题字数。"],
    },
    {
        "id": "slides/dlut-beamer-v2",
        "category": "slides", "slug": "dlut-beamer-v2",
        "name_zh": "DLUT-Beamer-Slide-V2 大连理工简约现代 Beamer",
        "name_en": "DLUT Beamer Slide V2",
        "tagline_zh": "清爽蓝色系、适合开题与答辩的现代高校 Beamer 主题",
        "tagline_en": "Clean modern Dalian University of Technology Beamer theme",
        "description_zh": "基于 DLUT.sty 的简约高校演示文稿主题，配色冷静大气、公式与目录层次分明，编译约 7 秒。",
        "description_en": "Clean blue-toned university presentation theme built on DLUT.sty for proposals, defenses, and academic talks.",
        "lang": "zh", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "iamjarryfeng", "upstream_url": "https://github.com/iamjarryfeng/DLUT-Beamer-Slide-V2", "stars": 105,
        "entry": "slide.tex", "cls_file": "DLUT.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex slide.tex", "manual_cmd": "xelatex slide.tex && xelatex slide.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "大连理工", "蓝色", "中文", "LPPL"],
        "highlights_zh": ["单样式 DLUT.sty + slide.tex，轻量易上手", "27 页示例覆盖开题与多行公式"],
        "highlights_en": ["Single-style DLUT.sty with low learning curve", "27-slide sample including thesis outline and math"],
        "options_table": [("DLUT.sty", "样式文件", "默认", "配色与标题栏")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 slide.tex。"],
        "troubleshooting_zh": ["章节导航未更新时连跑两遍 xelatex。"],
    },
    {
        "id": "slides/ruc-beamer",
        "category": "slides", "slug": "ruc-beamer",
        "name_zh": "RUC-Beamer-Theme 中国人民大学 Beamer 主题",
        "name_en": "RUC Beamer Theme",
        "tagline_zh": "人大红风格、结构清晰的毕业开题与课程汇报 Beamer",
        "tagline_en": "Renmin University of China red Beamer theme",
        "description_zh": "MIT 协议单样式高校演示模板（RenminUniv.sty），自带 29 页开题答辩示例与清晰的顶部导航栏。",
        "description_en": "MIT-licensed single-style university Beamer theme (RenminUniv.sty) with a 29-slide proposal sample.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "GohUnTsuan", "upstream_url": "https://github.com/GohUnTsuan/RUC-Beamer-Theme", "stars": 49,
        "entry": "slide.tex", "cls_file": "RenminUniv.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex slide.tex", "manual_cmd": "xelatex slide.tex && xelatex slide.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "人大", "人文社科", "中文", "MIT"],
        "highlights_zh": ["MIT 协议，单文件 RenminUniv.sty 方便改编", "经典人大红学术视觉，适配开题与答辩"],
        "highlights_en": ["MIT licensed and easy to adapt for any department", "Classic crimson palette suited for academic defenses"],
        "options_table": [("RenminUniv.sty", "样式文件", "默认", "配色与校徽页眉")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 slide.tex。"],
        "troubleshooting_zh": ["导航进度条未刷新：运行两遍 xelatex。"],
    },
    {
        "id": "thesis/tongjithesis",
        "category": "thesis", "slug": "tongjithesis",
        "name_zh": "TongjiThesis 同济大学学位论文模板",
        "name_en": "TongjiThesis (Tongji Univ.)",
        "tagline_zh": "功能全面的同济本/硕/博学位论文与开题/中期模板",
        "tagline_en": "Comprehensive Tongji University thesis, proposal, and midterm class",
        "description_zh": "由 TJ-CSCCG 维护的同济学位论文模板，涵盖本科/硕士/博士论文、开题报告、中期检查、书脊与英文版。本仓库已适配 gb7714-2015 与 fontset=fandol。",
        "description_en": "Maintained by TJ-CSCCG supporting bachelor/master/doctoral theses, proposals, midterms, and spines. Configured for gb7714-2015 & fandol fonts.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "TJ-CSCCG", "upstream_url": "https://github.com/TJ-CSCCG/TongjiThesis", "stars": 487,
        "entry": "main.tex", "cls_file": "style/tongjithesis.cls", "work_dir": ".",
        "compile_cmd": "TEXINPUTS=\"style//:\" xelatex main.tex", "manual_cmd": "TEXINPUTS=\"style//:\" xelatex main.tex && biber main && TEXINPUTS=\"style//:\" xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "同济", "硕博", "开题", "LPPL"],
        "highlights_zh": ["同时覆盖毕业论文、开题、中期、英文版与书脊", "已适配 TeX Live 2025（gb7714-2015 + fandol）"],
        "highlights_en": ["Covers thesis, proposal, midterm, English version, and spine", "Adjusted for TeX Live 2025 (gb7714-2015 + fandol)"],
        "options_table": [("degree", "bachelor/master/doctor", "bachelor", "学位类别"), ("fontset", "auto / fandol / mac", "fandol", "字体选项")],
        "ai_tips_zh": ["类文件位于 style/ 下，手动编译时添加 TEXINPUTS=\"style//:\"。"],
        "troubleshooting_zh": ["TeX Live 2025 无 gb7714-2025，请保持 gb7714-2015 或升级发行版。"],
    },
    {
        "id": "thesis/hfuttug-thesis",
        "category": "thesis", "slug": "hfuttug-thesis",
        "name_zh": "HFUT_Thesis 合肥工业大学学位论文模板",
        "name_en": "HFUT Thesis Template",
        "tagline_zh": "轻量规范、开箱即编译的合工大学位论文模板",
        "tagline_en": "Lightweight, out-of-the-box thesis template for HFUT",
        "description_zh": "HFUTTUG 维护的本/硕/博学位论文模板，自带 hfutthesis.cls 与 hfutsetup.tex，4 秒内本地 XeLaTeX 编译完成。",
        "description_en": "Maintained by HFUTTUG with prebuilt hfutthesis.cls, centralized hfutsetup.tex, and ~4s XeLaTeX builds.",
        "lang": "zh", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "HFUTTUG", "upstream_url": "https://github.com/HFUTTUG/HFUT_Thesis", "stars": 226,
        "entry": "main.tex", "cls_file": "hfutthesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "合工大", "中文", "LPPL"],
        "highlights_zh": ["仓库仅 632 KB，编译仅 3.8 秒", "清晰分离 hfutsetup.tex 与正文内容"],
        "highlights_en": ["Compact (~632 KB) with ~3.8s build time", "Clean metadata separation in hfutsetup.tex"],
        "options_table": [("hfutsetup.tex", "元数据", "-", "填写题目、姓名、导师、学院")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 main.tex。"],
        "troubleshooting_zh": ["字体缺失时调整 hfutsetup.tex 字体参数。"],
    },
    {
        "id": "resumes/cleancv",
        "category": "resumes", "slug": "cleancv",
        "name_zh": "CleanCV 极简模块化现代学术 CV",
        "name_en": "CleanCV",
        "tagline_zh": "优雅克制、适合学者与研究生的英文多页 CV 模板",
        "tagline_en": "Modern, minimal, and modular LaTeX academic CV template",
        "description_zh": "MIT 协议模块化英文简历/CV 模板，内置出版物（等贡献/通讯标记）、报告与授课经历，示例采用爱因斯坦档案排版，极具品位。",
        "description_en": "MIT-licensed modular academic CV featuring publication markers, invited talks, and crisp section balance.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Gilad Turok", "upstream_url": "https://github.com/giladturok/CleanCV", "stars": 44,
        "entry": "main.tex", "cls_file": "cleancv.sty", "work_dir": ".",
        "compile_cmd": "latexmk -pdf main.tex", "manual_cmd": "pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["简历", "学术CV", "出版物", "极简", "MIT"],
        "highlights_zh": ["MIT 协议，专为学术申请、PhD/博后与教职设计", "清晰呈现共一/通讯标记与多页学术经历"],
        "highlights_en": ["MIT licensed, built for PhD/postdoc/faculty applications", "Clean handling of equal-contribution and corresponding-author markers"],
        "options_table": [("cleancv.sty", "样式文件", "默认", "配色与间距微调")],
        "ai_tips_zh": ["使用 pdfLaTeX 编译 main.tex，内容可直接分模块增删。"],
        "troubleshooting_zh": ["无特殊依赖，约 4 秒完成编译。"],
    },
    {
        "id": "resumes/chinese-resume-work",
        "category": "resumes", "slug": "chinese-resume-work",
        "name_zh": "中文求职简历 LaTeX 模板",
        "name_en": "Chinese Work Resume Template",
        "tagline_zh": "专为国内互联网/校招/社招定制的高颜值单页中文简历",
        "tagline_en": "One-page Chinese job-application resume template",
        "description_zh": "MIT 协议单页中文求职简历（work-resume.tex），结构清晰紧凑，包含头像位、求职意向、教育背景、工作经历与项目亮点。",
        "description_en": "MIT-licensed single-page Chinese resume tailored for industry recruiting and campus hiring.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "kody1126", "upstream_url": "https://github.com/kody1126/Chinese-resume-template-work", "stars": 96,
        "entry": "work-resume.tex", "cls_file": "单文件 (article + ctex)", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex work-resume.tex", "manual_cmd": "xelatex work-resume.tex",
        "compile_status": "verified",
        "tags": ["简历", "中文", "校招", "单页", "MIT"],
        "highlights_zh": ["MIT 协议，直接面向国内求职场景", "3.5 秒即可完成 XeLaTeX 编译出单页 PDF"],
        "highlights_en": ["MIT licensed, tailored for Chinese tech/industry hiring", "Compiles cleanly to 1 page in ~3.5s"],
        "options_table": [("work-resume.tex", "主文件", "默认", "单文件直接修改内容")],
        "ai_tips_zh": ["务必保持严格一页；使用 XeLaTeX 编译。"],
        "troubleshooting_zh": ["注意替换个人证件照文件并保持合适纵横比。"],
    },
    {
        "id": "homework-exams/nsfc-application",
        "category": "homework-exams", "slug": "nsfc-application",
        "name_zh": "NSFC 国家自然科学基金申请书正文模板（2026 版）",
        "name_en": "NSFC Grant Application Template (2026)",
        "tagline_zh": "千星 MIT 协议国自然面上项目正文 LaTeX 模板（含 GB/T 7714）",
        "tagline_en": "1k+ star MIT-licensed NSFC grant proposal body template",
        "description_zh": "由社区长期维护的国家自然科学基金申请书（面上项目）正文 LaTeX 模板，已更新至 2026 版提纲，内置 gbt7714.sty 参考文献格式。",
        "description_en": "Community-maintained MIT-licensed LaTeX template matching the 2026 NSFC grant proposal outline with GB/T 7714 bibliography.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Ruzim", "upstream_url": "https://github.com/Ruzim/NSFC-application-template-latex", "stars": 1067,
        "entry": "nsfc-temp.tex", "cls_file": "gbt7714.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex nsfc-temp.tex", "manual_cmd": "xelatex nsfc-temp.tex && bibtex nsfc-temp && xelatex nsfc-temp",
        "compile_status": "verified",
        "tags": ["基金申请", "国自然", "NSFC", "中文", "MIT", "高星"],
        "highlights_zh": ["1000+ 星口碑之作，跟进 2026 版官方提纲结构", "内置 GB/T 7714 文献样式，2 秒极速编译"],
        "highlights_en": ["1,000+ stars, updated for the 2026 NSFC outline", "Bundled GB/T 7714 styling, compiles in ~2 seconds"],
        "options_table": [("nsfc-temp.tex", "主文件", "默认", "按提纲分节撰写研究内容")],
        "ai_tips_zh": ["提交前请务必核对当年基金委官方最新 Word 提纲与字数要求。"],
        "troubleshooting_zh": ["字体警告时在导言区切换本机仿宋/楷体/宋体。"],
    },
    {
        "id": "homework-exams/sysu-labreport",
        "category": "homework-exams", "slug": "sysu-labreport",
        "name_zh": "中山大学物理与天文学院实验报告模板",
        "name_en": "SYSU Physics Lab Report Template",
        "tagline_zh": "含预习报告、实验记录、分析讨论与物理势能图的高颜值实验报告",
        "tagline_en": "Physics lab report template with prelab, data tables, and diagrams",
        "description_zh": "专为物理实验课程打造的 MIT 协议中文报告模板，自带得分栏封面、目录、光电效应示例、公式、参考文献与矢量势能示意图。",
        "description_en": "MIT-licensed physics lab report template covering prelab, measurements, error analysis, references, and vector plots.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "huanyushi", "upstream_url": "https://github.com/huanyushi/SYSU-SPA-Labreport-Template", "stars": 27,
        "entry": "main.tex", "cls_file": "Settings.tex", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["实验报告", "物理", "中山大学", "中文", "MIT"],
        "highlights_zh": ["封面自带预习/记录/分析/总成绩规范评分框", "适合所有高校物理及理工实验课程快速改造"],
        "highlights_en": ["Structured grading cover for prelab, logs, and analysis", "Easy to adapt for any university physics lab course"],
        "options_table": [("Settings.tex", "配置", "-", "集中修改课程名与版面样式")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 main.tex，实验数据表建议使用 booktabs + siunitx。"],
        "troubleshooting_zh": ["目录或参考文献未更新：连跑两遍 xelatex 或使用 latexmk。"],
    },
    {
        "id": "homework-exams/shu-labreport",
        "category": "homework-exams", "slug": "shu-labreport",
        "name_zh": "上海大学课程实验报告模板",
        "name_en": "SHU Course Lab Report Template",
        "tagline_zh": "轻量简洁的计算机/操作系统实验报告封面与正文类",
        "tagline_en": "Compact Chinese course lab report class",
        "description_zh": "LPPL-1.3c 协议轻量实验报告类（shu-lab-report.cls），涵盖组号、学号姓名、实验目的、环境与设计实现章节。",
        "description_en": "Compact LPPL-1.3c Chinese lab report class covering objectives, environment setup, and implementation sections.",
        "lang": "zh", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "LuminolT", "upstream_url": "https://github.com/LuminolT/SHU-Lab-Report-Template", "stars": 17,
        "entry": "shu-lab-report.tex", "cls_file": "shu-lab-report.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex shu-lab-report.tex", "manual_cmd": "xelatex shu-lab-report.tex",
        "compile_status": "verified",
        "tags": ["实验报告", "计算机", "上海大学", "中文", "LPPL"],
        "highlights_zh": ["体积仅 252 KB，结构直白适合课程作业提交"],
        "highlights_en": ["Compact (~252 KB) and straightforward for weekly lab reports"],
        "options_table": [("shu-lab-report.cls", "文类", "默认", "实验报告封面字段")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 shu-lab-report.tex。"],
        "troubleshooting_zh": ["已将默认字体选项由 chinesefont=founder 切换为可移植 chinesefont=ctexfont（Fandol），XeLaTeX 干净编译（rc=0，2 页，87.9 KB）。"],
    },
    {
        "id": "homework-exams/nju-report",
        "category": "homework-exams", "slug": "nju-report",
        "name_zh": "NJUReport 南京大学通用课程作业报告模板",
        "name_en": "NJU Course Report Template",
        "tagline_zh": "Apache-2.0 协议、2 秒出稿的清爽中文课程报告封面模板",
        "tagline_en": "Apache-2.0 lightweight Chinese university course report template",
        "description_zh": "结构简洁大气的通用中文课程作业/调研报告类（NJUReport.cls），含简洁封面、小节编号与参考文献。",
        "description_en": "Clean Apache-2.0 Chinese course report class with minimal cover, structured sections, and bibliography.",
        "lang": "zh", "engine": "XeLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "Sensente", "upstream_url": "https://github.com/Sensente/NJU_LaTex_Template", "stars": 19,
        "entry": "main.tex", "cls_file": "NJUReport.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["课程报告", "作业", "南京大学", "中文", "Apache-2.0"],
        "highlights_zh": ["Apache-2.0 协议，仅 2 秒编译完成", "适合各类课程调研报告、读书报告与大作业"],
        "highlights_en": ["Apache-2.0 licensed, builds in ~2 seconds", "Well-suited for term reports and essays"],
        "options_table": [("NJUReport.cls", "文类", "默认", "修改校徽或颜色即可适配任何高校")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 main.tex。"],
        "troubleshooting_zh": ["参考文献未显示时运行 bibtex 后再编译。"],
    },
    {
        "id": "books/ctexbook-template",
        "category": "books", "slug": "ctexbook-template",
        "name_zh": "ctexbook-template 极简中文书籍模板",
        "name_en": "Minimal ctexbook Chinese Book",
        "tagline_zh": "MIT 协议单文件中文书籍入门范本（含前言、代码、定理框与索引）",
        "tagline_en": "Minimal MIT-licensed Chinese book starter built on ctexbook",
        "description_zh": "结构清爽的单文件中文书籍模板（book.tex），演示封面、目录、前言、章节、插图（Transformer 示例）、定理框与书末索引。",
        "description_en": "Clean single-file Chinese book starter demonstrating cover, TOC, preface, chapters, figures, theorems, and index.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Mathew Shen", "upstream_url": "https://github.com/shenxiangzhuang/ctexbook-template", "stars": 6,
        "entry": "book.tex", "cls_file": "单文件 (ctexbook)", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex book.tex", "manual_cmd": "xelatex book.tex && makeindex book && xelatex book.tex",
        "compile_status": "verified",
        "tags": ["书籍", "中文", "ctexbook", "入门", "索引", "MIT"],
        "highlights_zh": ["MIT 协议，单文件无复杂宏包负担，极适合新手入门", "完整演示代码、插图与书末自动索引"],
        "highlights_en": ["MIT licensed, easy single-file entry point", "Demonstrates figures, listings, theorem boxes, and indexing"],
        "options_table": [("book.tex", "主文件", "默认", "可直接增补 \\chapter")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 book.tex。"],
        "troubleshooting_zh": ["索引未生成：运行 makeindex book 后重编译。"],
    },
    # --- WAVE 4 (+8 projects -> 65 total, 9 categories) ---
    {
        "id": "slides/urinx-latex-ppt",
        "category": "slides", "slug": "urinx-latex-ppt",
        "name_zh": "Urinx/LaTeX-PPT-Template 七色学术 PPT 合集",
        "name_en": "Urinx 7-Theme LaTeX PPT Collection",
        "tagline_zh": "一套仓库打包血红/暮投蓝/帝王金/紫晶等 7 套大气学术 PPT 主题",
        "tagline_en": "Apache-2.0 collection of 7 color-coded academic Beamer PPT themes",
        "description_zh": "Apache-2.0 协议多主题幻灯片集合，内含 amethyst_purple、blood_red、emperor_gold、jet_black、mutou_ran_blue、northeast_silver、sky_gray 共 7 套开箱即用的配色方案。",
        "description_en": "Apache-2.0 collection bundling 7 ready-to-compile Beamer color themes in one lightweight repository.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "Urinx", "upstream_url": "https://github.com/Urinx/LaTeX-PPT-Template", "stars": 423,
        "entry": "blood_red.tex", "cls_file": "7 套独立 .tex 主题", "work_dir": ".",
        "compile_cmd": "xelatex blood_red.tex", "manual_cmd": "xelatex blood_red.tex && xelatex blood_red.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "多主题合集", "PPT", "Apache-2.0", "双语"],
        "highlights_zh": [
            "单仓库集成 7 套风格鲜明的中文/英文学术 PPT 主题",
            "Apache-2.0 协议，极易修改配色与页眉标题",
            "每套主题独立单文件，1 秒极速编译",
        ],
        "highlights_en": [
            "Bundles 7 distinct academic Beamer color themes",
            "Apache-2.0 licensed and effortless to customize",
            "Each theme compiles standalone in ~1 second",
        ],
        "options_table": [("blood_red.tex 等 7 个文件", "主题入口", "blood_red.tex", "按配色选择编译")],
        "ai_tips_zh": ["使用 XeLaTeX 编译任意一套配色 .tex 文件即可。"],
        "troubleshooting_zh": ["演示效果位于 demo/ 目录供对比选择。"],
    },
    {
        "id": "resumes/mcdowell-cv",
        "category": "resumes", "slug": "mcdowell-cv",
        "name_zh": "McDowell-CV 经典程序员简历模板",
        "name_en": "McDowell CV Template",
        "tagline_zh": "2700+ 星、《Cracking the Coding Interview》作者推荐版式",
        "tagline_en": "2.7k+ star iconic CV template modeled after Gayle Laakmann McDowell",
        "description_zh": "MIT 协议经典单页英文简历（mcdowellcv.cls），极高信息密度与清晰分组横线，受全球科技大厂求职者广泛推崇。",
        "description_en": "MIT-licensed single-page software engineering CV layout modeled after Gayle Laakmann McDowell's famous template.",
        "lang": "en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Daniil Belyakov (dnl-blkv)", "upstream_url": "https://github.com/dnl-blkv/mcdowell-cv", "stars": 2722,
        "entry": "McDowell_CV_Template.tex", "cls_file": "mcdowellcv.cls", "work_dir": ".",
        "compile_cmd": "latexmk -lualatex McDowell_CV_Template.tex", "manual_cmd": "lualatex McDowell_CV_Template.tex",
        "compile_status": "verified",
        "tags": ["简历", "程序员", "ATS友好", "MIT", "高星"],
        "highlights_zh": ["MIT 协议，2700+ 星科技求职经典", "LuaLaTeX 编译仅 1.3 秒，严格单页高可读性"],
        "highlights_en": ["MIT licensed, 2,700+ stars", "Compiles in ~1.3s with LuaLaTeX onto one crisp page"],
        "options_table": [("mcdowellcv.cls", "文档类", "默认", "内置 cvsection / cvsubsection")],
        "ai_tips_zh": ["使用 LuaLaTeX 编译；保持内容严格控制在 1 页内。"],
        "troubleshooting_zh": ["如遇字体缺失，切换为系统可用衬线/无衬线字体。"],
    },
    {
        "id": "resumes/chinese-resume-postgraduate",
        "category": "resumes", "slug": "chinese-resume-postgraduate",
        "name_zh": "中文考研复试简历 LaTeX 模板",
        "name_en": "Chinese Postgraduate Interview Resume",
        "tagline_zh": "专为考研复试、保研夏令营设计的单页中文学术简历",
        "tagline_en": "Single-page Chinese resume tailored for grad-school interviews",
        "description_zh": "MIT 协议中文考研/保研简历模板，突出本科成绩排名、科研经历、竞赛获奖与毕业设计。",
        "description_en": "MIT-licensed Chinese academic resume crafted for graduate school interviews and summer research camps.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "kody1126", "upstream_url": "https://github.com/kody1126/Chinese-resume-template-postgraduate", "stars": 10,
        "entry": "fushi-resume-template.tex", "cls_file": "单文件 (article + ctex)", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex fushi-resume-template.tex", "manual_cmd": "xelatex fushi-resume-template.tex",
        "compile_status": "verified",
        "tags": ["简历", "考研复试", "保研", "中文", "MIT"],
        "highlights_zh": ["MIT 协议，自带 fonts/ 与清晰字段结构", "与中文求职简历同系设计，可灵活切换场景"],
        "highlights_en": ["MIT licensed with bundled fonts and clear sections", "Directly suited for grad-school applications"],
        "options_table": [("fushi-resume-template.tex", "主文件", "默认", "按模块填写经历")],
        "ai_tips_zh": ["使用 XeLaTeX 编译，确保保持一页排版。"],
        "troubleshooting_zh": ["替换照片时保持与原图相近比例。"],
    },
    {
        "id": "resumes/latexcv",
        "category": "resumes", "slug": "latexcv",
        "name_zh": "latexcv 五合一高星简历集合",
        "name_en": "latexcv Multi-Style Collection",
        "tagline_zh": "3300+ 星、内含 Modern / Classic / Minimalistic / Infographics 等 5 套风格",
        "tagline_en": "3.3k+ star MIT collection bundling 5 distinct LaTeX CV styles",
        "description_zh": "MIT 协议大型简历集合仓库，在同一项目中提供 modern、classic、minimalistic、infographics 与 infographics2 五套风格鲜明的 CV 模板。",
        "description_en": "Popular MIT collection containing five complete CV templates: modern, classic, minimalistic, infographics, and infographics2.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Jan Küster (jankapunkt)", "upstream_url": "https://github.com/jankapunkt/latexcv", "stars": 3378,
        "entry": "modern/main.tex", "cls_file": "5 个独立子目录", "work_dir": "modern",
        "compile_cmd": "latexmk -pdf main.tex", "manual_cmd": "pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["简历", "合集", "多风格", "MIT", "高星"],
        "highlights_zh": [
            "3300+ 星，一次拥有 5 套截然不同的高颜值简历风格",
            "MIT 协议，pdfLaTeX 不到 1 秒完成编译",
        ],
        "highlights_en": [
            "3,300+ stars, five complete CV styles in one repository",
            "MIT licensed with sub-second pdfLaTeX builds",
        ],
        "options_table": [("modern/ classic/ minimalistic/ infographics/", "风格目录", "modern", "进入对应子目录编译 main.tex")],
        "ai_tips_zh": ["根据岗位偏好进入对应子目录修改 main.tex 并用 pdfLaTeX 编译。"],
        "troubleshooting_zh": ["更换头像时覆盖子目录下的 myfoto.jpg 即可。"],
    },
    {
        "id": "diagrams/awesome-latex-drawing",
        "category": "diagrams", "slug": "awesome-latex-drawing",
        "name_zh": "awesome-latex-drawing 科研绘图与 TikZ 合集",
        "name_en": "Awesome LaTeX Drawing (TikZ)",
        "tagline_zh": "2000+ 星 MIT 协议科研矢量绘图宝库：贝叶斯网、张量分解、架构图与 pgfplots",
        "tagline_en": "2k+ star MIT library of TikZ Bayesian nets, tensors, and ML diagrams",
        "description_zh": "由 xinychen 整理的顶会级科研绘图源码库，按 BayesNet、TensorFactorization、Framework、matrix、norms、data-visualization、pgfplots-function 分类，均附源码与成品 PDF。",
        "description_en": "Curated MIT library of publication-ready TikZ/pgfplots figures covering Bayesian networks, tensor factorizations, model flows, and charts.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Xinyu Chen (xinychen)", "upstream_url": "https://github.com/xinychen/awesome-latex-drawing", "stars": 2070,
        "entry": "BayesNet/BATF.tex", "cls_file": "standalone + tikz / pgfplots", "work_dir": "BayesNet",
        "compile_cmd": "pdflatex BATF.tex", "manual_cmd": "pdflatex BATF.tex",
        "compile_status": "verified",
        "tags": ["TikZ", "科研绘图", "贝叶斯网络", "张量分解", "pgfplots", "MIT"],
        "highlights_zh": [
            "2000+ 星科研论文绘图神库，可直接复用为自己顶会/期刊插图",
            "全部使用 standalone 文档类，独立输出无白边高清矢量 PDF",
            "涵盖贝叶斯网、CP/Tucker 张量分解、模型流程图与数据可视化",
        ],
        "highlights_en": [
            "2,000+ star library of camera-ready TikZ/pgfplots diagrams",
            "Standalone class outputs tightly cropped vector PDFs",
            "Covers Bayesian nets, tensor factorization, and ML architecture flows",
        ],
        "options_table": [("BayesNet/ TensorFactorization/ Framework/ ...", "图类子目录", "-", "独立编译任意 .tex")],
        "ai_tips_zh": ["写论文插图时优先参考对应子目录 .tex 文件，通过 standalone 导出 PDF 后在主论文 \\includegraphics 引入。"],
        "troubleshooting_zh": ["确保 TeX Live 已安装 tikz 与 pgfplots 宏包。"],
    },
    {
        "id": "thesis/bupt-bachelor-thesis",
        "category": "thesis", "slug": "bupt-bachelor-thesis",
        "name_zh": "BUPTBachelorThesis 北京邮电大学本科论文模板",
        "name_en": "BUPT Bachelor Thesis Template",
        "tagline_zh": "MIT 协议 550+ 星北邮本科毕业设计模板，含任务书与成绩评定表",
        "tagline_en": "MIT-licensed 550+ star BUPT undergraduate thesis template",
        "description_zh": "完整支持北京邮电大学本科毕业设计封面、任务书、成绩评定表、中英摘要、正文与致谢，XeLaTeX 3.4 秒极速编译。",
        "description_en": "Complete MIT-licensed BUPT undergraduate thesis package with task sheets, grading forms, abstracts, and fast XeLaTeX build.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "sheng-qiang", "upstream_url": "https://github.com/sheng-qiang/BUPTBachelorThesis", "stars": 554,
        "entry": "main.tex", "cls_file": "BUPTthesisbachelor.sty", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "北邮", "本科", "MIT"],
        "highlights_zh": ["MIT 协议，554 星，含完整教务任务书与评定表", "36 页完整示例 3.4 秒完成本地编译"],
        "highlights_en": ["MIT licensed, 554 stars, includes task & grading forms", "36-page demo compiles in ~3.4 seconds"],
        "options_table": [("main.cfg / abstract.cfg", "配置文件", "-", "集中维护论文元数据")],
        "ai_tips_zh": ["元数据改 main.cfg，使用 XeLaTeX 编译 main.tex。"],
        "troubleshooting_zh": ["核对学校最新年份的封面表格字段即可。"],
    },
    {
        "id": "thesis/hnuthesis",
        "category": "thesis", "slug": "hnuthesis",
        "name_zh": "hnuthesis 湖南大学硕士学位论文模板",
        "name_en": "hnuthesis (Hunan University)",
        "tagline_zh": "MIT 协议湖南大学硕博学位论文模板，已替换为开源/系统字体回退",
        "tagline_en": "MIT-licensed Hunan University master's thesis template",
        "description_zh": "湖南大学学位论文模板，涵盖外封面、中文扉页（学校代码 10532）、英文扉页、图表三线表与答辩委员会页。本仓库已移除原库专有 Windows 字体并改为系统/Fandol 自动回退。",
        "description_en": "MIT-licensed Hunan University thesis class. Proprietary Windows fonts were removed and replaced with automatic Songti/Heiti SC or Fandol fallback.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "hnuthesis", "upstream_url": "https://github.com/hnuthesis/hnuthesis", "stars": 151,
        "entry": "main.tex", "cls_file": "hnuthesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "湖南大学", "硕士", "MIT"],
        "highlights_zh": ["已清理 26 MB 专有字体并配置跨平台自动字体回退", "20 页示例本地编译 rc=0 通过"],
        "highlights_en": ["Cleaned proprietary fonts with cross-platform font fallback", "20-page sample builds cleanly (rc=0)"],
        "options_table": [("metadata.tex", "元数据", "-", "填写题目、作者、导师与专业")],
        "ai_tips_zh": ["使用 XeLaTeX 编译 main.tex；元数据集中于 metadata.tex。"],
        "troubleshooting_zh": ["Linux 环境无 Songti SC 时自动回退 Fandol。"],
    },
    {
        "id": "thesis/oxford-engsci-thesis",
        "category": "thesis", "slug": "oxford-engsci-thesis",
        "name_zh": "Oxford EngSci 牛津大学工程科学系论文模板",
        "name_en": "Oxford Engineering Science Thesis",
        "tagline_zh": "MIT 协议牛津大学工程科学系学位论文与报告模板（DPhil / Transfer / Confirmation）",
        "tagline_en": "MIT-licensed University of Oxford Engineering Science thesis template",
        "description_zh": "涵盖牛津大学工程科学系 DPhil 主论文、Transfer 报告与 Confirmation 报告三种入口（OxReport.cls），排版古典端庄，XeLaTeX 编译稳定。",
        "description_en": "MIT-licensed Oxford Engineering Science template supporting DPhil Thesis, Transfer, and Confirmation reports with classic academic styling.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Tinyblack", "upstream_url": "https://github.com/Tinyblack/Oxford-EngSci-Thesis-Template", "stars": 7,
        "entry": "ThesisMain.tex", "cls_file": "OxReport.cls", "work_dir": ".",
        "compile_cmd": "latexmk -xelatex ThesisMain.tex", "manual_cmd": "xelatex ThesisMain.tex && bibtex ThesisMain && xelatex ThesisMain.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "牛津大学", "英文", "DPhil", "MIT"],
        "highlights_zh": ["MIT 协议，同时覆盖 Thesis / Transfer / Confirmation 三种报告", "自带牛津校徽与完整章节示范（29 页）"],
        "highlights_en": ["MIT licensed, covers Thesis, Transfer, and Confirmation formats", "Includes 29-page demo with Oxford emblem and bibliography"],
        "options_table": [("ThesisMain.tex / ThesisTransfer.tex / ThesisConfirmation.tex", "入口", "ThesisMain.tex", "按阶段选择文档入口")],
        "ai_tips_zh": ["请务必使用 XeLaTeX（不要用 pdfLaTeX）编译 ThesisMain.tex。"],
        "troubleshooting_zh": ["pdfLaTeX 下会因 fontspec 报错，切换到 xelatex 即可。"],
    },
    {
        "id": "slides/unipi-beamer",
        "category": "slides", "slug": "unipi-beamer",
        "name_zh": "UniPi Beamer 学术演示主题（非官方）",
        "name_en": "UniPi-Inspired Academic Beamer Theme",
        "tagline_zh": "受比萨大学视觉风格启发的深蓝+暖金 16:9 学术幻灯片主题，含 61 页完整示例文档",
        "tagline_en": "Unofficial MIT-licensed academic Beamer theme inspired by University of Pisa colors (61-page guide)",
        "description_zh": "由 Angelo Nardone 编写的非官方个人 Beamer 主题（MIT 协议），并非比萨大学官方模板。主题采用深海军蓝与暖金色系，提供定理/证明/开放问题/伪代码等多种卡片样式、深色代码页、双栏对比、biblatex 脚注引用与附录无页码模式。本收录副本已移除上游校徽文件 `assets/cherubino.pdf` 并将默认徽标置空，同时将示例邮箱替换为占位符。",
        "description_en": "An unofficial personal MIT-licensed Beamer theme by Angelo Nardone inspired by University of Pisa visual identity (not officially endorsed). Features navy-and-gold typography with Fira Sans/Mono, theorem/proof/pseudocode blocks, dark code frames, two-column helpers, biblatex footnote citations, and appendix numbering control. The curated copy omits the upstream `assets/cherubino.pdf` crest (default logo empty) and replaces the example email with a placeholder.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Angelo Nardone", "upstream_url": "https://github.com/Angelido/beamer-template", "stars": 2,
        "entry": "main.tex", "cls_file": "theme/beamerthemeunipi.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && biber main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "欧洲", "比萨大学风格", "非官方", "biblatex", "代码高亮", "MIT"],
        "highlights_zh": [
            "61 页实用手册式示例，完整展示所有命令、卡片风格与版式开关",
            "深蓝+暖金高对比度配色集中于 beamercolorthemeunipi.sty，可一键换肤",
            "内置 theoremblock / pseudoblock / unipicodeframe 与双栏布局工具",
            "已清理校徽与示例个人邮箱，仅依赖 TeX Live 内置 Fira Sans/Mono 与 biber"
        ],
        "highlights_en": [
            "61-page practical user-guide demo covering every command and layout switch",
            "Navy-and-gold palette isolated in beamercolorthemeunipi.sty for easy re-skinning",
            "Built-in theoremblock, pseudoblock, dark unipicodeframe, and two-column helpers",
            "Omitted university crest and example email; uses TeX Live Fira Sans/Mono and biber"
        ],
        "options_table": [
            ("\\blockstyle{...}", "卡片样式", "default", "支持 soft / soft2 / bar / card 等多种块样式"),
            ("\\footerstyle{...}", "页脚样式", "full", "支持 full / page / empty 三档页脚"),
            ("\\titlestyle{...}", "标题页样式", "classic", "配合 \\titleaccent（left / top / none）与 \\titlealign"),
            ("\\titlelogo{...}", "主徽标路径", "空（已移除默认校徽）", "可按需传入自有合规徽标 PDF/PNG"),
            ("\\showsectionoverview{true|false}", "自动目录页", "true", "控制每个 \\section 前是否插入章节导航页"),
            ("theme/beamercolorthemeunipi.sty", "配色文件", "-", "集中定义 UniPi* 主辅色，改一处即可换主题")
        ],
        "ai_tips_zh": [
            "入口文件为 main.tex（位于当前目录），theme/ 位于同级，编译需使用 pdfLaTeX + biber（勿用 XeLaTeX，上游仅针对 pdfLaTeX 加载 Fira）。",
            "本仓库副本默认不加载校徽且已删除 assets/cherubino.pdf，改写时保持 \\titlelogo{} 为空或指向用户自有授权徽标。",
            "代码演示页使用 unipicodeframe（基于 listings，无需 shell-escape）；修改后请检查 main.log 是否仍有 0 个未定义引用。"
        ],
        "troubleshooting_zh": [
            "若参考文献显示为 [knuth] 等键名或为空，请确保已运行 biber main 后再二次编译 pdflatex。",
            "部分轻量 PDF 阅读器可能渲染深色 listings 代码块背景不一致，建议使用 Chrome / Acrobat / Preview 核验。",
            "若提示缺少 Fira 字体，请在 TeX Live 中安装 fira 宏包（TeX Live 2025 完整版已内置）。",
            "上游示例中存在 2 处轻微 Overfull hbox（6pt 与 68pt，见示例源码第 209/390 行），无缺字或严重裁剪，可按实际文本微调。"
        ],
    },
    {
        "id": "papers/review-response",
        "category": "papers", "slug": "review-response",
        "name_zh": "Review Response 期刊审稿逐点回复模板",
        "name_en": "Review Response to Reviewers Template",
        "tagline_zh": "LPPL-1.3c 开源审稿意见逐点回复与修改高亮文档类（含 Cover Letter 与分条引用）",
        "tagline_en": "LPPL-1.3c KOMA-Script class for point-by-point peer-review response letters",
        "description_zh": "由 Karl-Ludwig Besser 维护的高星期刊审稿回复模板（reviewresponse.cls，基于 scrartcl 与 tcolorbox）。自带致编辑信、编辑与多位审稿人分节、自动编号评论框（revcomment）、修订高亮框（changes）、总结回复框（concludingresponse）以及 biblatex 分条参考文献（\\printpartbibliography）。",
        "description_en": "Popular LPPL-1.3c LaTeX class (reviewresponse.cls) built on scrartcl and tcolorbox for responding to journal editors and reviewers. Includes cover letter integration, auto-numbered comment boxes, highlighted manuscript-change blocks, concluding responses, and per-comment bibliographies via biblatex.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Karl-Ludwig Besser (klb2)", "upstream_url": "https://github.com/klb2/review-response-template", "stars": 153,
        "entry": "review_response.tex", "cls_file": "reviewresponse.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf review_response.tex", "manual_cmd": "pdflatex review_response.tex && biber review_response && pdflatex review_response.tex && pdflatex review_response.tex",
        "compile_status": "verified",
        "tags": ["审稿回复", "期刊投稿", "Rebuttal", "tcolorbox", "biblatex", "LPPL-1.3c"],
        "highlights_zh": [
            "独立 reviewresponse.cls 文档类，结构清晰且零外部图片依赖",
            "自动编号 revcomment + breakable 跨页支持 + changes 修订高亮框",
            "支持 \\printpartbibliography 在每条回复下方单独列出参考文献",
            "配色与边框粗细可在主文件直接重定义，无需改动 .cls"
        ],
        "highlights_en": [
            "Self-contained reviewresponse.cls with zero external image dependencies",
            "Auto-numbered revcomment boxes, breakable overflow, and changes highlight blocks",
            "Supports \\printpartbibliography for localized references under individual replies",
            "Customizable colors and border widths directly in the main .tex file"
        ],
        "options_table": [
            ("revnumtocomment", "审稿人编号前缀", "true", "控制评论编号显示为 Comment 2.3 等分级格式"),
            ("revnumtoheader", "页眉审稿人提示", "true", "长回复文档中在页眉显示当前审稿人"),
            ("\\journal{...} / \\manuscript{...}", "稿件元数据", "-", "设置目标期刊名与稿件编号"),
            ("\\begin{revcomment} / \\begin{revresponse}", "意见与回复", "-", "自动编号审稿意见与作者回复"),
            ("\\begin{changes}", "修订对照框", "-", "绿色左边框高亮展示论文修改段落"),
            ("\\printpartbibliography{keys}", "分条文献", "-", "在当前回复后仅打印指定 bibkey")
        ],
        "ai_tips_zh": [
            "保持 reviewresponse.cls 原样不变（遵循 LPPL-1.3c）；所有稿件信息、颜色覆盖与回复内容均写在 review_response.tex 与 cover_letter.tex 中。",
            "使用 pdfLaTeX + biber 编译，确保 \\printpartbibliography 正常输出。",
            "若审稿意见较长，请使用 \\begin{revcomment}[breakable] 避免框体溢出页面底部。"
        ],
        "troubleshooting_zh": [
            "若参考文献显示为未解析引用，请先运行 biber review_response 再重跑两次 pdflatex。",
            "如需中文回复，可将引擎切换为 LuaLaTeX 或 XeLaTeX 并加载 ctex/fontspec（勿删 reviewresponse.cls 原版权头）。",
            "cover_letter.tex 由主文件直接引用，请从项目根目录编译 review_response.tex。"
        ],
    },
    {
        "id": "diagrams/plotneuralnet",
        "category": "diagrams", "slug": "plotneuralnet",
        "name_zh": "PlotNeuralNet 神经网络结构矢量绘图库",
        "name_en": "PlotNeuralNet TikZ Architecture Diagrams",
        "tagline_zh": "25k 星标 MIT 协议 LaTeX/TikZ 深度学习网络结构图工具包（含 6 套纯矢量范例）",
        "tagline_en": "MIT-licensed TikZ toolkit for drawing 3D neural network architectures (6 pure-vector examples)",
        "description_zh": "GitHub 25k+ 星标的科研绘图经典项目（HarisIqbal88/PlotNeuralNet），提供 Box、RightBandedBox、Ball 等 3D 透视神经网络层样式（layers/*.sty）与可选 Python 脚本接口（pycore/）。本收录副本精选 6 套完全不依赖外部位图的纯 TikZ 矢量示例（U-Net、U-Net U 型、VGG-16、HED、FCN-32s、SoftmaxLoss），已清理未标明来源的示例照片与 .pyc/.idea 文件。",
        "description_en": "Widely adopted MIT-licensed TikZ toolkit (25k+ stars) for publication-quality 3D neural network diagrams. Includes modular layer styles (layers/*.sty), optional Python generators (pycore/), and 6 pure-vector LaTeX examples (U-Net, U-Net U-shape, VGG-16, HED, FCN-32s, SoftmaxLoss) with external unverified photos and IDE artifacts omitted.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Haris Iqbal (HarisIqbal88)", "upstream_url": "https://github.com/HarisIqbal88/PlotNeuralNet", "stars": 25149,
        "entry": "examples/Unet/Unet.tex", "cls_file": "layers/init.tex", "work_dir": "examples/Unet",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf Unet.tex", "manual_cmd": "pdflatex Unet.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "TikZ", "神经网络", "深度学习", "U-Net", "VGG", "MIT"],
        "highlights_zh": [
            "6 套经典网络纯矢量 TikZ 示例全部本地 rc=0 编译通过，无位图依赖",
            "模块化 layers/Box.sty、RightBandedBox.sty、Ball.sty 可自由组合任意 CNN/分割网络",
            "附带 pycore/tikzeng.py Python 生成接口，方便参数化批量绘制网络结构",
            "已移除来源不明的 cats.jpg/data 示例图、预编译 PDF 与 .pyc/.idea 杂项"
        ],
        "highlights_en": [
            "All 6 included pure-TikZ classic architectures compile cleanly (rc=0) with zero raster dependencies",
            "Reusable Box, RightBandedBox, and Ball layer styles for custom CNN and segmentation figures",
            "Includes pycore/tikzeng.py Python helper for programmatic TikZ generation",
            "Omitted unverified sample photos, prebuilt PDFs, .pyc, and IDE files"
        ],
        "options_table": [
            ("examples/Unet/Unet.tex", "U-Net 示例", "-", "编码器-解码器跳跃连接图（主入口）"),
            ("examples/Unet_Ushape/Unet_ushape.tex", "U 型 U-Net", "-", "经典 U 型对称排布视图"),
            ("examples/VGG16/vgg16.tex", "VGG-16 示例", "-", "多层卷积、池化与全连接向量"),
            ("examples/HED/HED.tex", "HED 示例", "-", "多尺度侧输出边缘检测结构"),
            ("examples/fcn32s/fcn32.tex", "FCN-32s 示例", "-", "全卷积语义分割结构"),
            ("examples/SoftmaxLoss/SoftmaxLoss.tex", "SoftmaxLoss 块", "-", "含前后向梯度数学公式的算子示意图"),
            ("layers/*.sty", "核心层样式", "-", "Box / RightBandedBox / Ball 3D 透视绘制宏")
        ],
        "ai_tips_zh": [
            "必须进入对应子目录（如 examples/Unet）编译，因为 .tex 使用相对路径 \\subimport{../../layers/}{init}。",
            "调整网络颜色直接修改文件头部的 \\def\\ConvColor 等颜色定义即可。",
            "未收录的 AlexNet/LeNet/fcn8s 在上游包含缺失宏定义或来源不明照片，如需使用请参考上游仓库并自行替换输入图。"
        ],
        "troubleshooting_zh": [
            "若提示 layers/init.tex 找不到，请确认当前工作目录是 examples/<网络名>/ 而非仓库根目录。",
            "若在论文中嵌入生成结果，建议使用 standalone 文档类直接 \\includegraphics{Unet.pdf} 以保持无损矢量清晰度。"
        ],
    },
    {
        "id": "thesis/fau-book",
        "category": "thesis", "slug": "fau-book",
        "name_zh": "FAU-Book 德国埃尔朗根大学数学学位论文/讲义类",
        "name_en": "FAU-Book Mathematics Thesis & Lecture Notes Class",
        "tagline_zh": "MIT 协议德国 FAU 数学系学位论文与课程讲义文档类（含参考文献与主题索引）",
        "tagline_en": "MIT-licensed FAU Erlangen-Nürnberg mathematics thesis and lecture notes class",
        "description_zh": "由德国埃尔朗根-纽伦堡大学（FAU）应用数学团队（FAU-AMMN）开源的学位论文与课程讲义文档类（fau-book.cls，MIT 协议）。结构清晰分离 frontmatter / mainmatter / backmatter / styles，内置清爽的薄荷绿细线章标题、参考文献（biblatex）、主题索引与德国高校声明页。已将示例正文脚注中的个人邮箱替换为占位符。",
        "description_en": "Clean MIT-licensed mathematics thesis and lecture-notes class (fau-book.cls) by FAU-AMMN (Friedrich-Alexander-Universität Erlangen-Nürnberg). Separates frontmatter, mainmatter, backmatter, and styles with minimalist teal-rule chapter openers, biblatex bibliography, subject index, and declaration page. Example email in introduction footnote replaced with a placeholder.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Tim Roith (FAU-AMMN)", "upstream_url": "https://github.com/FAU-AMMN/fau-book", "stars": 18,
        "entry": "thesis.tex", "cls_file": "fau-book.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf thesis.tex", "manual_cmd": "pdflatex thesis.tex && biber thesis && makeindex thesis && pdflatex thesis.tex && pdflatex thesis.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "讲义", "德国", "欧洲", "数学", "索引", "MIT"],
        "highlights_zh": [
            "德国高校经典数学排版风格，薄荷绿细线章标题与留白比例克制",
            "模块化目录结构（frontmatter/mainmatter/backmatter/styles）",
            "自带 biblatex 参考文献、主题索引与德英双语声明示例",
            "零校徽、零专有字体依赖，pdfLaTeX 直接 rc=0 构建（15 页）"
        ],
        "highlights_en": [
            "Refined German mathematics typesetting with thin teal chapter rules",
            "Modular frontmatter, mainmatter, backmatter, and styles layout",
            "Built-in biblatex bibliography, subject index, and declaration page",
            "Zero university logos or proprietary fonts; builds cleanly with pdfLaTeX (15p)"
        ],
        "options_table": [
            ("thesis.tex", "主入口", "-", "组织前置页、正文章节与后置索引"),
            ("styles/fau-colors.sty", "配色定义", "-", "集中管理 FAU 主题配色变量"),
            ("styles/fau-appearence.sty", "版式外观", "-", "控制章标题、页眉页脚与定理样式"),
            ("styles/fau-symbols.sty", "数学宏", "-", "常用数学分析与泛函算子简写"),
            ("backmatter/thesis-bibliography.bib", "文献库", "-", "biblatex 参考文献数据")
        ],
        "ai_tips_zh": [
            "入口文件为 thesis.tex，编译使用 pdfLaTeX + biber（可搭配 makeindex 生成主题索引）。",
            "修改颜色与章节外观仅需编辑 styles/ 下对应 .sty 文件，无需改动 fau-book.cls。"
        ],
        "troubleshooting_zh": [
            "若日志提示 thesis.nls 缺失，属于未使用 nomencl 缩略语表时的正常提示，不影响 PDF 输出。",
            "如需修改为英文标题页与声明，直接编辑 frontmatter/00_preamble.tex 与对应正文。"
        ],
    },
    {
        "id": "thesis/snu-ece-thesis",
        "category": "thesis", "slug": "snu-ece-thesis",
        "name_zh": "SNU ECE 韩国首尔大学学士学位论文模板（非官方）",
        "name_en": "SNU ECE Bachelor's Thesis Template (Unofficial)",
        "tagline_zh": "Unlicense 协议韩国首尔大学电气信息工程学士论文模板（韩英双语图注与目录）",
        "tagline_en": "Unlicense Korean/English Seoul National University ECE BSc thesis template",
        "description_zh": "首尔大学电气·信息工学部的非官方学士学位论文模板（Unlicense 公共领域许可）。完整覆盖韩语封面、导师与委员会签署页、韩语摘要、目录/表目录/图目录、韩英双语图注与三线表（物理常数示例）、BibTeX 文献与英文摘要。本收录副本已移除上游校徽文件 logo1.pdf / logo2.pdf 并替换为简洁的矢量占位框。",
        "description_en": "Unofficial Unlicense-dedicated BSc thesis template for Seoul National University ECE. Includes Korean cover, approval page, abstract, TOC/LOT/LOF, bilingual Korean/English captions and three-line tables, BibTeX references, and English abstract. Upstream logo PDFs were omitted and replaced with clean framed placeholder boxes.",
        "lang": "en", "engine": "XeLaTeX", "license": "Unlicense", "origin": "github",
        "author": "ylemkimon", "upstream_url": "https://github.com/ylemkimon/SNU-ECE-BSc-thesis-LaTeX-template", "stars": 21,
        "entry": "main.tex", "cls_file": "main.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "韩国", "首尔大学", "韩英双语", "非官方", "Unlicense"],
        "highlights_zh": [
            "本仓库首套韩国高校学位论文模板，填补东亚非中文语种空白",
            "完整支持韩语排版、kotex 与韩英双语图表标题（bicaption）",
            "Unlicense 公共领域协议，已移除上游校徽并改为干净占位框",
            "XeLaTeX 本地 clean build 通过（rc=0，12 页）"
        ],
        "highlights_en": [
            "First Korean university thesis template in this hub, expanding East Asian coverage",
            "Full Korean typesetting (kotex) with bilingual Korean/English captions",
            "Unlicense public domain; upstream logos replaced with clean placeholder boxes",
            "Verified clean XeLaTeX build (rc=0, 12 pages)"
        ],
        "options_table": [
            ("main.tex", "主文件与样式", "-", "含韩文/英文封面、字体配置、章节与示例"),
            ("bib.bib", "参考文献", "-", "BibTeX 引用数据库")
        ],
        "ai_tips_zh": [
            "必须使用 XeLaTeX 编译（支持韩文字体与 kotex），不要使用 pdfLaTeX。",
            "如需插入学校或实验图，请替换第 2.1 节的占位框为自有授权图片。"
        ],
        "troubleshooting_zh": [
            "若韩文字体未安装，请在 TeX Live 中安装 collection-langkorean（包含 UnDotum/UnBatang 等开源韩文字体）。",
            "修改参考文献后需执行 bibtex main 再二次编译 xelatex。"
        ],
    },
    {
        "id": "diagrams/annotate-equations",
        "category": "diagrams", "slug": "annotate-equations",
        "name_zh": "Annotate Equations TikZ 公式高亮标注宏包",
        "name_en": "Annotate Equations TikZ Package & Examples",
        "tagline_zh": "MIT 协议 CTAN 公式彩色高亮与箭头注释宏包（含 7 页完整文档与多组示例）",
        "tagline_en": "MIT-licensed TikZ package for colorful annotated equations in papers and slides",
        "description_zh": "由 ST John 开发的流行 LaTeX 宏包（st--/annotate-equations，MIT 协议），基于 TikZ remember picture 提供 \\eqnmarkbox、\\eqnmark、\\annotate 与 \\annotatetwo 等简洁命令，可在学术论文和 Beamer 幻灯片中为方程变量添加彩色底纹与指向箭头标注。附带 7 页完整使用手册及文章/Beamer 示例代码。",
        "description_en": "Popular MIT-licensed LaTeX package (st--/annotate-equations) built on TikZ remember picture for clean, colorful equation annotations in papers and Beamer decks. Includes \\eqnmarkbox, \\eqnmark, \\annotate, and \\annotatetwo macros, a 7-page manual, and standalone article/Beamer examples.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "ST John (st--)", "upstream_url": "https://github.com/st--/annotate-equations", "stars": 582,
        "entry": "annotate-equations.tex", "cls_file": "annotate-equations.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf annotate-equations.tex", "manual_cmd": "pdflatex annotate-equations.tex && pdflatex annotate-equations.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "公式标注", "TikZ", "CTAN", "MIT"],
        "highlights_zh": [
            "单文件 annotate-equations.sty 即插即用，零外部图片依赖",
            "支持单变量、双变量跨项箭头与多行方程高亮标注",
            "可灵活控制高亮高度、透明度（shade）、标注字体与 TikZ 箭头样式",
            "7 页完整英文手册式源码本地 rc=0 通过，含 article/Beamer 独立示例"
        ],
        "highlights_en": [
            "Drop-in single-file annotate-equations.sty with zero raster dependencies",
            "Single-term, paired-term, and multi-equation annotation arrows",
            "Configurable highlight height, shade opacity, label fonts, and TikZ arrow styles",
            "7-page documentation PDF compiles cleanly (rc=0) plus article and Beamer examples"
        ],
        "options_table": [
            ("\\eqnmarkbox[color]{id}{expr}", "高亮框标记", "-", "给公式项添加半透明背景框并定义 TikZ 节点"),
            ("\\eqnmark[color]{id}{expr}", "文字着色标记", "-", "仅着色文字并定义标注节点"),
            ("\\annotate[opts]{pos}{id}{text}", "单点标注", "-", "从节点引出箭头与说明文字"),
            ("\\annotatetwo[opts]{pos}{id1}{id2}{text}", "双点标注", "-", "同时指向公式中两个对应变量"),
            ("\\eqnhighlightshade", "底纹浓度", "17", "0 为纯白，100 为纯色底纹")
        ],
        "ai_tips_zh": [
            "因依赖 TikZ remember picture，必须至少编译两次（推荐使用 latexmk -norc -no-shell-escape -pdf），否则箭头位置会偏移。",
            "在方程前后预留 \\vspace（例如 3em/1em）以防止上下标注箭头与正文重叠。"
        ],
        "troubleshooting_zh": [
            "若箭头跑偏到页面左上角，通常是因为只编译了一遍；再运行一次 pdflatex 或改用 latexmk 即可对齐。",
            "如需在 Beamer 中复用，请参考 examples/demo_manual_annotate_beamer.tex。"
        ],
    },
    {
        "id": "posters/betterposterv2",
        "category": "posters", "slug": "betterposterv2",
        "name_zh": "Better Poster v2 现代学术海报文档类",
        "name_en": "Better Poster v2 Scientific Poster Class",
        "tagline_zh": "LPPL-1.3c 开源 #betterposter v2 学术海报类（高信息密度横幅 + 双栏结果 + 代码区）",
        "tagline_en": "LPPL-1.3c LaTeX class for Mike Morrison's Better Poster v2 scientific layout",
        "description_zh": "基于 Mike Morrison #betterposter v2 理念设计的独立 LaTeX 文档类（M4a1x/betterposterv2，LPPL-1.3c 协议）。摒弃老式 GPL 模板限制，提供顶部大号核心结论横幅、灰色/白色卡片分区、双栏图表与代码展示、实验不确定度排版以及底部作者与二维码占位栏，零外部位图依赖，A0 竖版开箱即编。",
        "description_en": "LPPL-1.3c LaTeX class implementing the Better Poster v2 scientific poster layout (alternative to GPL-3.0 templates). Features a prominent top takeaway banner, modular background/results/methods/limitations panels, embedded code styling, and a footer author/QR zone with zero external image dependencies.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "M4a1x", "upstream_url": "https://github.com/M4a1x/betterposterv2", "stars": 7,
        "entry": "poster.tex", "cls_file": "betterposterv2.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf poster.tex", "manual_cmd": "pdflatex poster.tex && pdflatex poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "BetterPoster", "A0", "科研展示", "LPPL-1.3c"],
        "highlights_zh": [
            "仓库首套 LPPL-1.3c 授权的 Better Poster v2 现代海报类（替代常见 GPL-3.0 版本）",
            "顶部 5 秒核心结论横幅 + 双栏结果/代码 + 底部作者/二维码区层次分明",
            "完全使用内置占位图，零第三方校徽或位图依赖，pdfLaTeX 直接 rc=0",
            "原样保留 betterposterv2.cls 遵循 LPPL-1.3c 协议"
        ],
        "highlights_en": [
            "LPPL-1.3c Better Poster v2 class (permissive alternative to GPL-3.0 versions)",
            "5-second takeaway hero banner, balanced result/code columns, and QR footer zone",
            "Uses built-in example placeholders with zero external asset or logo dependencies",
            "Preserves betterposterv2.cls verbatim under LPPL-1.3c"
        ],
        "options_table": [
            ("betterposterv2.cls", "核心文档类", "-", "定义海报尺寸、网格、配色与横幅宏（请勿直接改名修改）"),
            ("poster.tex", "示例入口", "-", "完整 A0 竖版学术海报范例，直接替换文字与图片即可")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c：不要修改 betterposterv2.cls，所有内容、颜色覆盖与图片路径均在 poster.tex 中调整。",
            "示例中使用 example-image-a/b 与 example-image 占位图，生成正式海报时替换为高分辨率矢量 PDF 或 300dpi PNG。"
        ],
        "troubleshooting_zh": [
            "如切换为 A0 横版或修改主色，请查阅 betterposterv2.cls 支持的类选项。",
            "如含代码块，请保留脆弱环境配置并避免引入 shell-escape 依赖。"
        ],
    },
    {
        "id": "diagrams/tikz-bayesnet",
        "category": "diagrams", "slug": "tikz-bayesnet",
        "name_zh": "TikZ BayesNet 贝叶斯网络与概率图模型库",
        "name_en": "TikZ BayesNet & Graphical Models Library",
        "tagline_zh": "864 星标 MIT 协议贝叶斯网络、有向因子图与盘记号（Plate）TikZ 宏库",
        "tagline_en": "MIT-licensed TikZ library for Bayesian networks, plate notation, and factor graphs",
        "description_zh": "由 Laura Dietz 与 Jaakko Luttinen 维护的经典概率图模型 TikZ 库（jluttine/tikz-bayesnet，MIT 协议，864 星）。内置潜变量（latent）、观测变量（obs）、确定节点（det）、常量（const）、因子节点（factor）、盘记号（plate）与因子边（\\factoredge），附 5 页完整速查表与 LDA/PCA/引用网络示例。",
        "description_en": "Classic MIT-licensed TikZ library (864 stars) for drawing Bayesian networks, probabilistic graphical models, plate notation, and directed factor graphs. Provides latent, obs, det, const, factor nodes, \\plate, and \\factoredge with a 5-page reference sheet covering LDA, PCA, and citation influence models.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Laura Dietz & Jaakko Luttinen", "upstream_url": "https://github.com/jluttine/tikz-bayesnet", "stars": 864,
        "entry": "example.tex", "cls_file": "tikzlibrarybayesnet.code.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "TikZ", "贝叶斯网络", "概率图模型", "机器学习", "MIT"],
        "highlights_zh": [
            "单文件 tikzlibrarybayesnet.code.tex，直接复制到任意论文项目即可 \\usetikzlibrary{bayesnet}",
            "涵盖节点/边类型速查表、LDA、概率 PCA 与引用影响力网络等经典示例",
            "纯矢量 TikZ 绘制，零外部位图依赖，pdfLaTeX 本地 rc=0（5 页）",
            "与 PlotNeuralNet、Annotate Equations 形成机器学习绘图完整互补"
        ],
        "highlights_en": [
            "Drop-in single-file tikzlibrarybayesnet.code.tex ready for \\usetikzlibrary{bayesnet}",
            "Includes node/edge reference sheet, LDA, probabilistic PCA, and citation network models",
            "Pure vector TikZ with zero raster dependencies; compiles cleanly (rc=0, 5p)",
            "Complements PlotNeuralNet and Annotate Equations for ML/stats figures"
        ],
        "options_table": [
            ("\\node[latent|obs|det|const|factor]", "节点类型", "-", "自动区分空心圆、灰底观测圆、菱形、常数与因子方框"),
            ("\\plate{name}{nodes}{caption}", "盘记号", "-", "绘制重复变量板框（如 N 篇文档、K 个主题）"),
            ("\\edge[opts]{in}{out}", "有向/无向边", "-", "一键连接多对多节点"),
            ("\\factoredge[opts]{in}{via}{out}", "因子图边", "-", "通过因子节点连接变量")
        ],
        "ai_tips_zh": [
            "仅 example.tex 为独立可编译入口；model_lda.tex / model_pca.tex 等为被 \\input 引用的片段文件，不要单独编译。",
            "在其他论文项目中使用时，仅需将 tikzlibrarybayesnet.code.tex 置于同目录并声明 \\usetikzlibrary{bayesnet}。"
        ],
        "troubleshooting_zh": [
            "直接编译 model_lda.tex 会因缺少 \\documentclass 报错，请编译 example.tex 或将其嵌入 standalone 文档。"
        ],
    },
    {
        "id": "diagrams/petarv-tikz",
        "category": "diagrams", "slug": "petarv-tikz",
        "name_zh": "PetarV-/TikZ 图神经网络与算法纯矢量图集",
        "name_en": "PetarV-/TikZ ML, GNN & CS Figure Collection",
        "tagline_zh": "1,429 星标 MIT 协议 65 套独立纯 PGF/TikZ 矢量图（GNN/GAT/CycleGAN/BiLSTM/图算法）",
        "tagline_en": "1,429-star MIT collection of 65 standalone pure PGF/TikZ figures for ML, GNNs, and CS",
        "description_zh": "由图神经网络先驱 Petar Veličković 开源的 65 套纯 PGF/TikZ 独立矢量插图合集（PetarV-/TikZ，MIT 协议，1,429 星）。覆盖 Deep Graph Infomax、GAT、MPNN、CycleGAN、BiLSTM、二维卷积、卷积自编码器、A3C、DNA、最大流、最短路与系统架构等经典计算机与机器学习主题，全部纯文本 .tex 源码，无任何外部位图依赖。",
        "description_en": "Iconic 1,429-star MIT-licensed archive of 65 standalone pure PGF/TikZ figures by Petar Veličković covering GNNs (DGI, GAT, MPNN), CycleGAN, BiLSTM, 2D Convolution, autoencoders, A3C, bioinformatics, and graph algorithms. Contains pure .tex sources only with zero raster dependencies.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Petar Veličković (PetarV-)", "upstream_url": "https://github.com/PetarV-/TikZ", "stars": 1429,
        "entry": "Deep Graph Infomax/deep_graph_infomax.tex", "cls_file": "Deep Graph Infomax/deep_graph_infomax.tex", "work_dir": "Deep Graph Infomax",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf deep_graph_infomax.tex", "manual_cmd": "pdflatex deep_graph_infomax.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "TikZ", "图神经网络", "深度学习", "算法图", "MIT"],
        "highlights_zh": [
            "收录全部 65 个独立纯 TikZ .tex 文件，体积轻量且零位图依赖",
            "6 套代表图（DGI / CycleGAN / BiLSTM / 2D Conv / CAE / A3C）全部实测 rc=0 编译通过",
            "适合直接复制进 NeurIPS/ICML/ICLR 论文与答辩幻灯片并自由改色缩放",
            "与 PlotNeuralNet、tikz-bayesnet 构成完整的开源 ML/CS 矢量绘图矩阵"
        ],
        "highlights_en": [
            "Includes all 65 standalone pure-TikZ .tex sources with zero raster assets",
            "6 flagship diagrams (DGI, CycleGAN, BiLSTM, 2D Conv, CAE, A3C) verified rc=0",
            "Easy to recolor and adapt directly for ML conference papers and talks",
            "Completes a comprehensive open-source vector diagram stack with PlotNeuralNet and tikz-bayesnet"
        ],
        "options_table": [
            ("Deep Graph Infomax/deep_graph_infomax.tex", "DGI 图神经网络", "-", "正负样本图对比表示学习结构图"),
            ("CycleGAN/cyclegan.tex", "CycleGAN 结构", "-", "双向循环一致生成对抗网络"),
            ("Bidirectional long short-term memory/", "BiLSTM", "-", "双向长短期记忆时序结构"),
            ("2D Convolution/2d_convolution.tex", "二维卷积", "-", "卷积核滑窗计算示意图"),
            ("Convolutional autoencoder/", "卷积自编码器", "-", "对称编解码特征压缩图"),
            ("A3C neural network/", "A3C 强化学习", "-", "异步优势 Actor-Critic 架构")
        ],
        "ai_tips_zh": [
            "每张图均为独立目录中的 standalone .tex 文件，进入对应子目录用 pdflatex 或 latexmk -pdf 编译即可。",
            "文件夹名称含空格（如 Deep Graph Infomax），终端命令中请务必用引号包裹路径。"
        ],
        "troubleshooting_zh": [
            "若在论文中嵌入，建议先单独编译生成裁切紧致的矢量 PDF，再用 \\includegraphics 引入以加快主论文编译。"
        ],
    },
    {
        "id": "thesis/itam-thesis",
        "category": "thesis", "slug": "itam-thesis",
        "name_zh": "ITAM 墨西哥自治理工学院西语学位论文模板（非官方）",
        "name_en": "ITAM Spanish Thesis Template (Unofficial)",
        "tagline_zh": "本库首套拉美/西班牙语学位论文模板（MIT 仓库 / 含封面、声明、西英摘要与目录）",
        "tagline_en": "First Latin American Spanish thesis template in the hub (MIT repo, unofficial)",
        "description_zh": "墨西哥自治理工学院（ITAM）非官方本科/硕士学位论文与 Tesina 模板（vrmpx/templateTesisITAM）。完整涵盖西班牙语封面、版权与法律声明页（derechos.tex）、西语摘要（Resumen）、英文摘要（Abstract）、目录/表目录/图目录及章节正文。本收录副本已移除上游校徽 LOGO_ITAM.jpg 并替换为简洁矢量占位框。（注：仓库根 LICENSE 为 MIT，示例摘要正文另注明 CC BY-SA 3.0，再分发时请同时遵守两处声明。）",
        "description_en": "Unofficial Spanish-language thesis template for Instituto Tecnológico Autónomo de México (ITAM). Covers title page, legal/copyright page, Spanish Resumen, English Abstract, TOC/LOT/LOF, and chapter layout. Upstream logo image (LOGO_ITAM.jpg) omitted and replaced with a framed placeholder box. Note: repository LICENSE is MIT while the sample abstract mentions CC BY-SA 3.0.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Victor R. Martínez (vrmpx)", "upstream_url": "https://github.com/vrmpx/templateTesisITAM", "stars": 9,
        "entry": "main.tex", "cls_file": "tesisITAM.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "拉美", "墨西哥", "西班牙语", "非官方", "MIT"],
        "highlights_zh": [
            "本仓库首套拉丁美洲/西班牙语高校学位论文模板，显著扩展地域与语种覆盖",
            "结构清晰的 tesisITAM.cls + portada/derechos/Chapters/macros 分离架构",
            "已移除校徽 LOGO_ITAM.jpg 并替换为干净占位框，避免商标风险",
            "pdfLaTeX 本地干净构建 rc=0（12 页），西语重音符号渲染正常"
        ],
        "highlights_en": [
            "First Latin American / Spanish thesis template in the hub",
            "Cleanly separates tesisITAM.cls, title page, legal page, macros, and chapters",
            "Omitted LOGO_ITAM.jpg and replaced with a framed placeholder box",
            "Verified clean pdfLaTeX build (rc=0, 12 pages) with proper Spanish accents"
        ],
        "options_table": [
            ("main.tex", "主入口", "-", "组织前置页、摘要、目录与各章节"),
            ("tesisITAM.cls", "核心类文件", "-", "页边距、页眉与标题样式"),
            ("portada.tex", "封面信息", "-", "填写校名、论文标题、学位、作者与导师"),
            ("derechos.tex", "版权声明页", "-", "墨西哥学位论文法定授权页"),
            ("macros.sty", "常用宏定义", "-", "数学与排版简写宏")
        ],
        "ai_tips_zh": [
            "使用 pdfLaTeX 编译 main.tex；如需插入机构徽标，请替换 portada.tex 中的占位框为自有授权图片。",
            "示例 Resumen 正文中提及 CC BY-SA 3.0，仓库根 LICENSE 为 MIT；对外分发修改版时请保留原作者署名与双说明。"
        ],
        "troubleshooting_zh": [
            "若西班牙语重音或断词异常，请确认 TeX Live 已安装 collection-langspanish（babel spanish）。"
        ],
    },
    {
        "id": "diagrams/optikz",
        "category": "diagrams", "slug": "optikz",
        "name_zh": "optikz 光学实验光路 TikZ 绘图宏包",
        "name_en": "optikz Optical Setup TikZ Package",
        "tagline_zh": "LPPL-1.3c 激光与光学实验光路绘图包（24 页完整手册 + 20 个可运行示例）",
        "tagline_en": "LPPL-1.3c TikZ package for laser & optics setups (24p manual + 20 examples)",
        "description_zh": "由 Martin Beyer 持续维护的光学实验光路绘制宏包（Tatze99/optikz v1.3.0，LPPL-1.3c 协议）。内置反射镜、透镜、波片、普克尔盒、光栅、延迟线与激光放大器等光学元件命令，附带 24 页详尽中文/英文科研用户友好手册及 20 个可直接运行的光路源码（如蝶形多程放大器、再生放大器、CPA 系统）。零位图、零校徽、无 shell-escape 依赖。",
        "description_en": "Actively maintained LPPL-1.3c TikZ package (optikz v1.3.0) by Martin Beyer for publication-grade laser and optical table diagrams. Covers mirrors, lenses, Pockels cells, gratings, delay stages, and multi-pass amplifiers with a 24-page manual and 20 runnable example snippets.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Martin Beyer (Tatze99)", "upstream_url": "https://github.com/Tatze99/optikz", "stars": 0,
        "entry": "optikz_doc.tex", "cls_file": "optikz.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf optikz_doc.tex", "manual_cmd": "pdflatex optikz_doc.tex && pdflatex optikz_doc.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "光学", "激光", "TikZ", "物理", "LPPL-1.3c"],
        "highlights_zh": [
            "单文件 optikz.sty 即插即用，覆盖实验室常见光学器件",
            "24 页图文对照手册，每个光路示例直接附带完整 TikZ 源码",
            "含蝶形多程放大器、再生放大器与 CPA 啁啾脉冲放大系统范例",
            "零位图与外部脚本依赖，pdfLaTeX 本地 rc=0（458.3 KB）"
        ],
        "highlights_en": [
            "Drop-in optikz.sty with ready-made mirrors, lenses, gratings, and Pockels cells",
            "24-page visual manual pairing rendered optics setups directly with TikZ source",
            "Includes butterfly, regenerative, and CPA laser amplifier schematics",
            "Zero raster images or shell-escape; compiles cleanly with pdfLaTeX (rc=0)"
        ],
        "options_table": [
            ("optikz.sty", "核心宏包", "-", "原样保留以遵循 LPPL-1.3c"),
            ("optikz_doc.tex", "完整手册入口", "-", "编译生成 24 页光路图谱与 API 文档"),
            ("optikz_doc_code/", "示例片段", "-", "20 个可直接复制的光路代码片段")
        ],
        "ai_tips_zh": [
            "保持 optikz.sty 原样不变（LPPL-1.3c）；在新论文中引用时放置于同级目录并 \\usepackage{optikz}。",
            "如需快速复用某个复杂光路，直接从 optikz_doc_code/ 选取对应 .tex 片段调整坐标与角度。"
        ],
        "troubleshooting_zh": [
            "完整手册含 20 幅复杂矢量图与 listings 代码高亮，首次编译约需 60–90 秒属正常现象。",
            "手册代码行有 3 处轻微 Overfull hbox（18–26pt），无缺字或绘图裁剪。"
        ],
    },
    {
        "id": "diagrams/circuitikz-examples",
        "category": "diagrams", "slug": "circuitikz-examples",
        "name_zh": "CircuiTikZ 经典电子电路矢量图集",
        "name_en": "CircuiTikZ Standalone Circuit Schematics",
        "tagline_zh": "MIT 协议 8 套独立可编译电子电路矢量原理图（运放/滤波器/振荡器/比较器）",
        "tagline_en": "MIT-licensed collection of 8 clean standalone CircuiTikZ schematics",
        "description_zh": "基于 CircuiTikZ 的 8 套简洁、可独立编译的模拟电子与信号处理电路原理图（kroux/circuitikz-examples，MIT 协议）：包含 RC 相移振荡器、运算放大器、带通滤波器、低通滤波器、比较器、包络检波、锁存器与基础回路。已剔除上游无对应源码的孤立预编译 PDF。",
        "description_en": "Collection of 8 standalone MIT-licensed CircuiTikZ circuit schematics: RC phase-shift oscillator, op-amp amplifier, bandpass filter, low-pass filter, comparator, envelope detector, latch, and basic circuit. Excluded orphan prebuilt PDF lacking matching .tex source.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "kroux", "upstream_url": "https://github.com/kroux/circuitikz-examples", "stars": 0,
        "entry": "phaseshiftosc.tex", "cls_file": "phaseshiftosc.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf phaseshiftosc.tex", "manual_cmd": "pdflatex phaseshiftosc.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "电路图", "CircuiTikZ", "电子工程", "MIT"],
        "highlights_zh": [
            "8/8 全部独立电路源码实测 pdfLaTeX rc=0 通过",
            "涵盖振荡器、运放、高低/带通滤波器、比较器与锁存器",
            "纯矢量 standalone 格式，可直接嵌入论文、实验报告与试卷",
            "零位图依赖、无多余脚本，体积轻量"
        ],
        "highlights_en": [
            "All 8 standalone schematics verified cleanly (rc=0) with pdfLaTeX",
            "Covers oscillators, op-amps, bandpass/LPF filters, comparators, and latches",
            "Pure vector standalone outputs ideal for papers, lab reports, and exams",
            "Lightweight with zero raster dependencies"
        ],
        "options_table": [
            ("phaseshiftosc.tex", "RC 相移振荡器", "-", "三节 RC 移相 + 反相运放振荡电路（主入口）"),
            ("amplifier.tex", "运放放大器", "-", "经典运算放大器电路"),
            ("bandpass.tex / lpf.tex", "滤波器", "-", "带通与低通有源滤波器原理图"),
            ("comparator.tex / envelope.tex / latch.tex", "信号调理", "-", "比较器、包络检波与锁存电路")
        ],
        "ai_tips_zh": [
            "每张原理图均为根目录下的独立 .tex 文件，直接用 pdflatex <name>.tex 即可生成紧致裁切 PDF。",
            "上游 phaseshiftosc.tex 输出端标签写为 V_oss，正式投稿时可按需改为 V_osc 或 V_out。"
        ],
        "troubleshooting_zh": [
            "若提示 circuitikz 版本参数兼容警告，可在 TeX Live 2024/2025 下正常编译，不影响输出。"
        ],
    },
    {
        "id": "notes/loom-notes",
        "category": "notes", "slug": "loom-notes",
        "name_zh": "Loom 织纹主动回忆学习笔记模板（Overleaf Libertinus 版）",
        "name_en": "Loom Woven Active-Recall Study Notes",
        "tagline_zh": "184 星标 MIT 协议中英双语主动回忆笔记类（织纹封面 + 边注问题 + 掌握度条）",
        "tagline_en": "184-star MIT bilingual CJK/EN active-recall notebook class with woven TikZ cover",
        "description_zh": "面向深度学习与自我检测的开源笔记文档类（Polaris-Aeterna/loom-notes，MIT 协议，184 星）。采用靛蓝、茜红与木犀草黄三色织纹矢量封面与仿铁胆墨水暖色正文，提供挖空练习（主动回忆）、边注提问（\\loose）、交叉线索（\\warp）与掌握度进度条。本收录副本选用跨平台兼容的 Overleaf Libertinus 版本（loom.cls + main.tex），无需 macOS 专属字体。",
        "description_en": "Distinctive 184-star MIT-licensed XeLaTeX notebook class for active-recall studying. Features a woven TikZ cover, indigo/madder/weld editorial palette, fill-in prompts, margin questions (\\loose), recurring thread tags (\\warp), and a visual warmth/mastery gauge. Curated copy uses the portable Overleaf Libertinus edition.",
        "lang": "bilingual", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Polaris (北极甜虾)", "upstream_url": "https://github.com/Polaris-Aeterna/loom-notes", "stars": 184,
        "entry": "main.tex", "cls_file": "loom.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学习笔记", "中英双语", "主动回忆", "XeLaTeX", "Libertinus", "MIT"],
        "highlights_zh": [
            "极具辨识度的三色织纹 TikZ 封面与左侧纵纹页边距装饰",
            "内置主动回忆留白答题区、边注开放问题与掌握度指示条",
            "采用 Libertinus 开源字体版（替代 macOS 专属字体版），跨平台复现稳定",
            "XeLaTeX 本地 clean build rc=0（4 页，0 缺字，0 未定义引用）"
        ],
        "highlights_en": [
            "Signature indigo/madder/weld woven TikZ cover and subtle margin weave rule",
            "Built-in active-recall workspaces, margin questions, and warmth mastery gauges",
            "Portable Libertinus edition avoiding macOS-only system font dependencies",
            "Clean XeLaTeX build (rc=0, 4p, 0 missing chars, 0 undefined refs)"
        ],
        "options_table": [
            ("loom.cls", "核心文档类", "-", "定义织纹封面、配色、主动回忆框与边注宏"),
            ("main.tex", "示例笔记入口", "-", "展示封面、目录、挖空、问题边注与掌握度条")
        ],
        "ai_tips_zh": [
            "必须使用 XeLaTeX 编译（支持 ctex/fontspec 与 Libertinus 字体）。",
            "MIT 许可覆盖文档类与原始结构；编写个人笔记时保留 LICENSE 中的声明。"
        ],
        "troubleshooting_zh": [
            "上游示例第 3 页右侧边注中 \\warp{key lemma} 与 \\loose{is this tight enough?} 距离较近，实际写作时建议错开段落放置。",
            "macOS 上可能提示 PingFang SC 斜体回退警告，无缺字或排版错误。"
        ],
    },
    {
        "id": "notes/lecture-notes-class",
        "category": "notes", "slug": "lecture-notes-class",
        "name_zh": "LaTeX Lecture Notes 学术课程/研讨/报告讲义类",
        "name_en": "LaTeX Lecture Notes Class (CTAN)",
        "tagline_zh": "112 星标 MIT 协议 CTAN 多模式讲义文档类（支持 course/seminar/talk 与边注）",
        "tagline_en": "112-star MIT CTAN-listed class for course, seminar, and talk lecture notes",
        "description_zh": "由 V.H. Belvadi 维护并收录于 CTAN 的经典讲义文档类（lecturenotes.cls v3，MIT 协议，112 星）。原生支持 course（课程）、seminar（研讨班）、talk（学术报告）三种版式，内置优雅的旁注讲次时间戳、三线表与多语言支持，零校徽零外部图片依赖。",
        "description_en": "CTAN-listed MIT-licensed lecture-notes class (v3) by V.H. Belvadi. Supports course, seminar, and two-column talk modes with clean margin lecture timestamps, booktabs tables, and multilingual options with zero external logos or images.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "V.H. Belvadi", "upstream_url": "https://github.com/vhbelvadi/LaTeX-lecture-notes-class", "stars": 112,
        "entry": "sample/lecturenotes-sample.tex", "cls_file": "lecturenotes.cls", "work_dir": "sample",
        "compile_cmd": "TEXINPUTS=.:..: latexmk -norc -no-shell-escape -xelatex lecturenotes-sample.tex", "manual_cmd": "TEXINPUTS=.:..: xelatex lecturenotes-sample.tex && TEXINPUTS=.:..: xelatex lecturenotes-sample.tex",
        "compile_status": "verified",
        "tags": ["课程讲义", "研讨笔记", "边注", "CTAN", "MIT"],
        "highlights_zh": [
            "CTAN 正式收录，2017–2025 长期维护的成熟讲义类",
            "一键切换 course / seminar / talk（双栏）三种学术记录模式",
            "经典人文与数学排版气息，自带边注讲次时间标记与 booktabs 表格",
            "零外部图片与校徽，XeLaTeX 本地 rc=0（5 页）"
        ],
        "highlights_en": [
            "CTAN-listed class maintained from 2017 to 2025",
            "Switch effortlessly between course, seminar, and two-column talk layouts",
            "Crisp editorial typography with margin lecture markers and booktabs tables",
            "Zero external assets; clean XeLaTeX build (rc=0, 5p)"
        ],
        "options_table": [
            ("course / seminar / talk", "文档模式", "course", "控制目录、讲次编号与单双栏布局"),
            ("\\spemail / \\email", "邮箱占位", "-", "主讲人与记录人联系邮箱（示例为占位符）"),
            ("lecturenotes.cls", "核心类", "-", "位于仓库根目录，从 sample/ 编译时加 TEXINPUTS=.:..:")
        ],
        "ai_tips_zh": [
            "因 lecturenotes.cls 位于上级目录，在 sample/ 编译时请携带 TEXINPUTS=.:..:（或将 .cls 复制到同目录）。",
            "v3 默认依赖 unicode-math，请务必使用 XeLaTeX 或 LuaLaTeX 编译。"
        ],
        "troubleshooting_zh": [
            "日志中存在少量 mathtools/unicode-math 加载顺序提示与 2 处 1–4pt 轻微 hbox 提示，无缺字与错误。"
        ],
    },
    {
        "id": "posters/marrakech-poster",
        "category": "posters", "slug": "marrakech-poster",
        "name_zh": "Marrakech Poster 多配色 A0 科研海报主题",
        "name_en": "Marrakech A0 Beamerposter (11 City Palettes)",
        "tagline_zh": "MIT 协议 11 套城市配色 A0 三栏海报（含图文摘要、消融实验表与同步 TikZ 图）",
        "tagline_en": "MIT A0 3-column beamerposter with 11 city palettes, TikZ diagrams, and ablation tables",
        "description_zh": "设计水准极高的开源学术海报主题（asadikine/marrakech-poster，MIT 协议）。内置 11 套可一键切换的城市配色方案（默认暖陶土 Marrakech），所有 TikZ 方法图、双任务编解码结构图、booktabs 消融实验表、二维码与页脚徽标占位条全部与主题色联动。内置通用几何占位徽标（YOUR LAB 等），零真实大学商标。",
        "description_en": "Exceptionally polished MIT-licensed A0 3-column beamerposter theme with 11 switchable city color palettes (default warm terracotta Marrakech). Features palette-synced TikZ graphical abstract and model diagrams, booktabs ablation tables, QR code block, and synthetic geometric logo placeholders (zero real university trademarks).",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Amine Sadikine", "upstream_url": "https://github.com/asadikine/marrakech-poster", "stars": 0,
        "entry": "main.tex", "cls_file": "beamerthememarrakech.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "beamerposter", "A0", "多配色", "TikZ", "MIT"],
        "highlights_zh": [
            "顶刊/顶会水准的 A0 三栏海报信息层级与暖陶土学术配色",
            "内置 11 套城市配色一键切换，TikZ 框图与图表自动跟随主题色",
            "包含图文摘要、公式建模、消融表、定性对比图、QR 码与通用占位徽标条",
            "零真实校徽、零个人邮箱，pdfLaTeX 干净构建 rc=0（340.3 KB）"
        ],
        "highlights_en": [
            "Conference-ready A0 3-column hierarchy with warm editorial typography",
            "11 switchable city palettes automatically synced to TikZ figures and tables",
            "Complete graphical abstract, equations, ablation tables, qualitative grid, QR & logo strip",
            "100% synthetic placeholder logos and emails; clean pdfLaTeX build (rc=0)"
        ],
        "options_table": [
            ("beamerthememarrakech.sty", "主题与配色", "-", "集中管理 11 套城市配色、卡片与字体样式"),
            ("figures/*.tex", "矢量框图", "-", "随主题色自动同步的图文摘要与网络结构图"),
            ("tables/ablation.tex", "实验表格", "-", "booktabs 三线表消融对比结果")
        ],
        "ai_tips_zh": [
            "编译时确保 figures/ 和 tables/ 与 main.tex 位于同级目录。",
            "将 figures/logos.pdf 替换为你所在机构或课题组的授权横排徽标即可直接打印出图。"
        ],
        "troubleshooting_zh": [
            "日志中会出现若干无害的 hyperref PDF-string 提示，不影响海报打印与高清矢量输出。"
        ],
    },
    {
        "id": "posters/modernposter",
        "category": "posters", "slug": "modernposter",
        "name_zh": "Modernposter Metropolis 风格双栏 A0 海报类",
        "name_en": "Modernposter 2-Column A0 Poster Class (CTAN)",
        "tagline_zh": "CC-BY-SA-4.0 极简现代 Metropolis 配色双栏 a0poster 类（22 KB 零位图）",
        "tagline_en": "CC-BY-SA-4.0 minimalist Metropolis-inspired 2-column a0poster class (zero assets)",
        "description_zh": "收录于 CTAN 的轻量极简 A0 竖版学术海报文档类（derlerd/modernposter v1.03.1，CC-BY-SA-4.0 协议）。灵感来自经典 Metropolis Beamer 主题，采用深岩灰顶栏与琥珀橙强调色，提供 \\posterbox 与 \\doubleposterbox 卡片布局，源码仅约 22 KB 且零图片零校徽依赖。再分发修改版需遵守 CC-BY-SA-4.0 署名与相同方式共享条款。",
        "description_en": "Lightweight CTAN-listed A0 portrait poster class (v1.03.1) inspired by the Metropolis Beamer theme. Uses slate-and-amber cards (\\posterbox, \\doubleposterbox) with zero external images or logos (~22 KB total). Licensed under CC-BY-SA-4.0 (attribution and ShareAlike apply).",
        "lang": "en", "engine": "pdfLaTeX", "license": "CC-BY-SA-4.0", "origin": "github",
        "author": "David Derler", "upstream_url": "https://github.com/derlerd/modernposter", "stars": 0,
        "entry": "demo.tex", "cls_file": "modernposter.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf demo.tex", "manual_cmd": "pdflatex demo.tex && pdflatex demo.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "a0poster", "Metropolis", "极简", "CTAN", "CC-BY-SA-4.0"],
        "highlights_zh": [
            "极简现代 Metropolis 深岩灰+琥珀橙视觉语言，打印清晰高对比",
            "全部源码约 22 KB，零外部图片/校徽依赖，秒级编译完成（5.7s）",
            "内置 \\posterbox 与 \\doubleposterbox 双栏/通栏卡片排版命令",
            "CTAN 收录，pdfLaTeX 干净构建 rc=0（98.1 KB）"
        ],
        "highlights_en": [
            "Clean Metropolis slate-and-amber palette with high print contrast",
            "Tiny ~22 KB codebase with zero image dependencies and fast builds",
            "Simple \\posterbox and \\doubleposterbox commands for 1- or 2-column cards",
            "CTAN-listed; verified clean pdfLaTeX build (rc=0, 98.1 KB)"
        ],
        "options_table": [
            ("\\posterbox{title}{body}", "单栏卡片", "-", "在当前列生成带深色标题栏的卡片"),
            ("\\doubleposterbox{title}{body}", "跨栏卡片", "-", "生成横跨双栏的宽幅内容框"),
            ("\\highlight{text}", "强调色", "-", "使用琥珀橙强调关键词")
        ],
        "ai_tips_zh": [
            "本模板采用 CC-BY-SA-4.0 协议，衍生修改并公开再分发时请保留署名并继续以 CC-BY-SA-4.0 开源。",
            "如需修改联系邮箱，请直接编辑 demo.tex 中的占位符 firstname.lastname@domain.com。"
        ],
        "troubleshooting_zh": [
            "生成页面尺寸略宽于标准 ISO A0（约 2466x3373 pt），送印前可在打印对话框选择“适应纸张尺寸”或微调 geometry。"
        ],
    },
    {
        "id": "books/tufte-latex",
        "category": "books", "slug": "tufte-latex",
        "name_zh": "Tufte-LaTeX 经典边注书籍与讲义类",
        "name_en": "Tufte-LaTeX Book & Handout Classes",
        "tagline_zh": "Apache-2.0 经典宽边注、边栏引用与全宽图表学术书/讲义类（官方上游）",
        "tagline_en": "Apache-2.0 Tufte-inspired sidenote, margin-citation, and full-width figure classes",
        "description_zh": "经典 Tufte-LaTeX 文档类官方仓库（Tufte-LaTeX/tufte-latex，Apache-2.0 协议；附带 tufte.bst 为 LPPL-1.0+ 协议）。受 Edward R. Tufte 著作版式启发，同时提供 tufte-book 与 tufte-handout 两大文档类，主打宽边栏注释（\\sidenote）、边栏引用（\\cite）、全宽图表（figure*）与清爽 booktabs 三线表。本仓库保留完整矢量示例图（目录名由 graphics/ 调整为 images/ 以适配仓库追踪规则），已剔除未被引用的第三方 PNG 图片。",
        "description_en": "Canonical Tufte-LaTeX classes (tufte-book and tufte-handout) under Apache-2.0 (tufte.bst under LPPL-1.0+). Features generous sidenotes, margin citations, full-width figures, and booktabs tables. Unreferenced raster images from upstream were omitted; vector sample figures were placed in images/ so Git tracks them cleanly.",
        "lang": "en", "engine": "pdfLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "Kevin Godby, Bil Kleb, Bill Wood", "upstream_url": "https://github.com/Tufte-LaTeX/tufte-latex", "stars": 0,
        "entry": "sample-book.tex", "cls_file": "tufte-book.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf sample-book.tex", "manual_cmd": "pdflatex sample-book.tex && bibtex sample-book && pdflatex sample-book && pdflatex sample-book",
        "compile_status": "verified",
        "tags": ["书籍", "边注", "讲义", "Tufte", "Apache-2.0", "学术出版"],
        "highlights_zh": [
            "同时包含 tufte-book.cls 书籍类与 tufte-handout.cls 讲义类，开箱可用",
            "标志性宽边注栏与 \\sidenote、\\marginnote、边栏引用 \\cite 深度整合",
            "提供 marginfigure、figure* 全宽浮动体与 booktabs 三线表排版范例",
            "pdfLaTeX 干净编译通过（rc=0，42 页，297.2 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Includes both tufte-book.cls and tufte-handout.cls out of the box",
            "Signature wide margin column integrating sidenotes, marginnotes, and citations",
            "Complete examples of marginfigure, full-width figure*, and booktabs tables",
            "Clean pdfLaTeX build (rc=0, 42 pages, 297.2 KB) with zero missing glyphs or undef refs"
        ],
        "options_table": [
            ("twoside / oneside", "双面 / 单面", "oneside", "控制书籍奇偶页边注方向"),
            ("justified", "两端对齐", "raggedright", "默认左对齐减少窄栏词距拉伸"),
            ("notoc", "关闭定制目录", "false", "恢复 LaTeX 默认目录样式"),
            ("\\sidenote[num][off]{text}", "边注命令", "-", "自动编号并在右侧宽栏排印注释")
        ],
        "ai_tips_zh": [
            "需编译讲义版时将入口改为 sample-handout.tex，主类替换为 tufte-handout。",
            "附带 tufte.bst 采用 LPPL-1.0+ 协议，请勿随意改动其原始文件名或版权声明。",
            "浮动物体过多触发 Too many unprocessed floats 时，在文档中调用 \\morefloats。"
        ],
        "troubleshooting_zh": [
            "样本中部分窄栏标题或超长网址会产生少量 Overfull hbox 提示，属正常排版现象，可配合 \\sloppy 或 microtype 微调。"
        ],
    },
    {
        "id": "papers/quantum-journal",
        "category": "papers", "slug": "quantum-journal",
        "name_zh": "Quantum 量子科学开放获取期刊论文类",
        "name_en": "Quantum Open-Access Journal Article Class",
        "tagline_zh": "LPPL-1.3c+ 量子信息领域主流开放获取期刊双栏论文类（附量子综述类）",
        "tagline_en": "LPPL-1.3c+ official two-column class for Quantum journal (plus quantumview.cls)",
        "description_zh": "量子信息与物理顶刊 Quantum 官方 LaTeX 文档类（quantum-journal/quantum-journal v6.1，LPPL-1.3c+ 协议）。采用紫色系学术强调色、作者 ORCID 徽标、DOI 超链接规范与 arxiv 兼容开关，同时提供 quantumarticle.cls 研究论文类、quantumview.cls 观点综述类及 quantum.bst 参考文献样式。本仓库已排除 install.sh、install.ps1 与预编译 PDF，并将示例图 example-plot.pdf 置于 figures/ 以适配仓库追踪规则。",
        "description_en": "Official LaTeX document class (v6.1, LPPL-1.3c+) for Quantum — the open-access journal for quantum science. Includes quantumarticle.cls, quantumview.cls, quantum.bst, and a complete usage template with ORCID, DOI hyperlinks, and arXiv compatibility options. Install scripts and prebuilt PDFs excluded; example-plot.pdf placed in figures/ for clean Git tracking.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "Quantum Journal", "upstream_url": "https://github.com/quantum-journal/quantum-journal", "stars": 0,
        "entry": "quantum-template.tex", "cls_file": "quantumarticle.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf quantum-template.tex", "manual_cmd": "pdflatex quantum-template.tex && bibtex quantum-template && pdflatex quantum-template && pdflatex quantum-template",
        "compile_status": "verified",
        "tags": ["期刊论文", "双栏", "量子科学", "LPPL-1.3c+", "arXiv", "ORCID"],
        "highlights_zh": [
            "同时收录 quantumarticle.cls、quantumview.cls 与 quantum.bst 官方原版文件",
            "内置 unpublished、onecolumn、accepted 等实用出版状态开关",
            "规范化演示 ORCID 链接、完整 DOI 参考文献与高质量矢量图排版",
            "pdfLaTeX 干净编译通过（rc=0，5 页，450.2 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Verbatim upstream quantumarticle.cls, quantumview.cls, and quantum.bst",
            "Convenient unpublished, onecolumn, titlepage, and accepted class options",
            "Demonstrates ORCID badges, full DOI bibliography style, and vector plot integration",
            "Verified clean pdfLaTeX build (rc=0, 5 pages, 450.2 KB) with zero undef refs"
        ],
        "options_table": [
            ("twocolumn / onecolumn", "双栏 / 单栏", "twocolumn", "切换论文栏数布局"),
            ("unpublished", "未发表预印本模式", "false", "隐藏 Quantum 专属页脚与品牌水印"),
            ("accepted=YYYY-MM-DD", "录用日期标注", "-", "在首页页脚生成录用与校验提示"),
            ("noarxiv", "关闭 arXiv 适配", "false", "向非 arXiv 平台投稿时可关闭")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c+ 协议，请原样保留 quantumarticle.cls、quantumview.cls 与 quantum.bst，勿改名修改后冒充官方类。",
            "如需生成非 Quantum 投稿预印本，请在 \\documentclass 选项中添加 unpublished。"
        ],
        "troubleshooting_zh": [
            "在只读 TEXMFVAR 沙箱中若触发 bbm10 mktexpk 生成失败，请指定可写 TEXMFVAR 与 VARTEXFONTS 目录后复编。"
        ],
    },
    {
        "id": "notes/project-logbook",
        "category": "notes", "slug": "project-logbook",
        "name_zh": "Project Logbook 科研实验与会议日志类",
        "name_en": "Project Logbook Research & Meeting Diary Class",
        "tagline_zh": "Apache-2.0 多协作者科研日志类，含会议纪要、分级待办与实验表格",
        "tagline_en": "Apache-2.0 multi-contributor research logbook with meeting boxes and priority todos",
        "description_zh": "荷兰 eScience Center 发布的科研项目日志文档类（apalha/project-logbook，Apache-2.0 协议，NOTICE 中完整保留原 JJGO/research-logbook MIT 版权声明）。支持主维护者与多协作者身份标识、按日期归档的会议纪要框（MeetingMinutes）、高低优先级待办框、高亮备注、算法伪代码及 booktabs 实验表格。本仓库已将上游软链接改为实体副本，移除机构徽标与来源不明的 LSTM.png 并替换为占位框，并修正了示例中的一处悬空交叉引用（sub:preprocessing -> sec:topic_A）。",
        "description_en": "Multi-contributor research logbook class (Apache-2.0, preserving JJGO/research-logbook MIT NOTICE) for tracking meetings, prioritized todos, highlighted notes, algorithms, and booktabs experiment tables. Symlink materialized, third-party logos and unverified LSTM.png omitted with placeholder boxes, and one broken upstream ref fixed.",
        "lang": "en", "engine": "pdfLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "Artur Palha (Netherlands eScience Center)", "upstream_url": "https://github.com/apalha/project-logbook", "stars": 0,
        "entry": "logbook.tex", "cls_file": "project-logbook.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf logbook.tex", "manual_cmd": "pdflatex logbook.tex && biber logbook && pdflatex logbook.tex && pdflatex logbook.tex",
        "compile_status": "verified",
        "tags": ["实验记录", "科研日志", "会议纪要", "Apache-2.0", "biber", "协作"],
        "highlights_zh": [
            "专为长期课题组协作设计，支持维护者与多协作者 ID 自动关联",
            "内置交替底色的会议纪要框、高低优先级待办条与高亮备注环境",
            "完整展示算法伪代码、代码清单、矢量实验曲线与 booktabs 三线表",
            "已清理第三方徽标与外部图片，pdfLaTeX 干净编译 rc=0（16 页，0 未解引用）"
        ],
        "highlights_en": [
            "Built for collaborative labs with maintainer and contributor ID tracking",
            "Alternating-tint meeting minutes boxes, priority todo bars, and highlighted notes",
            "Includes algorithm pseudocode, code listings, spectral FEM plots, and booktabs tables",
            "Cleanly sanitized assets; verified pdfLaTeX build (rc=0, 16 pages, 0 undef refs)"
        ],
        "options_table": [
            ("\\SetMaintainer{name}{id}{affil}", "设置主维护者", "-", "封面显示并自动注册为协作者"),
            ("\\CreateContributor{k}{n}{id}{a}", "添加协作者", "-", "供纪要与待办框通过 key 引用"),
            ("\\SetInstitutionLogo{path}", "封面机构徽标", "空(占位)", "留空自动回退至通用占位图"),
            ("HighlightedNote", "高亮备注环境", "-", "可选标题，用于突出阶段性结论")
        ],
        "ai_tips_zh": [
            "保留根目录 NOTICE 文件以满足 Apache-2.0 与上游 JJGO/research-logbook MIT 署名义务。",
            "如需恢复封面徽标，将授权 logo 置于 figures/ 后传入 \\SetInstitutionLogo{figures/your-logo.pdf}。"
        ],
        "troubleshooting_zh": [
            "参考文献使用 biber 处理，手动编译时切勿误用 bibtex。"
        ],
    },
    {
        "id": "thesis/tpu-master-thesis",
        "category": "thesis", "slug": "tpu-master-thesis",
        "name_zh": "东京工艺大学日文修士论文模板（非官方）",
        "name_en": "Tokyo Polytechnic University Master's Thesis (Japanese, LuaLaTeX)",
        "tagline_zh": "MIT 日本理工科修士论文模板，基于 jlreq + LuaLaTeX + HaranoAji 日文字体",
        "tagline_en": "MIT Japanese master's thesis template using jlreq, LuaLaTeX, and HaranoAji fonts",
        "description_zh": "来自日本东京工艺大学 Kang 研究室的日文修士论文开源模板（tpu-kanglabs/template-master-thesis，MIT 协议）。基于日本印刷标准 jlreq 文档类与 luatexja-fontspec，调用 TeX Live 内置 HaranoAji 开源日文字体实现高水准日英混排，分离 meta.tex、latex/ 样式与 chapters/ 章节，附带双语摘要与 biblatex 参考文献。本仓库已排除 .claude/、.devcontainer/、scripts/ 与 npm/uv 工具链文件，并将校徽图片替换为占位框。",
        "description_en": "Open-source Japanese master's thesis template (MIT) from Kang Labs at Tokyo Polytechnic University. Built on jlreq, LuaLaTeX, and TeX Live's bundled HaranoAji fonts with clean separation of metadata, styles, chapters, bilingual abstracts, and biblatex references. Tooling dotfiles and university crest image replaced/excluded.",
        "lang": "ja", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "tpu-kanglabs", "upstream_url": "https://github.com/tpu-kanglabs/template-master-thesis", "stars": 0,
        "entry": "thesis.tex", "cls_file": "latex/tpu-thesis.cls", "work_dir": ".",
        "compile_cmd": "TEXINPUTS=.:./latex//: latexmk -norc -no-shell-escape -lualatex thesis.tex", "manual_cmd": "TEXINPUTS=.:./latex//: lualatex thesis.tex && biber thesis && TEXINPUTS=.:./latex//: lualatex thesis.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "日本", "日文", "jlreq", "LuaLaTeX", "MIT"],
        "highlights_zh": [
            "填补东亚日文学位论文空白，采用现代日本出版标准 jlreq + LuaLaTeX",
            "直接使用 TeX Live 自带 HaranoAji 字体，无需额外安装商业日文字体",
            "模块化结构（meta.tex、latex/、chapters/、bibliography/），含日英双摘要",
            "LuaLaTeX 干净编译通过（rc=0，8 页，103.8 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Modern Japanese thesis layout built on jlreq and luatexja-fontspec",
            "Uses bundled HaranoAji OpenType fonts with zero proprietary font dependencies",
            "Clean modular layout separating metadata, class/style files, chapters, and bibliography",
            "Verified clean LuaLaTeX build (rc=0, 8 pages, 0 missing glyphs, 0 overfull hboxes)"
        ],
        "options_table": [
            ("meta.tex", "论文元数据", "-", "统一配置日英标题、学籍号、导师与提交年月"),
            ("latex/tpu-thesis.cls", "主论文文档类", "-", "修士论文完整封面、摘要与正文版式"),
            ("latex/tpu-abstract.cls", "概要独立文档类", "-", "配合 abstract.tex 单独输出论文概要")
        ],
        "ai_tips_zh": [
            "必须设置 TEXINPUTS=.:./latex//: 以让 LuaLaTeX 找到 latex/ 子目录中的 .cls/.sty 文件。",
            "如需插入校徽请自行确认学校授权后置于 figures/ 并修改 chapters/01_introduction.tex。"
        ],
        "troubleshooting_zh": [
            "在只读缓存沙箱下运行 LuaLaTeX 时，需通过 TEXMFVAR、TEXMFCACHE 与 XDG_CACHE_HOME 指向可写目录。"
        ],
    },
    {
        "id": "homework-exams/nih-r01-grant",
        "category": "homework-exams", "slug": "nih-r01-grant",
        "name_zh": "NIH R01 医学基金申报书模板",
        "name_en": "NIH R01 Research Grant Proposal Template",
        "tagline_zh": "MIT 极简规范的美国国立卫生研究院 R01 基金申报骨架（PA-20-185）",
        "tagline_en": "MIT clean NIH R01 grant proposal scaffold following PA-20-185 structure",
        "description_zh": "面向生命科学与生物医学研究者的 NIH R01 基金申报书模板（Noble-Lab/nih-latex，MIT 协议）。严格对齐 PA-20-185 格式规范（0.5 英寸页边距、Helvetica 无衬线字体、紧凑标题），内置从封面截止日期、PHS Assignment Request、Project Summary/Narrative、Specific Aims 到 Research Strategy（Significance/Innovation/Approach）与预算说明的完整章节骨架及可一键关闭的官方填报提示宏 \\instructions。已排除上游 makefile 与预编译 PDF。",
        "description_en": "Lightweight NIH R01 grant proposal template (MIT) aligned with PA-20-185 formatting guidelines (0.5-in margins, Helvetica sans-serif, compact headings). Provides full scaffolding from cover deadlines through Specific Aims, Research Strategy, Bibliography, Resource Sharing, Budget Justification, and Resources with toggleable \\instructions macros.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "William Stafford Noble Lab", "upstream_url": "https://github.com/Noble-Lab/nih-latex", "stars": 0,
        "entry": "nih-r01.tex", "cls_file": "article (single-file)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf nih-r01.tex", "manual_cmd": "pdflatex nih-r01.tex && pdflatex nih-r01.tex",
        "compile_status": "verified",
        "tags": ["基金申请", "NIH", "R01", "生物医学", "单文件", "MIT"],
        "highlights_zh": [
            "单文件极简零依赖架构，覆盖 NIH R01 全套申报章节与评审要点",
            "提供可一键关闭的 \\instructions 官方填报提示宏与 \\fixme 待办高亮宏",
            "严格遵循 0.5 英寸页边距、Helvetica 字体与紧凑章节间距要求",
            "pdfLaTeX 干净编译通过（rc=0，12 页，61.3 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Minimal single-file scaffold covering every NIH R01 proposal section",
            "Toggleable \\instructions guideline text and red \\fixme drafting markers",
            "Follows 0.5-inch margin, Helvetica, and compact heading formatting rules",
            "Clean pdfLaTeX build (rc=0, 12 pages, 61.3 KB) with zero missing glyphs"
        ],
        "options_table": [
            ("\\instructions{text}", "官方填报提示", "开启", "终稿提交前取消注释空定义即可一键隐藏"),
            ("\\fixme{text}", "红字待修标记", "开启", "草稿审校阶段用于高亮未完段落"),
            ("\\myparagraph{title}", "紧凑段首标题", "-", "在不浪费页数的前提下突出关键卖点")
        ],
        "ai_tips_zh": [
            "提交前务必对照最新年度 NIH 申报指南核对页数上限与字体要求（PA-20-185 为历史参考号）。",
            "提交终稿前取消导言区 \\renewcommand{\\instructions}[1]{} 的注释以隐藏全部提示文字。"
        ],
        "troubleshooting_zh": [
            "如需添加参考文献，请在文末取消 natbib \\bibliography 相关行注释并配合 bibtex 编译。"
        ],
    },
    {
        "id": "homework-exams/palatino-homework",
        "category": "homework-exams", "slug": "palatino-homework",
        "name_zh": "Palatino 数学与计算机课程作业模板",
        "name_en": "Palatino Math & CS Homework Template",
        "tagline_zh": "MIT 极简优雅的 Palatino 字体课程作业类，含证明环境与高频数学宏",
        "tagline_en": "MIT clean Palatino homework class with theorem/proof helpers and math macros",
        "description_zh": "广受欢迎的高校数学与计算机课程作业模板（jstrieb/homework-template，MIT 协议）。使用经典 Palatino 衬线字体与小大写（small-caps）题号标题，内置姓名/学号/课程/作业号键值对类选项与 hw-shortcuts.sty 高频概率论与集合论宏命令。本仓库已将示例中的个人姓名、学号与邮箱域名脱敏为通用占位符（Alex Student / student@university.example），并排除 Makefile 与预编译 PDF/PNG。",
        "description_en": "Clean university math and CS homework class (MIT) styled with Palatino and small-caps problem headers. Uses key-value class options for metadata and bundles hw-shortcuts.sty for common math, probability, and complexity macros. Example personal metadata sanitized to neutral placeholders; Makefile and prebuilt outputs excluded.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Jacob Strieb", "upstream_url": "https://github.com/jstrieb/homework-template", "stars": 0,
        "entry": "example.tex", "cls_file": "homework.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["课程作业", "数学", "计算机", "Palatino", "极简", "MIT"],
        "highlights_zh": [
            "经典 Palatino 衬线 + 小大写题号排版，视觉舒适耐读",
            "homework.cls 采用键值对类选项，快速切换姓名、课程、编号与邮箱域名",
            "配套 hw-shortcuts.sty 封装常见集合、期望、概率与复杂度宏",
            "pdfLaTeX 干净编译通过（rc=0，4 页，133.5 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Refined Palatino typography with crisp small-caps problem headers",
            "Key-value class options for name, ID, emaildomain, course, and assignment number",
            "Bundled hw-shortcuts.sty providing concise math and probability notation",
            "Verified clean pdfLaTeX build (rc=0, 4 pages, 0 warnings, 0 overfull hboxes)"
        ],
        "options_table": [
            ("name / course / num", "作业元数据", "必填", "通过 \\documentclass 键值传入页眉"),
            ("andrewid / emaildomain", "学号与邮箱域", "university.example", "组合生成页眉联系邮箱"),
            ("type / probword", "标题前缀", "Homework / Problem", "可切换为 Lab、Quiz 或中文标签"),
            ("\\todo", "待办占位标记", "-", "草稿阶段标记尚未完成的证明步骤")
        ],
        "ai_tips_zh": [
            "复用时请将 example.tex 顶部的 name、andrewid、emaildomain、course 与 num 替换为自己的课程信息。",
            "homework.cls 中已加载 hyperref，若需额外宏包选项请使用 \\PassOptionsToPackage。"
        ],
        "troubleshooting_zh": [
            "若使用 XeLaTeX/LuaLaTeX 编译，需移除 homework.cls 中 hyperref 的 pdftex 驱动选项。"
        ],
    },
    {
        "id": "diagrams/tikzorbital",
        "category": "diagrams", "slug": "tikzorbital",
        "name_zh": "tikzorbital 原子与分子轨道矢量绘图包",
        "name_en": "tikzorbital Atomic & Molecular Orbital Diagrams",
        "tagline_zh": "LPPL-1.3+ 化学与量子物理专用 TikZ 轨道包，支持 s/p/d 轨道与 Walsh 相关图",
        "tagline_en": "LPPL-1.3+ TikZ package for atomic orbitals, electron spins, and MO Walsh diagrams",
        "description_zh": "法国波城大学 Germain Vallverdu 编写的经典 TikZ 化学与量子物理绘图宏包（gVallverdu/tikzorbital，LPPL-1.3+ 协议）。内置 s、p、d、lobe 等轨道阴影绘制命令，支持电子自旋箭头数量、相位配色、旋转缩放与多层叠加，并附 18 页完整使用手册与 AH2 分子轨道 Walsh 相关图示例。",
        "description_en": "TikZ package by Germain Vallverdu (LPPL-1.3+) for drawing shaded s, p, d, and lobe atomic orbitals with electron spins, phase colors, and scaling. Ships with an 18-page manual demonstrating a full AH2 Walsh molecular orbital correlation diagram.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3+", "origin": "github",
        "author": "Germain Vallverdu", "upstream_url": "https://github.com/gVallverdu/tikzorbital", "stars": 0,
        "entry": "tikzorbital.tex", "cls_file": "tikzorbital.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf tikzorbital.tex", "manual_cmd": "pdflatex tikzorbital.tex && pdflatex tikzorbital.tex",
        "compile_status": "verified",
        "tags": ["TikZ", "化学", "量子物理", "分子轨道", "LPPL-1.3+", "矢量绘图"],
        "highlights_zh": [
            "填补化学与量子物理矢量轨道绘图空白，告别手绘位图模糊",
            "一条 \\orbital 命令绘制 s/p/d/lobe 轨道及正负相位渐变阴影",
            "自带电子自旋箭头（nelec）与分子轨道能级连接示例（Walsh 图）",
            "pdfLaTeX 干净编译通过（rc=0，18 页，226.9 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Fills the chemistry and quantum-physics vector diagram gap cleanly",
            "Concise \\orbital command draws shaded s, p, d, and lobe orbitals with phase colors",
            "Supports electron spin arrows (nelec) and full MO correlation diagrams",
            "Clean pdfLaTeX build (rc=0, 18 pages, 226.9 KB) with zero missing glyphs or undef refs"
        ],
        "options_table": [
            ("nelec", "0 / 1 / 2", "0", "在轨道内自动绘制自旋向上/向下电子箭头"),
            ("pcolor / ncolor", "xcolor 颜色", "blue / black!30", "分别控制正负相位波瓣颜色"),
            ("scale / opacity", "浮点数", "1 / 1", "调整轨道尺寸与透明度便于叠加"),
            ("\\setpcolor / \\setncolor", "全局配色宏", "-", "统一切换整张分子轨道图配色方案")
        ],
        "ai_tips_zh": [
            "遵守 LPPL 协议，请原样保留 tikzorbital.sty 文件名与原作者版权声明。",
            "在独立论文中复用时，将 tikzorbital.sty 置于主 .tex 同级目录并 \\usepackage{tikzorbital} 即可。"
        ],
        "troubleshooting_zh": [
            "手册源码清单页有少量无害 Overfull hbox 提示，不影响生成的轨道矢量图形精度。"
        ],
    },
    {
        "id": "notes/latex-datasheet",
        "category": "notes", "slug": "latex-datasheet",
        "name_zh": "电子器件与工程数据手册类（Datasheet）",
        "name_en": "Electronics & Hardware Datasheet Class",
        "tagline_zh": "LPPL-1.3c 经典芯片与硬件产品规格书文档类，含引脚框图、曲线与电气表",
        "tagline_en": "LPPL-1.3c classic semiconductor-style datasheet class with pinout, plot, and spec tables",
        "description_zh": "芬兰开发者 Petteri Aimonen 编写的经典电子元器件数据手册文档类（PetteriAimonen/latex-datasheet-template，LPPL-1.3c 协议）。还原半导体行业标准规格书视觉结构，顶部为品牌与产品大标题，双栏排布特性、应用、引脚内部原理图与特征曲线，次页采用清晰 booktabs 电气参数规格表与极限额定值表，零外部图片、零徽标、零警告。",
        "description_en": "Classic electronics datasheet document class by Petteri Aimonen (LPPL-1.3c). Models standard semiconductor specs with bold title bar, two-column features, vector pinout and curve figures, booktabs electrical specifications, and absolute maximum ratings. Zero external images or logos.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Petteri Aimonen", "upstream_url": "https://github.com/PetteriAimonen/latex-datasheet-template", "stars": 0,
        "entry": "example.tex", "cls_file": "datasheet.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["数据手册", "电子工程", "硬件规格", "booktabs", "LPPL-1.3c", "极简"],
        "highlights_zh": [
            "高度还原经典工业芯片/传感器 Datasheet 排版范式",
            "首页集成分栏要点、纯矢量引脚原理框图与 pgfplots 特征曲线",
            "内置修订版本、日期与页码页脚，便于硬件迭代文档管理",
            "pdfLaTeX 干净编译（rc=0，2 页，155.5 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Authentic semiconductor/component datasheet visual hierarchy",
            "Combines feature bullets, pure-vector pinout diagram, and response curve",
            "Includes revision, date, and page X of Y running footer",
            "Zero-warning clean pdfLaTeX build (rc=0, 2 pages, 155.5 KB)"
        ],
        "options_table": [
            ("\\vendor / \\title", "厂商与器件名", "-", "自动生成顶部标题栏与页眉"),
            ("\\revision / \\date", "修订版本与日期", "-", "显示在双面/单面页脚便于归档"),
            ("tabular + booktabs", "电气参数表", "-", "呈现 Min/Typ/Max/Unit 标准规格")
        ],
        "ai_tips_zh": [
            "保留 datasheet.cls 的 LPPL-1.3c 头部声明，仅修改业务内容文件即可快速产出新器件规格书。",
            "如需中文规格书，建议切换为 XeLaTeX 并引入 ctex 或 xeCJK 配置中文字体。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，直接适用于硬件开源项目随附 PDF 规格文档。"
        ],
    },
    {
        "id": "notes/cheatsheet-template",
        "category": "notes", "slug": "cheatsheet-template",
        "name_zh": "三栏横向数学与课程速查表模板",
        "name_en": "3-Column Landscape Math & Exam Cheatsheet",
        "tagline_zh": "MIT 清爽蓝白高密度三栏横向速查表（单页 A4 零溢出零警告）",
        "tagline_en": "MIT crisp blue-and-white 3-column landscape A4 cheatsheet (zero warnings)",
        "description_zh": "简洁高密度的横向三栏课程速查表模板（HuberNicolas/cheatsheet-template，MIT 协议）。使用蓝色圆角/条形节标题与紧凑行距，单页 A4 高效容纳希腊字母、集合逻辑、分式、微积分、矩阵与级数公式，适合考前 A4 抄录纸或课程参考卡。已排除上游 .latexmkrc 与 GitHub 工作流文件。",
        "description_en": "Compact landscape A4 3-column cheatsheet template (MIT) with clean blue section banners and high-density math typography. Ideal for exam crib sheets and course quick-reference cards. Excluded upstream .latexmkrc and CI workflow files.",
        "lang": "de/en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Nicolas Huber", "upstream_url": "https://github.com/HuberNicolas/cheatsheet-template", "stars": 0,
        "entry": "cheatsheet.tex", "cls_file": "cheatsheet.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf cheatsheet.tex", "manual_cmd": "pdflatex cheatsheet.tex && pdflatex cheatsheet.tex",
        "compile_status": "verified",
        "tags": ["速查表", "数学公式", "考前卡片", "三栏", "MIT", "极简"],
        "highlights_zh": [
            "横向 A4 三栏高信息密度网格，清晰蓝色节标题层次分明",
            "示例完整覆盖字母表、逻辑集合、导数积分、矩阵与级数公式",
            "源码仅两个核心文件（cheatsheet.sty + cheatsheet.tex），易于改造",
            "pdfLaTeX 干净编译（rc=0，1 页，278.4 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "High-density landscape A4 3-column grid with crisp blue section headers",
            "Covers notation, sets, logic, calculus, matrices, and series out of the box",
            "Minimal 2-file layout (cheatsheet.sty + cheatsheet.tex) for rapid customization",
            "Zero-warning clean pdfLaTeX build (rc=0, 1 page, 278.4 KB)"
        ],
        "options_table": [
            ("cheatsheet.sty", "版式与配色", "-", "集中配置三栏宽度、字号与蓝白节标题"),
            ("\\section / \\subsection", "分级条形标题", "-", "自动生成蓝色色块或下划线分隔标题"),
            ("cheatsheet.tex", "公式内容示例", "-", "替换为目标课程知识点即可一页导出")
        ],
        "ai_tips_zh": [
            "编译时不要依赖上游 .latexmkrc，直接使用 latexmk -norc -no-shell-escape -pdf cheatsheet.tex。",
            "示例文案为德语数学术语，可直接替换为英文或（配合 XeLaTeX/ctex）中文课程笔记。"
        ],
        "troubleshooting_zh": [
            "单页内容超出时可适度微调 cheatsheet.sty 中的字号或页边距参数。"
        ],
    },
    {
        "id": "papers/tmlr-style-file",
        "category": "papers", "slug": "tmlr-style-file",
        "name_zh": "TMLR 机器学习研究汇刊官方论文模板",
        "name_en": "TMLR (Transactions on Machine Learning Research) Template",
        "tagline_zh": "Apache-2.0 机器学习核心期刊官方投稿样式，含双盲/录用/预印本三态开关",
        "tagline_en": "Apache-2.0 official TMLR journal style with review, accepted, and preprint modes",
        "description_zh": "机器学习领域主流开放获取期刊 TMLR 官方 LaTeX 样式包（JmlrOrg/tmlr-style-file，Apache-2.0 协议）。包含 tmlr.sty、tmlr.bst 与完整机器学习数学符号表 math_commands.tex，一行宏包选项即可切换双盲审稿、arXiv 预印本与正式录用版本。本仓库已将示例 main.tex 中编辑部真实邮箱替换为占位符（editor*@university.example），并排除预编译 PDF。",
        "description_en": "Official LaTeX style package for Transactions on Machine Learning Research (Apache-2.0). Ships tmlr.sty, tmlr.bst, and math_commands.tex with single-option switching between double-blind review, preprint, and accepted camera-ready modes. Editorial emails in the sample template replaced with neutral placeholders.",
        "lang": "en", "engine": "pdfLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "TMLR / JMLR Org", "upstream_url": "https://github.com/JmlrOrg/tmlr-style-file", "stars": 0,
        "entry": "main.tex", "cls_file": "tmlr.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["机器学习", "期刊论文", "TMLR", "双盲审稿", "Apache-2.0", "预印本"],
        "highlights_zh": [
            "OpenReview 生态主流机器学习期刊 TMLR 官方原版样式文件",
            "一键切换 review（双盲）、preprint（预印本）与 accepted（终稿）三模式",
            "附带标准深度学习数学符号定义文件 math_commands.tex，可直接复用",
            "pdfLaTeX 干净编译（rc=0，7 页，302.8 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Official TMLR style package widely used across OpenReview ML submissions",
            "One-line switch among double-blind review, preprint, and accepted layouts",
            "Includes reusable deep-learning math notation definitions (math_commands.tex)",
            "Zero-warning clean pdfLaTeX build (rc=0, 7 pages, 302.8 KB)"
        ],
        "options_table": [
            ("\\usepackage{tmlr}", "双盲投稿模式", "默认", "隐藏作者信息并显示 Under review 页眉"),
            ("\\usepackage[preprint]{tmlr}", "预印本模式", "-", "公开作者用于 arXiv 发布的清爽版"),
            ("\\usepackage[accepted]{tmlr}", "录用终稿模式", "-", "需配合 \\month 与 \\year 标注发表年月")
        ],
        "ai_tips_zh": [
            "请原样保留 tmlr.sty 与 tmlr.bst，避免修改行距、字号与页边距以免触发期刊格式退稿。",
            "示例 main.tex 中已脱敏邮箱，实际投稿前请按 OpenReview 要求填入正式作者与机构。"
        ],
        "troubleshooting_zh": [
            "首次在只读 TEXMFVAR 环境编译时若触发字体缓存写入提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。"
        ],
    },
    {
        "id": "books/pmichaillat-latex-book",
        "category": "books", "slug": "pmichaillat-latex-book",
        "name_zh": "极简现代学术专著与教材模板（Michaillat）",
        "name_en": "Minimalist Academic Monograph & Book Template",
        "tagline_zh": "MIT 极简克制的经济学/社科专著类，含 9 章+3 附录+定理证明完整范例（69 页）",
        "tagline_en": "MIT minimalist academic book template with 9 chapters, 3 appendices, and theorems (69 pp)",
        "description_zh": "伦敦政经学院 Pascal Michaillat 发布的极简学术专著与教材模板（pmichaillat/latex-book，MIT 协议）。摒弃繁琐色块与装饰框，追求高可读性纸面与屏幕阅读体验，内含 9 章示范正文、3 个附录、命题/定理/证明环境、统一矢量图册 figures.pdf 与 book.bst 参考文献样式。本仓库已将 figures.pdf 置于 figures/ 目录并添加 \\graphicspath{{figures/}} 以适配 Git 追踪。",
        "description_en": "Minimalist academic monograph and textbook template by Pascal Michaillat (MIT). Prioritizes print and screen readability with clean typography across 9 sample chapters, 3 appendices, propositions/proofs, unified figures.pdf asset book, and book.bst. Relocated figures.pdf into figures/ with \\graphicspath for clean Git tracking.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Pascal Michaillat", "upstream_url": "https://github.com/pmichaillat/latex-book", "stars": 0,
        "entry": "book.tex", "cls_file": "book.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf book.tex", "manual_cmd": "pdflatex book.tex && bibtex book && makeindex book && pdflatex book.tex && pdflatex book.tex",
        "compile_status": "verified",
        "tags": ["书籍", "专著", "教材", "极简", "MIT", "索引"],
        "highlights_zh": [
            "克制典雅的学术出版美学，灰度打印与电子屏阅读俱佳",
            "结构极其完整：前言、致谢、Part 分部、9 章、3 附录、参考文献与索引",
            "内置简洁定理/命题/引理/证明排版与 figures.pdf 单页一图统一管理",
            "pdfLaTeX 干净编译（rc=0，69 页，538.2 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Understated monograph design optimized for both print and screen reading",
            "Complete 69-page scaffold: preface, parts, 9 chapters, 3 appendices, bibliography, index",
            "Crisp theorem/proposition/proof formatting and unified figures.pdf workflow",
            "Verified clean pdfLaTeX build (rc=0, 69 pages, 538.2 KB)"
        ],
        "options_table": [
            ("book.tex", "主控文件", "-", "管理书名、作者、分部与章节引入顺序"),
            ("book.sty / book.bst", "版式与文献样式", "-", "集中维护字体、标题、边距与文献格式"),
            ("figures/figures.pdf", "矢量图册", "-", "按页码存放插图，通过 page=N 引用")
        ],
        "ai_tips_zh": [
            "替换插图时保持 figures/figures.pdf 每页一图，或在正文中改用普通 \\includegraphics{figures/fig1.pdf}。",
            "如需中文专著版，可将引擎切换为 XeLaTeX 并结合 ctex 宏包适配中文字体。"
        ],
        "troubleshooting_zh": [
            "在只读 TEXMFVAR 沙箱中若触发字体生成权限错误，请指定可写 TEXMFVAR 与 VARTEXFONTS。"
        ],
    },
    {
        "id": "slides/saint-petersburg",
        "category": "slides", "slug": "saint-petersburg",
        "name_zh": "圣彼得堡大学极简深红 Beamer 主题（非官方）",
        "name_en": "Saint Petersburg Minimalist Crimson Beamer Theme",
        "tagline_zh": "LPPL-1.3c+ 俄罗斯高校极简 16:9 学术汇报主题（XeLaTeX 原生无校徽版）",
        "tagline_en": "LPPL-1.3c+ minimalist 16:9 SPbU-inspired Beamer theme (XeLaTeX, logo-free)",
        "description_zh": "圣彼得堡国立大学风格极简学术 Beamer 主题（igankevich/SaintPetersburg，LPPL-1.3c+ 协议）。采用暖白底色与深红主色克制搭配，原生支持 16:9 宽屏、poster 海报模式与 nologo 无徽标选项，兼容英语与俄语（polyglossia/babel），演示三维 ARMA 海洋波模型与 8 张纯矢量 EPS QQ 验证图。本仓库已由 .dtx/.ins 安全解包生成 .sty 且未捆绑任何校徽文件。",
        "description_en": "Minimalist 16:9 Beamer theme inspired by Saint Petersburg State University colors (LPPL-1.3c+). Pairs crisp off-white slides with deep crimson accents, native nologo and poster options, English/Russian support via polyglossia/babel, and clean vector EPS verification plots. Zero university logos bundled.",
        "lang": "en/ru", "engine": "XeLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "Ivan Gankevich", "upstream_url": "https://github.com/igankevich/SaintPetersburg", "stars": 0,
        "entry": "example.tex", "cls_file": "beamerthemeSaintPetersburg.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex example.tex", "manual_cmd": "xelatex example.tex && xelatex example.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "俄罗斯", "16:9", "极简", "XeLaTeX", "LPPL-1.3c+"],
        "highlights_zh": [
            "填补东欧/俄语区高校极简 Beamer 空白，深红+暖白视觉干净大气",
            "原生支持 16:9 宽屏、nologo 干净封面与 poster 海报拓展模式",
            "零真实校徽文件，XeLaTeX 直接安全渲染矢量 EPS 图表",
            "XeLaTeX 干净编译（rc=0，16 页，154.7 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Fills the Russian/Eastern-European university Beamer gap with refined crimson palette",
            "Native 16:9 widescreen, nologo clean mode, and optional poster mode",
            "Zero bundled logos; renders vector EPS plots natively in XeLaTeX",
            "Clean XeLaTeX build (rc=0, 16 pages, 154.7 KB) with zero missing glyphs or undef refs"
        ],
        "options_table": [
            ("nologo", "隐藏背景徽标", "默认无图", "无校徽文件时保持干净纯色背景"),
            ("poster", "海报排版模式", "false", "配合 beamerposter 输出宽幅学术海报"),
            ("aspectratio=169", "宽屏比例", "16:9", "标准会议投影与屏幕演示比例")
        ],
        "ai_tips_zh": [
            "使用 XeLaTeX 可无 shell-escape 直接渲染 figures/*.eps 矢量插图。",
            "如需切换为俄语演讲稿，在导言区将 polyglossia 语言设置为 russian 并确保已安装西里尔字体。"
        ],
        "troubleshooting_zh": [
            "三个 .sty 文件由上游 .dtx/.ins 通过 pdftex -no-shell-escape 解包生成，保留全部 LPPL-1.3c+ 版权头。"
        ],
    },
    {
        "id": "diagrams/tikz-microbio",
        "category": "diagrams", "slug": "tikz-microbio",
        "name_zh": "tikz-microbio 微生物与实验器具矢量图库",
        "name_en": "tikz-microbio Microbiology & Labware Vector Icons",
        "tagline_zh": "CC0-1.0 生物/医学实验常用纯 TikZ 矢量图标集（细菌、DNA、离心管、培养皿）",
        "tagline_en": "CC0-1.0 pure-TikZ microbiology and wet-lab icons (bacteria, DNA, petri, tube)",
        "description_zh": "面向生命科学与医学研究的轻量纯 TikZ 矢量图标宏集（marccamb/tikz-microbio，CC0-1.0 公共领域）。提供细菌（含填充纹理版）、DNA 双螺旋、序列拼接、代谢网络、分子、禁用滴液、离心管、培养皿与试管等 12 个可调色/可缩放图形宏。本仓库已修正上游 example.tex 中 \\nowater 图标下方误标为 \\molecule 的小笔误。",
        "description_en": "Lightweight pure-TikZ vector icon macros for microbiology and lab diagrams (CC0-1.0). Provides 12 scalable, recolorable icons including bacteria, DNA helix, genome assembly, metabolic network, Eppendorf tube, petri dish, and test tube. Fixed an upstream example label typo under \\nowater.",
        "lang": "en", "engine": "pdfLaTeX", "license": "CC0-1.0", "origin": "github",
        "author": "Marc Camb", "upstream_url": "https://github.com/marccamb/tikz-microbio", "stars": 0,
        "entry": "example.tex", "cls_file": "tikz_drawings.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["TikZ", "微生物", "生物学", "实验器具", "CC0-1.0", "矢量图"],
        "highlights_zh": [
            "填补生命科学/湿实验矢量图空白，CC0-1.0 协议可自由商用与修改",
            "12 个参数化 TikZ 宏，一键控制缩放比例、配色与锚点节点名",
            "可轻松嵌入学术海报、方法流程图与组会 Beamer 幻灯片",
            "pdfLaTeX 极速编译（rc=0，1 页，30.0 KB，2.1s），已修复 \\nowater 标签笔误"
        ],
        "highlights_en": [
            "Fills the biology and wet-lab vector icon gap under public-domain CC0-1.0",
            "12 parameterized macros controlling scale, color, and TikZ node anchors",
            "Drops cleanly into scientific posters, flowcharts, and Beamer slides",
            "Fast pdfLaTeX build (rc=0, 1 page, 30.0 KB) with fixed \\nowater caption"
        ],
        "options_table": [
            ("\\bacteria{s}{c}{n}", "菌群图标", "-", "参数依次为缩放、颜色与节点名"),
            ("\\bactpattern{s}{c}{n}{p}", "纹理细菌", "-", "第 4 参数传入 TikZ patterns 名称"),
            ("\\eppendorf / \\petri / \\tube", "实验器具", "-", "纯矢量离心管、培养皿与试管")
        ],
        "ai_tips_zh": [
            "使用前需加载 TikZ 扩展库：arrows、patterns、decoration.pathmorphing 与 calc。",
            "日志中可能提示 nullfont 缺 ';' 符号，属宏内部多余分号，不影响 PDF 渲染视觉。"
        ],
        "troubleshooting_zh": [
            "通过 \\input{tikz_drawings.tex} 即可在任意 TikZ 环境中复用，无需安装额外字体。"
        ],
    },
    {
        "id": "posters/msp-poster",
        "category": "posters", "slug": "msp-poster",
        "name_zh": "MSP 多主题无校徽学术海报宏包",
        "name_en": "MSP Multi-Theme Academic Poster Package",
        "tagline_zh": "LPPL-1.3c 支持 10 套内置配色的极简分栏学术海报包（零真实校徽）",
        "tagline_en": "LPPL-1.3c flexible academic poster package with 10 switchable color themes (logo-free)",
        "description_zh": "简洁易用的 LaTeX 学术海报宏包（m2ci-msp/msp-poster-package，LPPL-1.3c 协议）。内置 themes/ 目录下 10 套独立配色主题文件，支持灵活定宽/填充卡片网格（\\posterblockWFill）、多机构作者排版与底部通用徽标占位栏（LOGO 1-4），零真实校徽依赖，pdfLaTeX 极速编译零警告。",
        "description_en": "Flexible LaTeX academic poster package (LPPL-1.3c) shipping 10 switchable color themes in themes/. Features easy grid blocks, multi-affiliation headers, and clean LOGO 1-4 placeholder strip with zero institutional logos.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Alexander Hewer", "upstream_url": "https://github.com/m2ci-msp/msp-poster-package", "stars": 0,
        "entry": "poster.tex", "cls_file": "mspposter.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf poster.tex", "manual_cmd": "pdflatex poster.tex && pdflatex poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "多主题", "TikZ", "无校徽", "LPPL-1.3c", "极简"],
        "highlights_zh": [
            "内置 themes/ 10 套开箱即用配色主题，风格切换仅需一行参数",
            "提供灵活块对齐与自动填满剩余宽度的 \\posterblockWFill 机制",
            "零真实校徽文件，底部原生 LOGO 1-4 占位栏便于替换为本组标识",
            "pdfLaTeX 干净编译（rc=0，1 页，134.9 KB，3.2s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Ships 10 standalone theme files in themes/ for instant palette switching",
            "Automatic row-alignment and remaining-width blocks (\\posterblockWFill)",
            "Completely logo-free with clean LOGO 1-4 placeholder strip",
            "Zero-warning fast pdfLaTeX build (rc=0, 1 page, 134.9 KB, 3.2s)"
        ],
        "options_table": [
            ("themes/*.tex", "10 套配色", "default", "覆盖暖橙、青蓝、深红、灰白等多场景"),
            ("\\posterblockWFill", "自适应卡片", "-", "自动填充当前行剩余宽度并换行"),
            ("poster.tex", "内容入口", "-", "可快速替换标题、作者、图表与致谢")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c 协议，请原样保留 mspposter.sty 文件名与原作者版权声明。",
            "未随库保留上游大体积预览 jpg，渲染截图均来自本地干净编译 PDF。"
        ],
        "troubleshooting_zh": [
            "编译零警告，如需使用中文内容可切换为 XeLaTeX 并引入 ctex 宏包。"
        ],
    },
    {
        "id": "papers/scipaper",
        "category": "papers", "slug": "scipaper",
        "name_zh": "SciPaper 现代双栏科研期刊论文类",
        "name_en": "SciPaper Modern Two-Column Journal Article Class",
        "tagline_zh": "MIT 极简现代化学/材料/物理通信双栏类，含行号、ORCID 与跨栏图表",
        "tagline_en": "MIT clean two-column scientific communication class with line numbers & ORCID",
        "description_zh": "面向物理、化学与材料等实验学科的现代双栏期刊论文类（pauliacomi/scipaper-latex-class，MIT 协议）。提供 COMMUNICATION 类型胶囊标签、共一脚注、ORCID 徽标、双侧页边审稿行号、跨双栏高清图表与统一 DOI 页脚，内置 example-image 零外部图片依赖。",
        "description_en": "Modern two-column scientific journal class (MIT) inspired by clean chemistry/physics communication layouts. Features article-type badge, equal-contribution notes, ORCID links, dual-margin line numbers, full-width floats, and DOI footer using example-image placeholders.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Paul Iacomi", "upstream_url": "https://github.com/pauliacomi/scipaper-latex-class", "stars": 0,
        "entry": "example.tex", "cls_file": "pi-article.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && bibtex example && pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["期刊论文", "双栏", "行号", "ORCID", "物理化学", "MIT"],
        "highlights_zh": [
            "现代期刊 Communication 视觉风格，醒目胶囊分类条与无衬线标题",
            "原生支持双侧外边距连续行号、共同第一作者与 ORCID 图标",
            "使用 LaTeX 内置 example-image 占位图，零第三方图片版权负担",
            "pdfLaTeX 干净编译（rc=0，3 页，191.1 KB），0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Crisp modern communication badge, bold sans-serif title, and compact abstract",
            "Built-in outer-margin line numbers, equal-contribution marks, and ORCID badges",
            "Zero external raster assets; relies on standard example-image placeholders",
            "Clean pdfLaTeX build (rc=0, 3 pages, 191.1 KB) with zero overfulls or undef refs"
        ],
        "options_table": [
            ("pi-article.cls", "主期刊类", "-", "定义双栏、页眉页脚、行号与摘要样式"),
            ("pi-bib.bst", "参考文献样式", "-", "配合 natbib 输出紧凑上标数字引用"),
            ("pi-preamble.tex", "宏包配置", "-", "集中管理常用物理化学符号与扩展包")
        ],
        "ai_tips_zh": [
            "将示例 example.tex 中的占位邮箱 mail@someinstitute.com 替换为正式通讯作者邮箱。",
            "如需插入自定义图文摘要，替换 figs/tocfig.pdf 并按需取消注释即可。"
        ],
        "troubleshooting_zh": [
            "日志中出现 3 条无害缺字提示（来自示例符号占位字体回退），不影响正文可读性与排版。"
        ],
    },
    {
        "id": "homework-exams/math-solution-manual",
        "category": "homework-exams", "slug": "math-solution-manual",
        "name_zh": "数学课程习题解答册单文件模板",
        "name_en": "Math Course Solution Manual Single-File Template",
        "tagline_zh": "MIT 蓝白卡片风格分步解答册，含定理/观察/提示框与跨章引用（13 页）",
        "tagline_en": "MIT blue-card math solution manual with observations, proofs, and chapters (13 pp)",
        "description_zh": "专为高校数学课程助教、自学整理与习题册编写设计的单文件模板（NISCHALPI/math_solution_manual_template，MIT 协议）。使用清新的蓝白 tcolorbox 卡片构建封面信息栏、关键观察框、技巧提示框与分步证明环境，零外部依赖文件，pdfLaTeX 一键编译零警告。",
        "description_en": "Clean single-file math solution manual template (MIT) styled with blue-and-white tcolorbox cards for cover metadata, key observations, hints, and step-by-step proofs. Zero external assets or build scripts; clean zero-warning pdfLaTeX compile.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "NISCHALPI", "upstream_url": "https://github.com/NISCHALPI/math_solution_manual_template", "stars": 0,
        "entry": "Solution_Manual_Template.tex", "cls_file": "report (single-file)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf Solution_Manual_Template.tex", "manual_cmd": "pdflatex Solution_Manual_Template.tex && pdflatex Solution_Manual_Template.tex",
        "compile_status": "verified",
        "tags": ["习题解答", "数学", "tcolorbox", "单文件", "MIT", "零警告"],
        "highlights_zh": [
            "单文件零依赖架构，复制即写，极适合助教发放课程习题解答",
            "内置蓝白主题封面卡片、关键观察框、易错点提示与完整证明环境",
            "自带章节结构、目录、符号表与跨章引用规范示范（13 页）",
            "pdfLaTeX 干净编译（rc=0，13 页，309.4 KB，8.9s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Single-file zero-dependency design ideal for TAs and self-study solution guides",
            "Blue-and-white tcolorbox cover metadata, key observations, hints, and proofs",
            "Complete 13-page showcase with TOC, chapter layout, and cross-references",
            "Zero-warning clean pdfLaTeX build (rc=0, 13 pages, 309.4 KB)"
        ],
        "options_table": [
            ("tcolorbox 环境", "彩色卡片", "-", "统一包裹题目、解答、观察与提示"),
            ("your.email@example.com", "作者占位", "-", "示例内已为中性占位符，直接替换")
        ],
        "ai_tips_zh": [
            "单文件模板非常适合由 AI Agent 批量填入习题与分步推导过程。",
            "如需编译中文解答册，建议切换为 XeLaTeX 并加载 ctex 宏包。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，如页数增多请运行两次 pdflatex 以刷新目录页码。"
        ],
    },
    {
        "id": "homework-exams/mathexam",
        "category": "homework-exams", "slug": "mathexam",
        "name_zh": "mathexam 简洁数学考试卷宏包",
        "name_en": "mathexam Clean Math Examination Package",
        "tagline_zh": "LPPL-1.3c 经典微积分/线代闭卷试卷宏包，内置作答留白与考场说明框",
        "tagline_en": "LPPL-1.3c classic math exam package with clean instructions box and answer spaces",
        "description_zh": "轻量经典的数学课程考试卷宏包（lahvak/mathexam，LPPL-1.3c 协议）。提供标准考场说明框、姓名栏、分值标注、大题/小题自动编号、等距作答留白与“Page X of Y”防漏页页眉，零外部依赖，适合快速编排打印清晰的黑白闭卷考试卷。",
        "description_en": "Lightweight classic math exam package (LPPL-1.3c) providing instructions boxes, name line, numbered problems/subparts, clean answer spaces, and Page X of Y headers. Prints crisply in grayscale.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Joe Hlavacek", "upstream_url": "https://github.com/lahvak/mathexam", "stars": 0,
        "entry": "sample.tex", "cls_file": "mathexam.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf sample.tex", "manual_cmd": "pdflatex sample.tex && pdflatex sample.tex",
        "compile_status": "verified",
        "tags": ["试卷", "数学", "闭卷考试", "打印友好", "LPPL-1.3c", "极简"],
        "highlights_zh": [
            "高对比纯黑白试卷版式，复印与双面灰度打印极其清晰",
            "内置考场须知框、姓名行、自动题号与防漏页“Page X of Y”页眉",
            "提供微积分极限、分解与积分求导等典型题型与 Answer 下划线示范",
            "pdfLaTeX 极速编译（rc=0，3 页，103.8 KB，1.8s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "High-contrast monochrome layout engineered for sharp photocopying and printing",
            "Built-in instructions box, name line, auto-numbering, and Page X of Y headers",
            "Sample includes calculus limit, composition, and derivative problems",
            "Zero-warning instant pdfLaTeX build (rc=0, 3 pages, 103.8 KB, 1.8s)"
        ],
        "options_table": [
            ("\\ExamClass / \\ExamName", "课程与考试名", "-", "自动填充首页与后续页眉"),
            ("\\ExamInstrBox{...}", "考场说明框", "-", "生成双线边框考试纪律与时长提示"),
            ("\\answerline / \\addpoints", "作答与分值", "-", "控制空白解答行与题目配分")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c 协议，请原样保留 mathexam.sty 与版权声明。",
            "如需学生/教师双版答案开关，可配合条件宏或参见同类别 written-exam 模板。"
        ],
        "troubleshooting_zh": [
            "确保运行两次 pdfLaTeX 以正确计算总页数（lastpage）。"
        ],
    },
    {
        "id": "homework-exams/written-exam",
        "category": "homework-exams", "slug": "written-exam",
        "name_zh": "written-exam 学生/教师双版书面试卷宏包",
        "name_en": "written-exam Dual Student/Solution Exam Package",
        "tagline_zh": "MIT 哥本哈根大学风格试卷包，一键切换学生卷与彩色参考答案卷",
        "tagline_en": "MIT University of Copenhagen-style exam package with solution toggle",
        "description_zh": "丹麦哥本哈根大学计算机系 Michael Kirkedal Thomsen 开发的实用书面考试宏包（kirkedal/written-exam，MIT 协议）。支持行内作答留白、判断题表（tfquestion）、选择题（mcquestion）、大题耗时/权重标题，并通过 \\usepackage[solution]{written-exam} 一键生成教师参考答案版（彩色高亮答案）。",
        "description_en": "Practical written-exam package from DIKU (MIT) supporting inline answer spaces, true/false tables, multiple-choice grids, question weight headers, and single-option toggling between student papers and colored solution keys (\\usepackage[solution]{written-exam}).",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Michael Kirkedal Thomsen", "upstream_url": "https://github.com/kirkedal/written-exam", "stars": 0,
        "entry": "example/master.tex", "cls_file": "written-exam.sty", "work_dir": "example",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf master.tex", "manual_cmd": "pdflatex master.tex && pdflatex master.tex",
        "compile_status": "verified",
        "tags": ["试卷", "双版切换", "参考答案", "选择题", "MIT", "丹麦"],
        "highlights_zh": [
            "原生支持学生试卷与教师参考答案双版一键切换（solution 选项）",
            "内置判断题表（tfquestion）、多选题（mcquestion）与行内作答框",
            "含完整 11 页计算机系统重考示例，涵盖多子题分值与时间建议",
            "pdfLaTeX 干净编译（rc=0，11 页，161.1 KB，5.1s），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Native student vs. teacher solution-key toggle via package option [solution]",
            "Includes tfquestion tables, mcquestion grids, and inline answer boxes",
            "Complete 11-page Computer Systems exam example with weights and time hints",
            "Clean pdfLaTeX build (rc=0, 11 pages, 161.1 KB, 5.1s)"
        ],
        "options_table": [
            ("solution", "答案显示开关", "关闭(学生卷)", "启用后自动以彩色输出全部参考答案"),
            ("\\questionhead{名}{权重}", "大题标题", "-", "显示题名及建议用时/分数权重"),
            ("tfquestion / mcquestion", "客观题环境", "-", "快速生成判断表格与选择题选项")
        ],
        "ai_tips_zh": [
            "工作目录为 example/，主文件通过 ../written-exam.sty 引用根目录宏包。",
            "实际使用时请将 example/formalia.tex 中的课程名与日期替换为当前学期信息。"
        ],
        "troubleshooting_zh": [
            "若直接在上层目录编译 master.tex 会提示找不到 ../written-exam.sty，请先 cd example。"
        ],
    },
    {
        "id": "books/zhbook",
        "category": "books", "slug": "zhbook",
        "name_zh": "zhbook 简洁中文学术书籍模板",
        "name_en": "zhbook Minimalist Chinese Academic Book Template",
        "tagline_zh": "MIT 清爽中文教材与专著文档类，含定理/例题/证明/三线表与双摘要（27 页）",
        "tagline_en": "MIT clean Chinese textbook/monograph class with theorems, examples, and tables (27 pp)",
        "description_zh": "面向中文学术著作、教材讲义与长篇技术手册的简洁 LaTeX 书籍模板（andy123t/zhbook，MIT 协议）。使用 XeLaTeX 编译，结构完整包含封面、中英文摘要、符号表、前言、5 章示范正文、附录、参考文献（含 thuthesis 样式）与后记，演示定理/推论/证明/注/例与三线表排版。本仓库已排除 Windows 批处理脚本与预编译 PDF，并移除非 ASCII 文件名说明文本。",
        "description_en": "Minimalist Chinese academic book and textbook template (MIT) compiled with XeLaTeX. Covers title page, bilingual abstracts, notation list, preface, 5 sample chapters, appendix, bibliography (with thuthesis styles), and epilogue, with theorem/proof/example and booktabs layouts. Excluded batch scripts, prebuilt PDF, and non-ASCII helper filename.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "andy123t", "upstream_url": "https://github.com/andy123t/zhbook", "stars": 0,
        "entry": "main.tex", "cls_file": "zhbook.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["中文书籍", "教材", "XeLaTeX", "定理环境", "三线表", "MIT"],
        "highlights_zh": [
            "补强中文清爽学术书类选择，章节、页眉与数学字体比例协调",
            "自带定理、引理、推论、证明、注与例等全套中文数学环境",
            "模块化管理 part/ 各章节与 figures/ 矢量插图（EPS）",
            "XeLaTeX 干净编译（rc=0，27 页，301.1 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Clean Chinese monograph layout with balanced headings, headers, and math",
            "Built-in theorem, lemma, corollary, proof, remark, and example environments",
            "Modular part/ chapter layout with vector EPS sample figures",
            "Zero-warning clean XeLaTeX build (rc=0, 27 pages, 301.1 KB)"
        ],
        "options_table": [
            ("zhbook.cls", "核心书类", "-", "管理字体、封面、章节标题与数学环境"),
            ("part/chap01-05.tex", "分章源文件", "-", "按章解耦正文内容便于协作撰写"),
            ("thuthesis-*.bst", "文献样式", "-", "支持数字与作者-年份两种引用风格")
        ],
        "ai_tips_zh": [
            "需在 XeLaTeX 环境下编译，如系统缺少特定英文字体可于 main.tex 切换为 TeX Gyre Termes 等开源字体。",
            "如需生成书末索引，请在编译流程中执行 makeindex。"
        ],
        "troubleshooting_zh": [
            "不要运行上游附带的 .bat/.sh 脚本（本仓库已排除），直接使用 latexmk -norc -no-shell-escape -xelatex main.tex。"
        ],
    },
    {
        "id": "thesis/infufrgs",
        "category": "thesis", "slug": "infufrgs",
        "name_zh": "巴西南里奥格兰德联邦大学计算机学院学位论文类",
        "name_en": "UFRGS Institute of Informatics Thesis Class (Brazil, ABNT2)",
        "tagline_zh": "LPPL-1.3c+ 巴西高校经典 ABNT2 标准学位论文类（无校徽纯文本版）",
        "tagline_en": "LPPL-1.3c+ Brazilian ABNT2-compliant thesis class from UFRGS INF (logo-free)",
        "description_zh": "巴西南里奥格兰德联邦大学（UFRGS）信息学院长期维护的经典学位论文文档类（schnorr/infufrgs，LPPL-1.3c+ 协议）。遵循巴西国家技术标准 ABNT 规范，内置完整封面、图书馆在版编目页（CIP）、目录、图表清单、参考文献与附录格式，支持英语与葡萄牙语切换。本仓库仅收录学位论文核心类与示例，已排除 slides/ 目录下含校徽的幻灯片及部署脚本。",
        "description_en": "Long-maintained Brazilian thesis class (LPPL-1.3c+) from the Institute of Informatics at UFRGS, compliant with ABNT standards. Includes cover, CIP cataloging card, TOC, lists of figures/tables, references, and annex support in English or Portuguese. Excluded slides/ logos and site scripts.",
        "lang": "en/pt", "engine": "pdfLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "Lucas Mello Schnorr et al.", "upstream_url": "https://github.com/schnorr/infufrgs", "stars": 0,
        "entry": "infufrgs-example.tex", "cls_file": "infufrgs.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf infufrgs-example.tex", "manual_cmd": "pdflatex infufrgs-example.tex && bibtex infufrgs-example && pdflatex infufrgs-example.tex && pdflatex infufrgs-example.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "巴西", "ABNT2", "葡萄牙语", "LPPL-1.3c+", "拉美"],
        "highlights_zh": [
            "填补南美/巴西葡萄牙语 ABNT 标准学位论文空白，长期持续维护",
            "内置规范的图书馆 CIP 在版编目页、审批页、中英/葡英摘要与附录",
            "零真实校徽文件，开箱可干净编译（pdfLaTeX，16 页，125.5 KB）",
            "0 缺字、0 溢出、0 未解引用，标准 ABNT 引用格式开箱可用"
        ],
        "highlights_en": [
            "Fills the Brazilian/Portuguese ABNT thesis gap with a mature maintained class",
            "Includes standard CIP cataloging page, approval page, TOC, and annex layout",
            "Zero institutional logos bundled; clean pdfLaTeX build (16 pages, 125.5 KB)",
            "Zero missing glyphs, zero overfull hboxes, zero undefined references"
        ],
        "options_table": [
            ("english", "语言选项", "葡语(默认)", "添加 english 选项切换为全英文章节标题"),
            ("msc / phd / tcc", "学位类型", "msc", "支持硕士、博士与本科毕业论文封面"),
            ("infufrgs-example.bib", "ABNT 文献库", "-", "配合 abntex2cite 自动排版规范引用")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c+ 协议，请原样保留 infufrgs.cls 文件名与版权说明。",
            "示例默认开启 english 选项；撰写葡语论文时移除该选项即可。"
        ],
        "troubleshooting_zh": [
            "在只读 TEXMFVAR 沙箱中若触发字体生成权限错误，请指定可写 TEXMFVAR 与 VARTEXFONTS。"
        ],
    },
    {
        "id": "slides/concrete-beamer",
        "category": "slides", "slug": "concrete-beamer",
        "name_zh": "Concrete 数学家命名 7 套几何 Beamer 主题集",
        "name_en": "Concrete Collection of 7 Geometric Beamer Themes",
        "tagline_zh": "LPPL-1.3c tabularray 作者出品的 7 套极简纯矢量 Beamer 主题（零位图零校徽）",
        "tagline_en": "LPPL-1.3c collection of 7 vector geometric Beamer themes by Jianrui Lyu",
        "description_zh": "由知名 LaTeX 宏包 tabularray 作者 Jianrui Lyu（lvjr）打造的 Concrete Beamer 主题合集（lvjr/concrete，LPPL-1.3c 协议）。包含 7 套风格迥异、以数学家命名的纯 TikZ 主题：cBernoulli、cDirichlet、cFermat、cGauss、cLagrange、cMobius 与 cRiemann，每套均附 45 页完整功能演示源文件，零图片零校徽。",
        "description_en": "Collection of 7 distinct pure-TikZ geometric Beamer themes by Jianrui Lyu (tabularray author) under LPPL-1.3c: cBernoulli, cDirichlet, cFermat, cGauss, cLagrange, cMobius, and cRiemann. Each ships a 45-page demo deck with zero raster images or logos.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Jianrui Lyu", "upstream_url": "https://github.com/lvjr/concrete", "stars": 0,
        "entry": "cbernoulli/demo-cbernoulli.tex", "cls_file": "cbernoulli/beamerthemecbernoulli.sty", "work_dir": "cbernoulli",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf demo-cbernoulli.tex", "manual_cmd": "pdflatex demo-cbernoulli.tex && pdflatex demo-cbernoulli.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "合集", "TikZ", "几何", "LPPL-1.3c", "零校徽"],
        "highlights_zh": [
            "一次收录 7 套辨识度极高的数学家命名纯矢量 Beamer 主题",
            "零位图零外部依赖，适合会议学术报告、教学课件与快速换肤",
            "cBernoulli 45 页完整演示 pdfLaTeX 干净编译（rc=0，151.7 KB，0 警告）",
            "cRiemann 等多套子主题亦验证通过（rc=0，45 页，112.0 KB）"
        ],
        "highlights_en": [
            "7 visually distinct pure-TikZ Beamer themes in one lightweight repository",
            "Zero external raster assets or institutional logos",
            "cBernoulli 45-page demo builds cleanly with zero warnings (rc=0, 151.7 KB)",
            "cRiemann subtheme independently verified (rc=0, 45 pages, 112.0 KB)"
        ],
        "options_table": [
            ("cbernoulli/", "青绿几何景深风", "示例入口", "零警告 45 页完整演示"),
            ("criemann/", "蓝紫六边形风", "-", "醒目会议主题排版"),
            ("cdirichlet/ .. cmobius/", "其余 5 套子主题", "-", "进入对应子目录即可独立编译")
        ],
        "ai_tips_zh": [
            "进入任意子目录（如 cbernoulli/ 或 criemann/）即可独立编译对应演示稿。",
            "遵守 LPPL-1.3c 协议，请原样保留各 .sty 文件名与原作者版权声明。"
        ],
        "troubleshooting_zh": [
            "cRiemann 子主题示例页含若干无害 Overfull hbox 提示，不影响幻灯片投影视觉。"
        ],
    },
    {
        "id": "slides/westlake-beamer",
        "category": "slides", "slug": "westlake-beamer",
        "name_zh": "西湖大学 TUG 波纹蓝 Beamer 主题（无校徽版）",
        "name_en": "Westlake University TUG Beamer Theme (Logo-Free)",
        "tagline_zh": "LPPL-1.3c+ 清爽西湖蓝底部波纹与顶部进度条 Beamer 主题（XeLaTeX）",
        "tagline_en": "LPPL-1.3c+ clean blue wave-footer Beamer theme with progress header (XeLaTeX)",
        "description_zh": "西湖大学 TeX 用户组（Westlake-TUG）维护的开源 Beamer 主题（Westlake-TUG/beamertheme-westlake，LPPL-1.3c+ 协议）。采用标志性深浅蓝双波纹页脚与顶部百分比进度条导航，内置清晰的徽标与背景配置接口。本仓库已通过 pdftex -no-shell-escape 从 .dtx/.ins 安全解包 beamerthemewestlake.sty，去除未随库分发的校徽文件名占位并脱敏邮箱。",
        "description_en": "Beamer theme maintained by Westlake University TUG (LPPL-1.3c+), featuring blue layered wave footers and percentage progress bars in the header. Unpacked cleanly via pdftex -no-shell-escape with logo filenames stripped and email sanitized.",
        "lang": "en/zh", "engine": "XeLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "Mingyu Xia (Westlake-TUG)", "upstream_url": "https://github.com/Westlake-TUG/beamertheme-westlake", "stars": 0,
        "entry": "beamertheme-westlake-demo.tex", "cls_file": "beamerthemewestlake.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex beamertheme-westlake-demo.tex", "manual_cmd": "xelatex beamertheme-westlake-demo.tex && xelatex beamertheme-westlake-demo.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "西湖大学", "中国高校", "进度条", "XeLaTeX", "LPPL-1.3c+"],
        "highlights_zh": [
            "清爽现代的西湖蓝波纹封面与顶部实时百分比进度条导航",
            "零真实校徽文件，提供 logobg / lbadge / rbadge 灵活配置接口",
            "由官方 .dtx/.ins 安全解包，保留完整 LPPL-1.3c+ 版权头",
            "XeLaTeX 干净编译通过（rc=0，6 页，52.4 KB，9.0s），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Distinctive layered blue wave footer and live percentage progress header",
            "Zero bundled logos; exposes clean logobg / lbadge / rbadge options",
            "Safely unpacked from upstream .dtx/.ins preserving LPPL-1.3c+ notice",
            "Clean XeLaTeX build (rc=0, 6 pages, 52.4 KB) with zero missing glyphs or undef refs"
        ],
        "options_table": [
            ("logobg / lbadge / rbadge", "徽标文件路径", "空", "默认留空，按需填入本地授权徽标"),
            ("mainbg / basebg", "背景插图", "空", "可配置封面与正文淡水印背景")
        ],
        "ai_tips_zh": [
            "如需插入学校或课题组徽标，请确认授权后通过 \\usetheme[lbadge=your-logo.pdf]{westlake} 配置。",
            "示例已将演示邮箱脱敏为 speaker@university.example。"
        ],
        "troubleshooting_zh": [
            "请勿直接运行上游未审查的 build.lua 或 scripts/ 脚本，直接用 XeLaTeX 编译即可。"
        ],
    },
    {
        "id": "slides/sustech-slides",
        "category": "slides", "slug": "sustech-slides",
        "name_zh": "南科大风格双语组会与论文汇报 Beamer（无校徽版）",
        "name_en": "SUSTech-Style Bilingual Research Group Beamer (Logo-Free)",
        "tagline_zh": "Apache-2.0 石板蓝圆角标题+暖橙强调色中文科研组会/论文分享模板（25 页）",
        "tagline_en": "Apache-2.0 slate-blue and amber bilingual Chinese research group slides (25 pp)",
        "description_zh": "高颜值的中文双语科研组会与论文分享 Beamer 模板（yhbcode000/sustech-slides-template，Apache-2.0 协议）。采用沉稳石板蓝圆角标题卡与暖橙色强调条，内置完整的 25 页结构化演示（研究背景、动机、方法、实验、消融、结论与致谢）。本仓库已移除 sustech_logo.png、image.png、预编译 PDF 与 latexmkrc，并在主题内将 \\setlogo 改为默认留空且带 \\IfFileExists 保护。",
        "description_en": "Refined bilingual Chinese research-group and paper-reading Beamer template (Apache-2.0). Pairs slate-blue rounded title cards with crisp amber accents across a complete 25-page narrative structure. Removed university logo, preview PNG, prebuilt PDF, and latexmkrc; guarded \\setlogo with \\IfFileExists defaulting to empty.",
        "lang": "zh/en", "engine": "XeLaTeX", "license": "Apache-2.0", "origin": "github",
        "author": "yhbcode000", "upstream_url": "https://github.com/yhbcode000/sustech-slides-template", "stars": 0,
        "entry": "main_template.tex", "cls_file": "sustech-theme/beamerthemesustech.sty", "work_dir": ".",
        "compile_cmd": "TEXINPUTS=.:./sustech-theme//: latexmk -norc -no-shell-escape -xelatex main_template.tex", "manual_cmd": "TEXINPUTS=.:./sustech-theme//: xelatex main_template.tex && TEXINPUTS=.:./sustech-theme//: xelatex main_template.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "组会汇报", "中英双语", "XeLaTeX", "Apache-2.0", "无校徽"],
        "highlights_zh": [
            "专为中文论文分享与物理/AI 组会打磨，25 页骨架开箱即用",
            "石板蓝 + 暖橙配色克制高级，双语主副标题与领域标签层次分明",
            "已安全移除校徽并加入 \\IfFileExists 容错，零警告零溢出",
            "XeLaTeX 干净编译（rc=0，25 页，127.6 KB，9.3s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Purpose-built 25-page narrative deck for bilingual AI/physics lab seminars",
            "Calm slate-blue cards paired with warm amber accents and domain tags",
            "Logo safely stripped with \\IfFileExists guard; zero warnings or overfulls",
            "Zero-warning clean XeLaTeX build (rc=0, 25 pages, 127.6 KB, 9.3s)"
        ],
        "options_table": [
            ("\\setlogo{file}", "封面徽标", "空", "默认留空；填入本地授权图自动显示"),
            ("\\fitfigure{file}", "自适应插图", "-", "自动按画幅限制缩放插入实验图")
        ],
        "ai_tips_zh": [
            "编译时务必附加 TEXINPUTS=.:./sustech-theme//: 以加载子目录中的主题样式。",
            "将 main_template.tex 中尖括号占位符替换为实际论文标题、作者、会议与图表即可出稿。"
        ],
        "troubleshooting_zh": [
            "本仓库未随附上游 latexmkrc 与 sustech_logo.png，请勿依赖上游构建脚本。"
        ],
    },
    {
        "id": "diagrams/chemplants-tub",
        "category": "diagrams", "slug": "chemplants-tub",
        "name_zh": "chemplants-tub 化工与热力学工艺流程图包",
        "name_en": "chemplants-tub Chemical & Thermodynamics P&ID Diagrams",
        "tagline_zh": "LPPL-1.3c+ 柏林工大化工/能源工程纯 TikZ 工艺流程包（卡诺电池/热泵/PVC）",
        "tagline_en": "LPPL-1.3c+ TU Berlin TikZ package for chemical and energy-system P&ID flowsheets",
        "description_zh": "柏林工业大学（TU Berlin）能源工程团队扩展的 chemplants-tub 纯 TikZ 工艺流程图宏包（berlin-hofmann/chemplants-tub，LPPL-1.3c+ 协议，衍生自 chemplants）。内置压缩机、膨胀机、换热器、储热罐、阀门与管网流向等大量工业组件，本仓库精选收录 4 个已验证代表流程图：卡诺电池（HP+TES+ORC）、PVC 生产、热泵火用分析与区域供热系统。",
        "description_en": "Pure-TikZ chemical and thermodynamics P&ID flowsheet package extended at TU Berlin (LPPL-1.3c+, derived from chemplants). Provides compressors, expanders, heat exchangers, thermal storage tanks, valves, and colored streams. Includes 4 verified flagship diagrams: Carnot battery, PVC production, heat-pump exergy, and district heating.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "TU Berlin / Hofmann Lab (chemplants derivative)", "upstream_url": "https://github.com/berlin-hofmann/chemplants-tub", "stars": 0,
        "entry": "carnot-battery-complete.tex", "cls_file": "chemplants-tub.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf carnot-battery-complete.tex", "manual_cmd": "pdflatex carnot-battery-complete.tex",
        "compile_status": "verified",
        "tags": ["TikZ", "化工", "热力学", "流程图", "能源工程", "LPPL-1.3c+"],
        "highlights_zh": [
            "填补化工、能源与热力学 P&ID 系统流程矢量绘图空白",
            "精选 4 套完整工程示例（卡诺电池、PVC、热泵火用、区域供热）全部 rc=0",
            "附带完整 extensions/ 扩展组件库，彩色物流箭头与图例规范清晰",
            "pdfLaTeX 秒级独立编译（2.0–2.9s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Fills the chemical engineering and thermodynamics P&ID diagram gap",
            "4 curated engineering flowsheets verified independently (rc=0, 2.0-2.9s each)",
            "Includes full extensions/ component library with crisp stream arrows and legends",
            "Zero warnings, zero missing glyphs, pure vector TikZ output"
        ],
        "options_table": [
            ("carnot-battery-complete.tex", "卡诺电池系统", "默认示例", "HP + TES + ORC 耦合完整流程"),
            ("example-01-pvc-production.tex", "PVC 化工流程", "-", "典型反应与分离单元操作"),
            ("example-04-heat-pump-exergy-analysis.tex", "热泵火用分析", "-", "制冷剂与冷热源双回路"),
            ("district-heating.tex", "区域供热管网", "-", "集中供热站与管网耦合")
        ],
        "ai_tips_zh": [
            "编译时需保持 extensions/ 目录与 chemplants-tub.sty 同级。",
            "在论文中直接 \\input 或 \\includegraphics 引入生成的单页矢量 PDF 即可。"
        ],
        "troubleshooting_zh": [
            "注意上游包文件已命名为 chemplants-tub.sty（遵循 LPPL 衍生命名规范）。"
        ],
    },
    {
        "id": "papers/adonis",
        "category": "papers", "slug": "adonis",
        "name_zh": "Adonis 杂志级极简衬线学术文章类",
        "name_en": "Adonis Editorial Serif Academic Article Class",
        "tagline_zh": "MIT 极优雅单栏/双栏现代期刊衬线排版类，含斜体摘要与底部机构栏",
        "tagline_en": "MIT editorial-grade serif article class with italic abstract and footer metadata",
        "description_zh": "马耳他开发者 Nicholas Mamo 设计的优雅学术文章文档类（NicholasMamo/adonis-template，MIT 协议）。以“简洁、可读、美观”为原则，搭配醒目衬线标题、优雅斜体摘要、小大写节标题与首页底端机构/通讯邮箱/版本元数据栏，提供 quickstart.tex 最小起步例与 6 页说明示例 docs.tex（已脱敏邮箱并排除screenshots/大文件）。",
        "description_en": "Elegant editorial-grade academic article class by Nicholas Mamo (MIT). Combines refined serif titles, italic abstracts, small-caps section headers, and a grounded affiliation/correspondence/version footer. Ships quickstart.tex and 6-page docs.tex (author email sanitized; screenshots/ omitted).",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Nicholas Mamo", "upstream_url": "https://github.com/NicholasMamo/adonis-template", "stars": 0,
        "entry": "docs.tex", "cls_file": "adonis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf docs.tex", "manual_cmd": "pdflatex docs.tex && pdflatex docs.tex",
        "compile_status": "verified",
        "tags": ["学术文章", "极简", "衬线", "杂志风", "MIT", "双栏可选"],
        "highlights_zh": [
            "人文社科与技术长文皆宜的杂志级极简排版审美",
            "自带 quickstart.tex 极简起步文件，1 分钟即可开写",
            "支持单栏与双栏自由切换，首页底部信息栏精致克制",
            "pdfLaTeX 干净编译（rc=0，6 页，251.4 KB，4.0s），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Magazine-grade editorial aesthetic suited for preprints and essays",
            "Includes minimal quickstart.tex alongside 6-page docs.tex guide",
            "Supports clean 1- or 2-column layouts with grounded metadata footer",
            "Clean pdfLaTeX build (rc=0, 6 pages, 251.4 KB, 4.0s)"
        ],
        "options_table": [
            ("adonis.cls", "核心文档类", "-", "基于 article，集中定制字体、摘要与页脚"),
            ("quickstart.tex", "最小起步例", "-", "适合新文章快速套用"),
            ("docs.tex", "说明与演示", "示例入口", "6 页完整排印样例与用法说明")
        ],
        "ai_tips_zh": [
            "替换 docs.tex 中占位通讯邮箱 author@university.example 为真实联系邮箱。",
            "如需中文长文排版，建议改用 XeLaTeX 并引入 ctex 宏包。"
        ],
        "troubleshooting_zh": [
            "示例仅产生 1 条无害 Overfull hbox 提示，正文阅读与打印清晰无碍。"
        ],
    },
    {
        "id": "homework-exams/epsrc-grant",
        "category": "homework-exams", "slug": "epsrc-grant",
        "name_zh": "英国 EPSRC 科研基金申报书模板",
        "name_en": "UK EPSRC Research Grant Proposal Template",
        "tagline_zh": "MIT 英国工程与自然科学研究委员会基金类，内置高亮批注、TODO 与双文献库",
        "tagline_en": "MIT UK EPSRC grant proposal class with highlight/todo notes and dual bibliographies",
        "description_zh": "面向英国工程与自然科学研究委员会（EPSRC）基金申报的简洁 LaTeX 文档类（DilhanM/epsrc_latex，MIT 协议）。支持高亮批注（\\hl）、橙色侧边待办（\\todo）、自动待办清单（listoftodos）及双独立参考文献分组（\\citeA 与 \\citeB）。本仓库已将 placeholder_image.pdf 移入 figures/ 以适配 Git 追踪，零改动 .gitignore。",
        "description_en": "Clean UK EPSRC research grant proposal class (MIT) featuring inline highlights (\\hl), margin todos (\\todo), automatic todo listing, and dual bibliographies (\\citeA / \\citeB). Relocated placeholder_image.pdf to figures/ for clean Git tracking.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "DilhanM", "upstream_url": "https://github.com/DilhanM/epsrc_latex", "stars": 0,
        "entry": "epsrc.tex", "cls_file": "epsrc.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf epsrc.tex", "manual_cmd": "pdflatex epsrc.tex && bibtex epsrc && pdflatex epsrc.tex && pdflatex epsrc.tex",
        "compile_status": "verified",
        "tags": ["基金申请", "EPSRC", "英国", "双文献库", "TODO", "MIT"],
        "highlights_zh": [
            "补齐欧洲/英国科研基金申报模板（与美式 NIH R01 互补）",
            "内置 \\citeA / \\citeB 双文献分组与草稿期高亮/侧边待办清单",
            "无真实机构徽标，默认采用清晰页眉标题与草稿日期页脚",
            "pdfLaTeX 干净编译（rc=0，6 页，304.1 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Adds UK/European grant proposal coverage alongside NIH R01",
            "Built-in dual bibliographies (\\citeA / \\citeB) and drafting todo/highlight tools",
            "Logo-free layout with crisp running headers and draft-date footer",
            "Zero-warning clean pdfLaTeX build (rc=0, 6 pages, 304.1 KB)"
        ],
        "options_table": [
            ("\\citeA / \\citeB", "双文献引用", "-", "分别归入首页与文末两份参考文献表"),
            ("\\hl / \\todo", "审校辅助宏", "-", "高亮正文并生成橙色侧边待办清单")
        ],
        "ai_tips_zh": [
            "定稿提交前请移除全部 \\todo / \\hl 批注并对照最新 EPSRC / UKRI 篇幅指南。",
            "如需插入申报图表，将文件放入 figures/ 目录并用 \\includegraphics 引用。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，多遍运行 pdfLaTeX 与 bibtex 后双文献表自动就位。"
        ],
    },
    {
        "id": "resumes/altacv",
        "category": "resumes", "slug": "altacv",
        "name_zh": "AltaCV 双栏现代学术与求职简历类",
        "name_en": "AltaCV Modern Two-Column CV/Resume Class",
        "tagline_zh": "LPPL-1.3+ 社区高星经典双栏简历类，含技能标签、语言点阵与时间饼图",
        "tagline_en": "LPPL-1.3+ flagship 2-column CV class with skill chips, rating dots, and chart",
        "description_zh": "由马来西亚学者 LianTze Lim 长期维护的 LaTeX 生态旗舰双栏简历文档类（liantze/AltaCV，LPPL-1.3+ 协议）。支持自定义主题强调色、FontAwesome 图标联系栏、经验与项目卡片、技能标签云、语言熟练度圆点、TikZ 时间分配饼图及分类型论文清单。本仓库已移除上游名人头像与 Nice Things 第三方图标 PNG，并将示例邮箱脱敏为占位符。",
        "description_en": "Popular two-column modern CV class maintained by LianTze Lim (LPPL-1.3+). Features customizable accent colors, FontAwesome contact bar, skill chips, language rating dots, TikZ pie chart, and categorized publication lists. Removed upstream celebrity photos and third-party PNG icons; sanitized example emails.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3+", "origin": "github",
        "author": "LianTze Lim", "upstream_url": "https://github.com/liantze/AltaCV", "stars": 0,
        "entry": "sample.tex", "cls_file": "altacv.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf sample.tex", "manual_cmd": "pdflatex sample.tex && biber sample && pdflatex sample.tex && pdflatex sample.tex",
        "compile_status": "verified",
        "tags": ["简历", "双栏", "FontAwesome", "现代", "LPPL-1.3+", "经典"],
        "highlights_zh": [
            "GitHub 万星级现代双栏 CV 标杆，视觉层次鲜明且信息密度极高",
            "内置 \\cvskill 评分圆点、\\cvtag 技能标签、\\wheelchart 环形图与双栏排版",
            "完全移除名人照片与外部位图依赖，纯 FontAwesome 矢量图标渲染",
            "pdfLaTeX 干净编译（rc=0，2 页，199.3 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Widely adopted modern 2-column CV benchmark with crisp hierarchy",
            "Built-in \\cvskill dots, \\cvtag chips, \\wheelchart diagram, and pub lists",
            "Clean vector FontAwesome icons; celebrity photos and PNGs removed",
            "Clean pdfLaTeX build (rc=0, 2 pages, 199.3 KB) with zero missing glyphs"
        ],
        "options_table": [
            ("altacv.cls", "核心文档类", "-", "集中管理双栏间距、图标、配色与字体"),
            ("normalphoto / ragged2e", "类选项", "-", "控制圆形/方形头像与文字对齐"),
            ("pubs-num.cfg / authoryear", "文献配置", "-", "配合 biber 自动分类输出期刊/会议论文")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3+ 协议，请原样保留 altacv.cls 文件名与版权说明。",
            "如需添加个人证件照，自行准备授权照片后取消 \\photoR 注释即可。"
        ],
        "troubleshooting_zh": [
            "在只读 TEXMFVAR 沙箱中若触发字体缓存提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。"
        ],
    },
    {
        "id": "thesis/jaist-thesis",
        "category": "thesis", "slug": "jaist-thesis",
        "name_zh": "日本北陆先端科学技术大学院大学学位论文模板",
        "name_en": "JAIST Master's/Doctoral Thesis Template (Japan)",
        "tagline_zh": "MIT 日本国立先端研英文版学位论文类，模块化结构且零校徽（XeLaTeX）",
        "tagline_en": "MIT clean English thesis class for JAIST (XeLaTeX, modular, logo-free)",
        "description_zh": "面向日本北陆先端科学技术大学院大学（JAIST）的开源学位论文模板英文版（xuing/jaist-thesis-latex，MIT 协议）。清晰分离封面、摘要、目录、图表清单、缩略语表、章节、致谢与附录，并附纯 TikZ architecture.tex 示例图，零真实校徽、零警告零溢出。",
        "description_en": "Open-source English thesis template for Japan Advanced Institute of Science and Technology (MIT). Modular structure covering cover, abstract, TOC, lists of figures/tables/abbreviations, chapters, acknowledgments, appendix, and pure-TikZ architecture.tex. Zero logos or warnings.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "xuing", "upstream_url": "https://github.com/xuing/jaist-thesis-latex", "stars": 0,
        "entry": "main.tex", "cls_file": "jaist-thesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "日本", "JAIST", "XeLaTeX", "MIT", "模块化"],
        "highlights_zh": [
            "补强日本国立研究型大学院全英文学位论文模板空白",
            "结构完整：封面、摘要、目录、图表/缩略语清单、5 章正文与附录",
            "零真实校徽文件，含纯 TikZ 架构图源码便于按课题改造",
            "XeLaTeX 干净编译（rc=0，19 页，84.4 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Covers Japanese national research institute English thesis formatting",
            "Full scaffold: cover, abstract, TOC, abbreviations, 5 chapters, appendix",
            "Logo-free with pure-TikZ architecture.tex ready for customization",
            "Zero-warning clean XeLaTeX build (rc=0, 19 pages, 84.4 KB)"
        ],
        "options_table": [
            ("jaist-thesis.cls", "核心论文类", "-", "管理封面、页边距、标题层级与页眉页脚"),
            ("chapters/*.tex", "分章正文", "-", "按章解耦内容便于团队与 AI 协作")
        ],
        "ai_tips_zh": [
            "已排除上游 Makefile 与 latexmkrc，直接使用 latexmk -norc -no-shell-escape -xelatex main.tex 即可。",
            "如需日文版论文，可参考上游仓库 japanese/ 子目录。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，直接输出标准学术排版 PDF。"
        ],
    },
    {
        "id": "thesis/hosei-thesis",
        "category": "thesis", "slug": "hosei-thesis",
        "name_zh": "日本法政大学理工学研究科双语修士论文模板",
        "name_en": "Hosei University Bilingual Thesis Template (LuaLaTeX)",
        "tagline_zh": "MIT 日英双语封面（含振假名）与写作指引框修士论文模板（LuaLaTeX + upBibTeX）",
        "tagline_en": "MIT bilingual thesis class with furigana cover and chapter guidance boxes",
        "description_zh": "日本法政大学理工学研究科硕士论文开源模板（zi-ang-liu/hosei-thesis-template 英文版，MIT 协议）。使用 LuaLaTeX + upBibTeX 规范处理日英混排与文献，封面支持姓名振假名（Furigana）与日英双标题，每章内置淡蓝色 Writing guidance 写作提示框与矢量实验结果曲线，零真实校徽、零警告零溢出。",
        "description_en": "Open-source bilingual master's thesis template for Hosei University (MIT, en/ edition). Built for LuaLaTeX + upBibTeX with Japanese furigana cover typography, bilingual title, blue writing-guidance boxes inside chapters, and vector result plots. Zero logos or warnings.",
        "lang": "en/ja", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Zi-Ang Liu", "upstream_url": "https://github.com/zi-ang-liu/hosei-thesis-template", "stars": 0,
        "entry": "main.tex", "cls_file": "hosei-thesis.cls", "work_dir": ".",
        "compile_cmd": "lualatex -no-shell-escape main.tex && upbibtex main && lualatex -no-shell-escape main.tex && lualatex -no-shell-escape main.tex", "manual_cmd": "lualatex main.tex && upbibtex main && lualatex main.tex && lualatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "日本", "LuaLaTeX", "upbibtex", "双语", "MIT"],
        "highlights_zh": [
            "精致日英双语封面，原生支持作者姓名片假名振假名排印",
            "每章内置蓝色 Writing guidance 学术写作指导框（提交前一键移除）",
            "含矢量实验曲线（figures/results-*.pdf）与完整 6 章+附录结构",
            "LuaLaTeX + upBibTeX 干净编译（rc=0，23 页，269.0 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Refined bilingual cover supporting Japanese furigana ruby text",
            "Built-in blue Writing guidance callouts across every chapter",
            "Complete 6-chapter scaffold with vector result figures",
            "Zero-warning clean LuaLaTeX + upBibTeX build (rc=0, 23 pages, 269.0 KB)"
        ],
        "options_table": [
            ("hosei-thesis.cls", "核心论文类", "-", "管理双语封面、振假名与写作提示框"),
            ("upbibtex", "文献引擎", "必选", "确保日英混排参考文献 junsrt 正确排序")
        ],
        "ai_tips_zh": [
            "不要用默认 bibtex 替代 upbibtex，否则会出现文献未解析问题。",
            "提交终稿前按指引关闭各章节中的 Writing guidance 蓝色提示框。"
        ],
        "troubleshooting_zh": [
            "只读缓存沙箱运行 LuaLaTeX 时，请将 TEXMFVAR、TEXMFCACHE 与 XDG_CACHE_HOME 指向可写目录。"
        ],
    },
    {
        "id": "homework-exams/msca-grant",
        "category": "homework-exams", "slug": "msca-grant",
        "name_zh": "欧盟 Horizon MSCA 博士后基金申请书模板",
        "name_en": "EU Horizon MSCA Postdoctoral Fellowship Template",
        "tagline_zh": "CC0-1.0 欧盟玛丽居里博士后基金 Part B-1 标准章节骨架（零警告）",
        "tagline_en": "CC0-1.0 EU Horizon MSCA-PF Part B-1 proposal scaffold (zero warnings)",
        "description_zh": "面向申请欧盟地平线计划玛丽居里博士后基金（HORIZON-MSCA-2025/2026-PF-01）的极简 LaTeX 申请书模板（dglez91/MSCA-LaTex-template，CC0-1.0 协议）。严格对齐官方 Part B-1 结构（1. Excellence、2. Impact、3. Implementation）及页眉/页码规范，与美式 NIH R01 及英国 EPSRC 共同补齐欧美主流科研基金版图。",
        "description_en": "Clean EU Horizon MSCA Postdoctoral Fellowship Part B-1 proposal scaffold (CC0-1.0). Follows official V5.0 section structure (Excellence, Impact, Implementation) with compliant headers and page numbering, complementing NIH R01 and UK EPSRC templates.",
        "lang": "en", "engine": "pdfLaTeX", "license": "CC0-1.0", "origin": "github",
        "author": "dglez91", "upstream_url": "https://github.com/dglez91/MSCA-LaTex-template", "stars": 0,
        "entry": "example.tex", "cls_file": "msca-pf.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["基金申请", "欧盟", "MSCA", "博士后", "CC0-1.0", "零警告"],
        "highlights_zh": [
            "补齐欧盟 Horizon 科研基金申报模板（与美英基金互补）",
            "精准映射官方 Part B-1 全套三级评估小节与页眉页脚格式",
            "仅 msca-pf.cls 与 example.tex 两文件，CC0-1.0 零限制自由改编",
            "pdfLaTeX 干净编译（rc=0，4 页，80.2 KB，4.0s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Completes US/UK/EU grant coverage with Horizon MSCA-PF Part B-1",
            "Matches official evaluation criteria headings and Part B pagination",
            "Tiny 2-file CC0-1.0 codebase with zero licensing friction",
            "Zero-warning clean pdfLaTeX build (rc=0, 4 pages, 80.2 KB, 4.0s)"
        ],
        "options_table": [
            ("msca-pf.cls", "基金文档类", "-", "配置 EU 申报页眉、页码与紧凑标题"),
            ("example.tex", "正文骨架", "-", "含 Excellence / Impact / Implementation 全节")
        ],
        "ai_tips_zh": [
            "申报前请对照当年最新 EU Funding & Tenders 官方指南核对 Part B-1 页数上限（通常 10 页）。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，直接输出标准欧盟基金排版 PDF。"
        ],
    },
    {
        "id": "homework-exams/nstc-proposal",
        "category": "homework-exams", "slug": "nstc-proposal",
        "name_zh": "台湾国科会（NSTC）研究计画与报告模板",
        "name_en": "Taiwan NSTC Grant Proposal & Report Classes",
        "tagline_zh": "LPPL-1.3c+ 繁体中文表 CM03 / CM302 / 结案报告三合一文档类（XeLaTeX）",
        "tagline_en": "LPPL-1.3c+ Traditional Chinese Taiwan NSTC CM03/CM302/report classes (XeLaTeX)",
        "description_zh": "专为台湾地区国家科学及技术委员会（国科会 NSTC）专题研究计画设计的繁体中文文档类套件（L-TChen/nstc-proposal，LPPL-1.3c+ 协议）。通过 pdftex -no-shell-escape 从官方 .dtx/.ins 安全解包生成 nstc-cm03.cls（计画书）、nstc-cm302.cls 与 nstc-report.cls（成果报告），原生支持中英文撰写并准确呈现表 CM03 页脚与页数。",
        "description_en": "Traditional Chinese LaTeX document classes for Taiwan NSTC grant proposals and final reports (LPPL-1.3c+). Safely unpacked via pdftex -no-shell-escape into nstc-cm03.cls, nstc-cm302.cls, and nstc-report.cls with official CM03 footer formatting.",
        "lang": "zh-TW/en", "engine": "XeLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "L-TChen", "upstream_url": "https://github.com/L-TChen/nstc-proposal", "stars": 0,
        "entry": "example/proposal.tex", "cls_file": "nstc-cm03.cls", "work_dir": "example",
        "compile_cmd": "TEXINPUTS=.:..//: latexmk -norc -no-shell-escape -xelatex proposal.tex", "manual_cmd": "TEXINPUTS=.:..//: xelatex proposal.tex && TEXINPUTS=.:..//: xelatex proposal.tex",
        "compile_status": "verified",
        "tags": ["基金申请", "台湾", "繁体中文", "NSTC", "XeLaTeX", "LPPL-1.3c+"],
        "highlights_zh": [
            "填补台湾地区繁体中文科研基金申报表（表 CM03）模板空白",
            "一次性提供 CM03 计画书、CM302 与结案报告三个独立 .cls 文档类",
            "自动生成“表 CM03”与“共 X 页 第 Y 页”标准申报页脚",
            "XeLaTeX 干净编译（rc=0，1 页，86.9 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Fills the Traditional Chinese Taiwan NSTC CM03 proposal gap",
            "Provides 3 classes: nstc-cm03.cls, nstc-cm302.cls, and nstc-report.cls",
            "Automatically formats official CM03 running footer and page counters",
            "Clean XeLaTeX build (rc=0, 1 page, 86.9 KB)"
        ],
        "options_table": [
            ("nstc-cm03.cls", "表 CM03 计画书", "示例入口", "研究背景、方法与预期成果结构"),
            ("nstc-cm302.cls", "表 CM302 类", "-", "配套申报附件表格格式"),
            ("nstc-report.cls", "成果报告类", "-", "配合 example/report.tex 使用")
        ],
        "ai_tips_zh": [
            "请先进入 example/ 子目录并设置 TEXINPUTS=.:..//: 让 XeLaTeX 找到上层 .cls 文件。",
            "如缺少特定繁体中文字体，请在导言区切换为 Noto Serif CJK TC 或系统可用开源明体。"
        ],
        "troubleshooting_zh": [
            "遵守 LPPL-1.3c+ 协议，请原样保留各 .cls 文件名与版权说明。"
        ],
    },
    {
        "id": "papers/cs-techrep",
        "category": "papers", "slug": "cs-techrep",
        "name_zh": "cs-techrep 计算机科学 IMRaD 技术报告类",
        "name_en": "cs-techrep Computer Science Technical Report Class (CTAN)",
        "tagline_zh": "LPPL-1.3c 德国 CTAN 收录计算机学院技术报告与实验规范文档类（IEEE 风格）",
        "tagline_en": "LPPL-1.3c CTAN CS technical report class in clean IEEE-style IMRaD layout",
        "description_zh": "收录于 CTAN 的德国安贝格-魏登应用技术大学计算机学院技术报告文档类（cyberlytics/cs-techrep，LPPL-1.3c 协议）。沿袭清爽 IEEE 双栏技术排版，内置摘要/关键词/结论写作指引图标与底部 CC-BY-4.0 版权署名栏，支持 IMRaD、双盲审稿与实验室设计文档等多种场景。本仓库精选收录 pdftex-bibtex IMRaD 干净示例。",
        "description_en": "CTAN-listed Computer Science technical report class (LPPL-1.3c) styled after IEEE two-column IMRaD reports with built-in writing guidance markers and CC-BY-4.0 attribution footer. Ships the clean pdftex-bibtex IMRaD example.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Christoph P. Neumann", "upstream_url": "https://github.com/cyberlytics/cs-techrep", "stars": 0,
        "entry": "cs-techrep-example-imrad-pdftex-bibtex.tex", "cls_file": "cs-techrep.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf cs-techrep-example-imrad-pdftex-bibtex.tex", "manual_cmd": "pdflatex cs-techrep-example-imrad-pdftex-bibtex.tex && bibtex cs-techrep-example-imrad-pdftex-bibtex && pdflatex cs-techrep-example-imrad-pdftex-bibtex",
        "compile_status": "verified",
        "tags": ["技术报告", "计算机", "IMRaD", "CTAN", "IEEE风", "LPPL-1.3c"],
        "highlights_zh": [
            "CTAN 正式收录，专为院系技术报告、白皮书与实验规范设计",
            "内置醒目的摘要/引言/结论写作建议标注符号，新手友好",
            "原生附带规范的底部 CC-BY-4.0 许可声明与推荐引用文本栏",
            "pdfLaTeX 干净编译（rc=0，2 页，147.3 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "CTAN-listed class tailored for CS technical reports and lab whitepapers",
            "Built-in inline IMRaD writing guidance markers for students",
            "Formatted CC-BY-4.0 license and suggested citation footer",
            "Zero-warning clean pdfLaTeX build (rc=0, 2 pages, 147.3 KB)"
        ],
        "options_table": [
            ("cs-techrep.cls", "核心报告类", "-", "基于 IEEEtran 定制技术报告编号与页脚"),
            ("cpn_*.bib / embedded.bib", "示例文献库", "-", "配合 bibtex 完整演示引用格式")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c 协议，请原样保留 cs-techrep.cls 文件名与版权说明。",
            "示例内联系邮箱已为中性占位符 anonymous@example.com。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，适合院系或课题组快速发布带编号的技术报告。"
        ],
    },
    {
        "id": "papers/lapreprint",
        "category": "papers", "slug": "lapreprint",
        "name_zh": "LaPreprint 现代预印本论文类（bioRxiv / eLife 风）",
        "name_en": "LaPreprint Modern Scientific Preprint Class",
        "tagline_zh": "MIT 极高颜值边栏元数据+审稿行号现代预印本模板（零警告）",
        "tagline_en": "MIT eLife/bioRxiv-inspired preprint class with sidebar metadata & line numbers",
        "description_zh": "面向生命科学、认知科学与交叉学科的高颜值现代预印本模板（LaPreprint/LaPreprint，MIT 协议）。借鉴 eLife / bioRxiv 排版风格，左侧边栏集中呈现通讯作者、共一说明、数据可用性、基金资助与利益冲突声明，正文配备连续行号与跨栏图表环境。本仓库已将上游 1.35 MB 照片替换为 LaTeX 内置 example-image-a 占位图。",
        "description_en": "Modern open-science preprint class (MIT) inspired by eLife and bioRxiv. Places correspondence, equal-contribution notes, data availability, funding, and competing interests in a clean left sidebar alongside line-numbered body prose and full-width floats. Replaced bulky upstream JPEG with example-image-a.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Mikkel Roald-Arboel", "upstream_url": "https://github.com/LaPreprint/LaPreprint", "stars": 0,
        "entry": "main.tex", "cls_file": "lapreprint.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["预印本", "bioRxiv", "eLife", "边栏", "行号", "MIT"],
        "highlights_zh": [
            "极具现代开放科学辨识度的左侧边栏元数据设计（基金/数据/利益冲突）",
            "内置连续行号、全宽浮动体 \\begin{fullwidth} 与特色框 Box 环境",
            "支持一键切换 bioRxiv / medRxiv / arXiv 等预印本页脚标识",
            "pdfLaTeX 干净编译（rc=0，9 页，206.0 KB），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Distinctive open-science sidebar for funding, data availability, and COI",
            "Built-in line numbers, \\begin{fullwidth} floats, and shaded feature boxes",
            "Switchable preprint footer branding (bioRxiv, medRxiv, etc.)",
            "Zero-warning clean pdfLaTeX build (rc=0, 9 pages, 206.0 KB)"
        ],
        "options_table": [
            ("lapreprint.cls", "核心预印本类", "-", "集中管理边栏元数据、主题色与字体"),
            ("src/chapters/*.tex", "分节正文", "-", "按 IMRaD 结构组织章节"),
            ("src/tables/*.tex", "三线表文件", "-", "独立存放实验表格")
        ],
        "ai_tips_zh": [
            "替换 \\includegraphics{example-image-a} 为你的授权高清实验图即可。",
            "在只读 TEXMFVAR 沙箱中若触发字体生成提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，适合快速产出符合开放科学规范的预印本 PDF。"
        ],
    },
    {
        "id": "papers/jphilart",
        "category": "papers", "slug": "jphilart",
        "name_zh": "Journal of Philosophy 人文哲学期刊论文类",
        "name_en": "Journal of Philosophy Article Class (CTAN / VTeX)",
        "tagline_zh": "LPPL-1.3c 经典 Baskerville 衬线与首字下沉人文学科期刊类（零图片）",
        "tagline_en": "LPPL-1.3c classic Baskerville humanities journal class with drop caps",
        "description_zh": "由 VTeX 维护并收录于 CTAN 的哲学与人文学科期刊文档类（vtex-soft/texsupport.jphilart，LPPL-1.3c 协议）。使用优雅的 NewBaskerville/Baskerville 衬线字体、经典首字下沉（lettrine）、精致脚注与罗马数字节标题，零外部图片零徽标，pdfLaTeX 极速编译。",
        "description_en": "Humanities and philosophy journal class maintained by VTeX on CTAN (LPPL-1.3c). Features refined Baskerville serif typography, classic lettrine drop caps, crisp footnotes, and Roman-numeral sectioning with zero external images.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "VTeX Lithuania", "upstream_url": "https://github.com/vtex-soft/texsupport.jphilart", "stars": 0,
        "entry": "sample.tex", "cls_file": "jphilart.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf sample.tex", "manual_cmd": "pdflatex sample.tex && bibtex sample && pdflatex sample.tex && pdflatex sample.tex",
        "compile_status": "verified",
        "tags": ["人文社科", "哲学", "期刊论文", "Baskerville", "首字下沉", "LPPL-1.3c"],
        "highlights_zh": [
            "填补哲学与人文社科经典期刊排版空白，与理工科双栏形成鲜明互补",
            "自动加载 Baskerville 衬线、首字下沉 lettrine 与典雅脚注样式",
            "零外部位图依赖，同时提供完整 sample.tex 与精简 template.tex",
            "pdfLaTeX 极速编译（rc=0，4 页，195.8 KB，3.4s），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Covers classic humanities/philosophy journal typography",
            "Automatic Baskerville serif, drop caps (lettrine), and scholarly footnotes",
            "Zero image dependencies; includes both sample.tex and minimal template.tex",
            "Fast clean pdfLaTeX build (rc=0, 4 pages, 195.8 KB, 3.4s)"
        ],
        "options_table": [
            ("jphilart.cls", "核心期刊类", "-", "内置 amsmath、lettrine、baskerville 等配置"),
            ("jphil.bst", "哲学文献样式", "-", "配合 bibtex 生成人文规范引用"),
            ("template.tex", "精简起步文件", "-", "快速创建新论文草稿")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c 协议，请原样保留 jphilart.cls 与 jphil.bst 文件名。",
            "示例仅产生 2 条无害 Overfull hbox，不影响正文印刷与阅读。"
        ],
        "troubleshooting_zh": [
            "无需额外安装商业字体，TeX Live 2025 自带回退字体可自动完成排印。"
        ],
    },
    {
        "id": "notes/latex-year",
        "category": "notes", "slug": "latex-year",
        "name_zh": "Year-at-a-Glance 年度日历与重要节点规划图",
        "name_en": "Year-at-a-Glance Annual Calendar & Milestones Planner",
        "tagline_zh": "BlueOak-1.0.0 极简一页全年日历规划工具（彩色事件徽标与时间表）",
        "tagline_en": "BlueOak-1.0.0 clean single-page annual calendar with color-coded milestones",
        "description_zh": "极具实用价值的跨学科效率工具模板（lukehsiao/latex-year，BlueOak-1.0.0 协议）。单文件零外部图片即可生成高颜值单页 A4/Letter 全年日历总览，左侧按月排列全部星期与彩色圆点事件标记，右侧汇总重要截止日期与分类图例，适合课题组年度计划、课程安排与个人时间管理。",
        "description_en": "Practical single-file annual calendar planner (BlueOak-1.0.0) rendering a crisp year-at-a-glance schedule with color-coded milestone dots, categorized date list, legend, and clean footer. Ideal for lab roadmaps, academic years, and personal planning.",
        "lang": "en", "engine": "pdfLaTeX", "license": "BlueOak-1.0.0", "origin": "github",
        "author": "Luke Hsiao", "upstream_url": "https://github.com/lukehsiao/latex-year", "stars": 0,
        "entry": "year.tex", "cls_file": "article (single-file)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf year.tex", "manual_cmd": "pdflatex year.tex",
        "compile_status": "verified",
        "tags": ["日历", "年度规划", "效率工具", "单文件", "BlueOak-1.0.0", "零警告"],
        "highlights_zh": [
            "拓宽实用跨学科排版工具场景（全年日程海报/学术年度一览表）",
            "彩色圆点自动关联左侧月份日期网格与右侧重要节点列表",
            "纯单文件 year.tex，零外部图片、零徽标、零个人隐私数据",
            "pdfLaTeX 干净编译（rc=0，1 页，90.5 KB，6.8s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Adds a practical academic/lab annual calendar planner tool to the hub",
            "Color-coded milestone dots tie calendar grid dates to summary list",
            "Single-file year.tex with zero images, logos, or personal data",
            "Zero-warning clean pdfLaTeX build (rc=0, 1 page, 90.5 KB)"
        ],
        "options_table": [
            ("year.tex", "单文件配置", "默认入口", "直接修改年份、事件列表与分类色"),
            ("www.example.com", "页脚网址占位", "-", "替换为实验室或课程日历链接")
        ],
        "ai_tips_zh": [
            "修改顶部年份与事件列表时，确保日期与实际星期对齐即可一键导出印刷级日历。",
            "如需中文月份与标题，请切换为 XeLaTeX 并引入 ctex 宏包。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，适合打印张贴于工位或实验室公告栏。"
        ],
    },
    {
        "id": "books/sleek-template",
        "category": "books", "slug": "sleek-template",
        "name_zh": "Sleek 现代模块化教材与报告套件（Libertine 风）",
        "name_en": "Sleek Modular Academic Book & Report Template",
        "tagline_zh": "MIT 比利时列日风格四件套宏包（title/theorems/listings/sleek，15 页）",
        "tagline_en": "MIT clean 4-package academic template with Libertine, theorems, and listings",
        "description_zh": "比利时列日学者 Francois Rozet 设计的极简模块化文档套件（francois-rozet/sleek-template，MIT 协议）。将排版拆分为 sleek.sty、sleek-title.sty、sleek-theorems.sty 与 sleek-listings.sty 四个清晰宏包，搭配 Linux Libertine 衬线字体、双线精致封面、彩色定理/问题框与语法高亮代码清单。本仓库已移除校徽并将封面占位图替换为 example-image。",
        "description_en": "Clean modular academic book/report suite (MIT) splitting styling across sleek.sty, sleek-title.sty, sleek-theorems.sty, and sleek-listings.sty. Features Linux Libertine typography, ruled title cover, theorem/question boxes, and syntax-highlighted code listings. Logo replaced with example-image.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Francois Rozet", "upstream_url": "https://github.com/francois-rozet/sleek-template", "stars": 0,
        "entry": "main.tex", "cls_file": "packages/sleek.sty", "work_dir": ".",
        "compile_cmd": "TEXINPUTS=.:./packages//: latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "TEXINPUTS=.:./packages//: pdflatex main.tex && biber main && TEXINPUTS=.:./packages//: pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["书籍", "讲义", "Libertine", "定理环境", "代码高亮", "MIT"],
        "highlights_zh": [
            "模块化四宏包设计，可按需单独抽取定理框或代码高亮包复用",
            "经典 Linux Libertine 字体搭配清爽双线封面与附录参考表",
            "零真实校徽文件，开箱展示数学公式、定理、问题与代码清单",
            "pdfLaTeX 干净编译（rc=0，15 页，555.5 KB），0 未解引用"
        ],
        "highlights_en": [
            "Cleanly modularized into 4 reusable .sty packages (title/theorems/listings)",
            "Refined Linux Libertine typography with ruled cover and appendix tables",
            "Logo-free showcase covering math, theorems, exercises, and code",
            "Clean pdfLaTeX build (rc=0, 15 pages, 555.5 KB, 0 undef refs)"
        ],
        "options_table": [
            ("header / french", "sleek 选项", "-", "开启章节页眉或切换法语排版习惯"),
            ("packages/sleek-theorems.sty", "定理模块", "-", "独立提供定理、定义、引理与问题框"),
            ("packages/sleek-listings.sty", "代码模块", "-", "内置清爽配色与语言高亮样式")
        ],
        "ai_tips_zh": [
            "编译时务必附加 TEXINPUTS=.:./packages//: 以找到 packages/ 下的宏包。",
            "如需插入机构校徽，将授权图片放入项目后在 main.tex 中重新配置 \\logo{}。"
        ],
        "troubleshooting_zh": [
            "日志中会出现 3 条 libertinust1-mathbb 字体回退提示，不影响正文公式与阅读。"
        ],
    },
    {
        "id": "thesis/se2thesis",
        "category": "thesis", "slug": "se2thesis",
        "name_zh": "德国帕绍大学 SE2 学位论文类（含 AI 声明表）",
        "name_en": "University of Passau SE2 Thesis Class (w/ AI Tools Table)",
        "tagline_zh": "LPPL-1.3c 德国计算机学位论文类，原生内置 AI 辅助工具使用声明页",
        "tagline_en": "LPPL-1.3c German CS thesis class featuring a modern AI-tools declaration table",
        "description_zh": "德国帕绍大学软件工程实验室（SE2）维护的现代学位论文文档类（se2p/se2thesis，LPPL-1.3c 协议）。除标准德英双语摘要、学术诚信声明与参考文献外，独具特色地内置了“Use of AI-Based Tools”声明表，契合当下高校毕业论文规范。本仓库已通过 pdftex -no-shell-escape 安全解包全部 .cls/.sty，默认关闭 minted（免 shell-escape）并留空校徽。",
        "description_en": "Modern German CS thesis class from the SE2 lab at University of Passau (LPPL-1.3c). Alongside bilingual EN/DE abstracts and declarations, it includes a contemporary 'Use of AI-Based Tools' disclosure table. Safely unpacked from .dtx/.ins with minted=false and empty logofile.",
        "lang": "en/de", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Stephan Lukasczyk (SE2 Passau)", "upstream_url": "https://github.com/se2p/se2thesis", "stars": 0,
        "entry": "se2thesis-master-thesis-example.tex", "cls_file": "se2thesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf se2thesis-master-thesis-example.tex", "manual_cmd": "pdflatex se2thesis-master-thesis-example.tex && biber se2thesis-master-thesis-example && pdflatex se2thesis-master-thesis-example",
        "compile_status": "verified",
        "tags": ["学位论文", "德国", "AI声明", "双语摘要", "LPPL-1.3c", "无校徽"],
        "highlights_zh": [
            "紧跟现代学术规范，原生内置 AI 辅助工具使用情况披露声明表",
            "安全解包 se2thesis.cls / se2colors.sty / se2fonts.sty / se2packages.sty",
            "默认关闭 minted 免 shell-escape，零校徽文件，可直接安全复编",
            "pdfLaTeX 干净编译（rc=0，17 页，506.8 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Includes a modern 'Use of AI-Based Tools' academic disclosure table",
            "Cleanly unpacked 4-file LPPL class/style bundle",
            "Safe minted=false default (zero shell-escape) and empty logofile",
            "Clean pdfLaTeX build (rc=0, 17 pages, 506.8 KB) with zero missing glyphs"
        ],
        "options_table": [
            ("minted=false", "代码高亮开关", "false", "保持关闭以兼容 -no-shell-escape"),
            ("logofile={}", "封面徽标", "空", "默认留空，按需填入本地授权徽标")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c 协议，请原样保留四个 .cls/.sty 文件名与版权声明。",
            "实际论文写作时建议保留并如实填写第 15 页的 AI 辅助工具使用声明表。"
        ],
        "troubleshooting_zh": [
            "不要运行上游 build.lua，直接使用 latexmk -norc -no-shell-escape -pdf 即可。"
        ],
    },
    {
        "id": "posters/xebaposter",
        "category": "posters", "slug": "xebaposter",
        "name_zh": "XeBaposter 多语言学术海报类（支持波斯/RTL/XeLaTeX）",
        "name_en": "XeBaposter Multilingual Poster Class (XeLaTeX / RTL)",
        "tagline_zh": "LPPL-1.3c 经典 baposter 的 XeLaTeX 升级版，兼容多语言与从右到左排版",
        "tagline_en": "LPPL-1.3c XeLaTeX-native baposter fork with multilingual and RTL support",
        "description_zh": "伊朗学者 Javad Razavian 维护的经典 baposter 海报类 XeLaTeX 移植版（javadr/xebaposter，LPPL-1.3c 协议）。原生支持 XeLaTeX、阿拉伯语/波斯语等从右到左（RTL）排版及中文扩展，三栏高密度布局包含方法流程图、公式、散点曲线、ROC 曲线与参考文献。本仓库已移除校徽图片并脱敏示例邮箱，保留全部科研示例矢量图。",
        "description_en": "XeLaTeX-native fork of the classic baposter academic poster class (LPPL-1.3c), enabling modern Unicode fonts and RTL scripts (Persian/Arabic). Full 3-column medical-imaging example featuring flowchart, equations, eigenvalue plots, ROC curve, and references. Logos removed and emails sanitized.",
        "lang": "en/fa", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Javad Razavian (derived from baposter)", "upstream_url": "https://github.com/javadr/xebaposter", "stars": 0,
        "entry": "poster.tex", "cls_file": "xebaposter.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex poster.tex", "manual_cmd": "xelatex poster.tex && xelatex poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "伊朗", "XeLaTeX", "多语言", "RTL", "LPPL-1.3c"],
        "highlights_zh": [
            "填补中东/波斯语及 RTL 多语言学术海报空白（baposter 的现代 XeLaTeX 版）",
            "高信息密度三栏排版，内置流程图、公式推导、多子图与参考文献栏",
            "已移除机构校徽并脱敏邮箱，保留 100% 干净科研配图",
            "XeLaTeX 干净编译（rc=0，1 页，250.0 KB，8.5s），0 未解引用"
        ],
        "highlights_en": [
            "Adds Middle-East/RTL-capable XeLaTeX baposter coverage to the hub",
            "Dense 3-column layout with flowchart, equations, curves, and bibliography",
            "Logos removed and author emails sanitized cleanly",
            "Clean XeLaTeX build (rc=0, 1 page, 250.0 KB, 8.5s, 0 undef refs)"
        ],
        "options_table": [
            ("xebaposter.cls", "核心海报类", "-", "管理栏数、阴影边框、卡片圆角与配色"),
            ("columns=3", "栏数选项", "3", "支持灵活跨栏 headerbox 排版")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c 协议，请原样保留 xebaposter.cls 文件名与版权说明。",
            "如需中文海报，可引入 xeCJK / ctex 并使用开源 CJK 字体。"
        ],
        "troubleshooting_zh": [
            "日志含少量无害 nullfont 缺字符提示，实际渲染 PDF 清晰完整。"
        ],
    },
    {
        "id": "posters/usp-poster",
        "category": "posters", "slug": "usp-poster",
        "name_zh": "巴西圣保罗大学 CCSL-IME 多栏学术海报模板",
        "name_en": "USP IME/CCSL Multi-Column Academic Poster (Brazil)",
        "tagline_zh": "MIT/CC-BY-4.0/LPPL-1.3c 巴西名校青绿金等高网格 tcolorbox 海报（零校徽）",
        "tagline_en": "Brazilian USP teal-and-gold equal-height tcolorbox poster (logo-free)",
        "description_zh": "来自巴西圣保罗大学数学与统计研究所自由软件能力中心（CCSL-IME/USP）的多栏海报模板（ccsl-usp/modelo-latex，代码 MIT / 示例文本 CC-BY-4.0 / 辅助样式 LPPL-1.3c）。采用醒目的深青绿+暖金色标题与等高四栏网格（\\posterbox），支持葡语与英语双语及非对称参考文献/三线表布局。本仓库已排除 logos/ 校徽目录并提取全部最小编译依赖（含 beamer-ime.*）。",
        "description_en": "Multi-column academic poster from CCSL-IME at the University of Sao Paulo (MIT code, CC-BY-4.0 sample text, LPPL-1.3c helper styles). Pairs deep teal headers with warm gold accent cards, equal-height grids, asymmetric bibliography, and booktabs tables. Logos excluded; all minimal style deps included.",
        "lang": "en/pt", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "CCSL-IME/USP", "upstream_url": "https://github.com/ccsl-usp/modelo-latex", "stars": 0,
        "entry": "poster.tex", "cls_file": "imelooks.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex poster.tex", "manual_cmd": "xelatex poster.tex && biber poster && xelatex poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "巴西", "拉美", "tcolorbox", "XeLaTeX", "MIT"],
        "highlights_zh": [
            "极具设计感的深青绿 + 暖金学术海报配色与等高网格对齐系统",
            "完美兼容葡英双语、非对称 2/3+1/3 参考文献与表格底部栏",
            "零真实校徽文件，已自动提取全部最小运行依赖（含 beamer-ime.*）",
            "XeLaTeX 干净编译（rc=0，1 页，48.1 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Distinctive teal-and-gold palette with equal-height multi-column grid",
            "Bilingual PT/EN showcase with asymmetric bibliography and table strip",
            "Zero bundled logos; exact minimal style deps bundled cleanly",
            "Zero-warning clean XeLaTeX build (rc=0, 1 page, 48.1 KB)"
        ],
        "options_table": [
            ("poster.tex", "内容入口", "-", "直接配置栏数、跨列 span 与配色主题"),
            ("imelooks.sty / imegoodies.sty", "视觉样式", "-", "管理卡片配色、边距与字体风格")
        ],
        "ai_tips_zh": [
            "遵守混合协议：代码部分为 MIT，示例文本为 CC-BY-4.0，evenragged/lstpseudocode 为 LPPL-1.3c。",
            "如需插入机构徽标，自行放入 figures/ 后取消相关占位框注释。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告，使用 biber 处理参考文献。"
        ],
    },
    {
        "id": "posters/smkwlab-poster",
        "category": "posters", "slug": "smkwlab-poster",
        "name_zh": "东京电机大学日文 A0 极简 TikZposter 模板",
        "name_en": "Japanese A0 Minimalist TikZposter Template (LuaLaTeX)",
        "tagline_zh": "MIT 日本研究室单文件天蓝顶栏 A0 竖版学术海报（LuaLaTeX）",
        "tagline_en": "MIT single-file Japanese A0 portrait tikzposter template (LuaLaTeX)",
        "description_zh": "日本东京电机大学 SMKW 研究室开源的极简单文件日文 A0 学术海报模板（smkwlab/poster-template，MIT 协议）。基于 tikzposter 与 LuaLaTeX，采用清爽天蓝色顶部标题横幅与双栏虚线节分隔排版，零外部图片、零校徽、秒级编译，适合日本学会发表与极简中文/日文海报改造。",
        "description_en": "Minimalist single-file Japanese A0 portrait academic poster from SMKW Lab (MIT). Built on tikzposter and LuaLaTeX with a crisp sky-blue title banner and dotted two-column section rules. Zero images or logos; builds in 3 seconds.",
        "lang": "ja", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "smkwlab (Tokyo Denki Univ.)", "upstream_url": "https://github.com/smkwlab/poster-template", "stars": 0,
        "entry": "a0poster.tex", "cls_file": "tikzposter (single-file)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -lualatex a0poster.tex", "manual_cmd": "lualatex a0poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "日本", "日文", "tikzposter", "LuaLaTeX", "MIT"],
        "highlights_zh": [
            "填补日文学会发表用 LuaLaTeX A0 极简海报空白",
            "单文件 a0poster.tex 零外部图片零校徽，极易二次定制与 AI 生成",
            "清爽天蓝顶栏 + 虚线双栏分隔，视觉轻盈打印省墨",
            "LuaLaTeX 极速编译（rc=0，1 页，18.5 KB，2.9s），0 未解引用"
        ],
        "highlights_en": [
            "Fills the Japanese conference A0 LuaLaTeX poster niche",
            "Tiny single-file a0poster.tex with zero images or logos",
            "Airy ink-friendly sky-blue header with dotted section dividers",
            "Fast clean LuaLaTeX build (rc=0, 1 page, 18.5 KB, 2.9s)"
        ],
        "options_table": [
            ("a0poster.tex", "单文件入口", "默认", "配置标题、作者、机构与双栏内容块")
        ],
        "ai_tips_zh": [
            "在只读缓存沙箱运行 LuaLaTeX 时，请指定可写 TEXMFVAR / TEXMFCACHE / XDG_CACHE_HOME。",
            "将示例文本替换为中文并配合 luatexja 即可直接作为中文极简海报使用。"
        ],
        "troubleshooting_zh": [
            "已排除上游 .latexmkrc 与 CI 工作流文件，直接用 LuaLaTeX 编译即可。"
        ],
    },
    {
        "id": "homework-exams/xjtu-course-report",
        "category": "homework-exams", "slug": "xjtu-course-report",
        "name_zh": "简约扁平风中文课程报告模板（西交风格）",
        "name_en": "Minimalist Flat Chinese Course Report Template (XJTU-Style)",
        "tagline_zh": "MIT 极简单文件中文课程报告/实验作业模板（无校徽占位版，XeLaTeX）",
        "tagline_en": "MIT clean single-file flat Chinese course report template (logo-free, XeLaTeX)",
        "description_zh": "面向中国高校本科与研究生课程作业/实验报告的扁平简约单文件模板（lnscq/XJTU-Course-Report-LaTeX-Template，MIT 协议）。采用灰底胶囊副标题、整齐元数据对齐表与现代无装饰正文排版。本仓库已排除校徽图片与截图文件，并将校徽位置替换为简洁占位框。",
        "description_en": "Clean flat single-file Chinese course and lab report template (MIT). Features a pill-styled subtitle badge, neatly aligned metadata table, and uncluttered body typography. University logo and screenshots excluded; replaced with a clean placeholder frame.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "lnscq", "upstream_url": "https://github.com/lnscq/XJTU-Course-Report-LaTeX-Template", "stars": 0,
        "entry": "main.tex", "cls_file": "article (single-file)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["课程报告", "中文", "扁平风", "单文件", "XeLaTeX", "MIT"],
        "highlights_zh": [
            "极简现代扁平封面设计，信息字段齐整清晰且支持任意高校改用",
            "纯单文件 main.tex，零外部图片与校徽负担，4.3s 快速出稿",
            "内含代码、图表与总结章节基础示范，适合课程报告快速起稿",
            "XeLaTeX 干净编译（rc=0，4 页，103.0 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Modern flat cover layout easily adaptable to any Chinese university course",
            "Single-file main.tex with zero external images or logos (4.3s build)",
            "Includes starter sections for body prose, code, figures, and summary",
            "Clean XeLaTeX build (rc=0, 4 pages, 103.0 KB, 0 missing glyphs)"
        ],
        "options_table": [
            ("main.tex", "单文件入口", "默认", "直接编辑封面元数据与正文章节")
        ],
        "ai_tips_zh": [
            "如需插入学校徽标，请确认授权后替换封面占位框 \\fbox{}。"
        ],
        "troubleshooting_zh": [
            "如遇到未安装的 SVG 转换告警可忽略，本仓库未包含 shell-escape 脚本。"
        ],
    },
    {
        "id": "resumes/bilingual-ats-resume",
        "category": "resumes", "slug": "bilingual-ats-resume",
        "name_zh": "中英双语 ATS 友好极简简历模板（含 AI 协作指引）",
        "name_en": "Bilingual CN/EN ATS-Friendly Resume Template",
        "tagline_zh": "MIT 模块化中英双语单页求职简历，内置 AI 岗位定制说明卡（XeLaTeX）",
        "tagline_en": "MIT modular bilingual CN/EN ATS-friendly resume with AI customization notes",
        "description_zh": "专为中英双语求职与 AI Agent 协同改写设计的极简 ATS 友好简历模板（Errno722/latex-resume-template-cn-en，MIT 协议）。清晰拆分 profile / education / projects 等模块并同时提供中文 main.tex 与英文 main-en.tex 双入口，随附 notes/ 目录下的事实卡与岗位适配指引。零真实个人信息、零照片、零警告。",
        "description_en": "Clean modular bilingual CN/EN ATS-friendly resume (MIT) splitting profile, education, and project blocks with parallel main.tex (ZH) and main-en.tex (EN) entries plus AI customization notes. Zero personal data or warnings.",
        "lang": "zh/en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Errno722", "upstream_url": "https://github.com/Errno722/latex-resume-template-cn-en", "stars": 0,
        "entry": "main.tex", "cls_file": "preamble.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex",
        "compile_status": "verified",
        "tags": ["简历", "中英双语", "ATS", "AI友好", "XeLaTeX", "MIT"],
        "highlights_zh": [
            "单页高密度无花哨图标排版，完美通过国内外 ATS 简历解析系统",
            "原生提供中文 main.tex 与英文 main-en.tex 对照结构",
            "内置 notes/ AI 改写事实卡与 JD 匹配补丁规范，人机协作效率极高",
            "XeLaTeX 干净编译（rc=0，1 页，43.0 KB，3.9s），0 缺字 0 溢出 0 未解引用"
        ],
        "highlights_en": [
            "Single-page distraction-free layout optimized for ATS parsing",
            "Parallel Chinese (main.tex) and English (main-en.tex) entry points",
            "Includes notes/ briefs designed for AI-assisted job-description tailoring",
            "Zero-warning clean XeLaTeX build (rc=0, 1 page, 43.0 KB, 3.9s)"
        ],
        "options_table": [
            ("main.tex / main-en.tex", "中英入口", "main.tex", "分别编译中文与英文单页版本"),
            ("profile*.tex / projects/", "模块化内容", "-", "按教育、经历与项目拆分便于版本管理")
        ],
        "ai_tips_zh": [
            "编辑前先阅读 notes/ 下的事实卡说明，避免编造未经证实的 KPI 数字。"
        ],
        "troubleshooting_zh": [
            "已排除上游 Makefile，直接运行 latexmk -norc -no-shell-escape -xelatex main.tex 即可。"
        ],
    },
    {
        "id": "papers/curling-symposium-jp",
        "category": "papers", "slug": "curling-symposium-jp",
        "name_zh": "日本冰壶科学研讨会双栏予稿论文类（LuaLaTeX）",
        "name_en": "Curling Science Symposium Japanese 2-Column Paper Class",
        "tagline_zh": "CC0-1.0 精致日文双栏学会予稿模板（jlreq + LuaLaTeX + biblatex）",
        "tagline_en": "CC0-1.0 crisp Japanese 2-column conference paper class (LuaLaTeX + biblatex)",
        "description_zh": "日本冰壶科学研讨会（CSS 2027）开源双栏日文予稿论文模板（being24/css-latex-template，CC0-1.0 公共领域）。基于现代 LuaLaTeX 与 biblatex，排版清爽紧凑，涵盖双栏标题、作者机构角标、数学公式、矢量插图占位、三线表与日文参考文献样式，适合作为各类日文学会双栏论文起点。",
        "description_en": "Japanese two-column conference proceedings template for the Curling Science Symposium 2027 (CC0-1.0). Built on LuaLaTeX and biblatex with clean dual-column layout, equations, vector figure placeholder, booktabs tables, and Japanese bibliography formatting.",
        "lang": "ja", "engine": "LuaLaTeX", "license": "CC0-1.0", "origin": "github",
        "author": "being24", "upstream_url": "https://github.com/being24/css-latex-template", "stars": 0,
        "entry": "main.tex", "cls_file": "css2027.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -lualatex main.tex", "manual_cmd": "lualatex main.tex && biber main && lualatex main.tex",
        "compile_status": "verified",
        "tags": ["学会论文", "日本", "日文", "双栏", "LuaLaTeX", "CC0-1.0"],
        "highlights_zh": [
            "补齐日本学会发表标准双栏予稿（Proceedings）模板空白",
            "CC0-1.0 无版权负担，修改 css2027.cls 页眉即可复用于任意会议",
            "完整展示公式、三线表、矢量插图与日文 biblatex 文献列表",
            "LuaLaTeX 干净编译（rc=0，2 页，202.0 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Fills the Japanese two-column conference proceedings paper gap",
            "Public-domain CC0-1.0 license; easily adaptable to other symposia",
            "Includes equations, booktabs tables, vector dummy figure, and biblatex",
            "Clean LuaLaTeX build (rc=0, 2 pages, 202.0 KB, 0 missing glyphs)"
        ],
        "options_table": [
            ("css2027.cls", "核心会议类", "-", "定义双栏版芯、字号与页眉研讨会标题"),
            ("bibliography.bbx", "文献样式", "-", "适配日文文献列表排印")
        ],
        "ai_tips_zh": [
            "示例页眉包含原研讨会名称，用于其他会议时请在 css2027.cls 中替换。",
            "只读缓存沙箱运行 LuaLaTeX 时请指定可写 TEXMFVAR / TEXMFCACHE。"
        ],
        "troubleshooting_zh": [
            "已排除上游 .latexmkrc 与 Makefile，直接以 LuaLaTeX 安全编译即可。"
        ],
    },
    {
        "id": "thesis/cuni-better-thesis",
        "category": "thesis", "slug": "cuni-better-thesis",
        "name_zh": "捷克查理大学数学物理学院学位论文模板（Public Domain）",
        "name_en": "Charles University MFF Thesis Template (Czechia, Public Domain)",
        "tagline_zh": "公共领域中欧名校学士/硕士论文类，含红色填空提示与详尽写作指南（32 页）",
        "tagline_en": "Public-domain Charles Univ MFF thesis class w/ red placeholders & writing guide",
        "description_zh": "捷克布拉格查理大学数学与物理学院（MFF UK）开源优化版学位论文模板（mff-cuni-cz/better-thesis，Public Domain）。所有需替换的封面字段均以醒目红字标出，正文同时作为一份极其详尽的 32 页学术论文写作与排版规范手册。本仓库已排除校徽与院徽图片（替换为占位框），并剔除 Docker/CI 文件与构建临时产物。",
        "description_en": "Community-improved thesis template for Charles University's Faculty of Mathematics and Physics in Prague (Public Domain). Marks fillable metadata in red and serves as a practical 32-page thesis writing guide. University/faculty logos replaced with placeholder frame.",
        "lang": "en/cs", "engine": "pdfLaTeX", "license": "Public-Domain", "origin": "github",
        "author": "MFF CUNI Community", "upstream_url": "https://github.com/mff-cuni-cz/better-thesis", "stars": 0,
        "entry": "thesis.tex", "cls_file": "book (modular)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf thesis.tex", "manual_cmd": "pdflatex thesis.tex && biber thesis && pdflatex thesis.tex && pdflatex thesis.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "捷克", "中欧", "公共领域", "写作指南", "无校徽"],
        "highlights_zh": [
            "拓宽中欧高校覆盖（捷克布拉格查理大学数学物理学院）",
            "Public Domain 授权，红字占位符设计让新同学一眼定位必填字段",
            "32 页示范正文涵盖论文结构、引用规范与图表排版经验",
            "pdfLaTeX 干净编译（rc=0，32 页，798.7 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Adds Central European / Czech university coverage (Charles Univ MFF)",
            "Public-domain license with red placeholder metadata for fast editing",
            "32-page sample acts as a hands-on thesis writing and typesetting guide",
            "Clean pdfLaTeX build (rc=0, 32 pages, 798.7 KB, 0 missing glyphs)"
        ],
        "options_table": [
            ("thesis.tex", "主控文件", "-", "统一管理封面、声明、摘要与各章引入"),
            ("ch1-3.tex", "章节正文", "-", "含详尽学术写作与图表规范建议")
        ],
        "ai_tips_zh": [
            "封面校徽已替换为占位框，如需正式提交请从学校官网获取授权徽标。",
            "务必将全部红色占位字段替换为真实信息。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零未解引用；若仅生成空白偶数页属双面书类正常分页。"
        ],
    },
    {
        "id": "thesis/tudothesis",
        "category": "thesis", "slug": "tudothesis",
        "name_zh": "德国多特蒙德工大 TU Dortmund 学位论文类（无校徽版）",
        "name_en": "TU Dortmund University Thesis Class (Germany, LuaLaTeX)",
        "tagline_zh": "MIT 德国理工高校学士/硕士论文类，含德英摘要、tucolor 配色与排版指南（17 页）",
        "tagline_en": "MIT German TU Dortmund thesis class with tucolor theme and LaTeX guide (17 pp)",
        "description_zh": "德国多特蒙德工业大学（TU Dortmund）物理系 Pep et al. 广受欢迎的学位论文模板（maxnoe/tudothesis，MIT 协议）。推荐 LuaLaTeX 编译，支持一键开启学校主题绿 tucolor，内含 17 页德语排版/图表/文献规范指引。本仓库已移除校徽与手写签名 PDF，并将示例图片目录 Plots/ 迁至 figures/ 以适配 Git 追踪。",
        "description_en": "Popular thesis template from TU Dortmund's physics community (MIT). Built for LuaLaTeX with optional tucolor green accents and 17 pages of German LaTeX, plotting, and bibliography guidance. Excluded logos and signed declaration PDF; moved Plots/ to figures/ for Git tracking.",
        "lang": "de/en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Maximilian Noethe (PeP et al.)", "upstream_url": "https://github.com/maxnoe/tudothesis", "stars": 0,
        "entry": "thesis.tex", "cls_file": "tudothesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -lualatex thesis.tex", "manual_cmd": "lualatex thesis.tex && biber thesis && lualatex thesis.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "德国", "LuaLaTeX", "德语", "MIT", "无校徽"],
        "highlights_zh": [
            "德国理工科极具口碑的 PeP et al. 学位论文规范模板",
            "一键 tucolor 开关控制主题绿强调色，结构干净清晰",
            "已安全移除校徽与个人签名 PDF，无隐私与版权风险",
            "LuaLaTeX 干净编译（rc=0，17 页，219.5 KB），0 未解引用"
        ],
        "highlights_en": [
            "Widely respected German physics thesis class from PeP et al.",
            "Optional tucolor switch for clean institutional green accents",
            "University logo and signed declaration PDF safely excluded",
            "Clean LuaLaTeX build (rc=0, 17 pages, 219.5 KB, 0 undef refs)"
        ],
        "options_table": [
            ("tudothesis.cls", "核心论文类", "-", "基于 scrbook，定制封面、标题与页边距"),
            ("tucolor", "主题色开关", "可选", "开启多特蒙德经典绿色视觉强调")
        ],
        "ai_tips_zh": [
            "示例图表已迁移至 figures/ 目录，新图请统一放置于此。",
            "只读缓存沙箱运行 LuaLaTeX 时请指定可写 TEXMFVAR / TEXMFCACHE / XDG_CACHE_HOME。"
        ],
        "troubleshooting_zh": [
            "编译日志含 1 条无害字体回退提示，不影响正文、公式与目录输出。"
        ],
    },
    {
        "id": "slides/abntex2-slides",
        "category": "slides", "slug": "abntex2-slides",
        "name_zh": "巴西 abnTeX2 官方 Beamer 幻灯片示例模板",
        "name_en": "abnTeX2 Official Brazilian Beamer Presentation Template",
        "tagline_zh": "LPPL-1.3c 巴西国家 ABNT2 规范演示文稿模板，内置 ABNT 引用演示（13 页）",
        "tagline_en": "LPPL-1.3c official abnTeX2 Beamer presentation template w/ ABNT2 citations",
        "description_zh": "巴西学术排版事实标准 abnTeX2 官方套件中的 Beamer 演示文稿示例（abntex/abntex2，LPPL-1.3c 协议）。基于 TeX Live 2025 内置 abntex2 宏包，完整演示葡萄牙语结构化幻灯片与 ABNT NBR 10520/6023 规范参考文献引用，并将示例矢量图置于 figures/ 以适配 Git 追踪。",
        "description_en": "Official Beamer presentation example from the Brazilian abnTeX2 suite (LPPL-1.3c). Demonstrates Portuguese academic slides integrated with ABNT NBR 10520/6023 citations using TeX Live's bundled abntex2 macros. Sample vector graphics placed in figures/ for clean Git tracking.",
        "lang": "pt", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "abnTeX2 Project", "upstream_url": "https://github.com/abntex/abntex2", "stars": 0,
        "entry": "abntex2-modelo-slides.tex", "cls_file": "beamer + abntex2cite", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf abntex2-modelo-slides.tex", "manual_cmd": "pdflatex abntex2-modelo-slides.tex && bibtex abntex2-modelo-slides && pdflatex abntex2-modelo-slides",
        "compile_status": "verified",
        "tags": ["Beamer", "巴西", "拉美", "ABNT2", "葡萄牙语", "LPPL-1.3c"],
        "highlights_zh": [
            "补齐拉美/巴西官方 abnTeX2 标准演示文稿模板",
            "无缝演示葡萄牙语章节导航与 ABNT2 国家标准文献引用",
            "TeX Live 2025 开箱自带全部依赖，仅含极小示例矢量图",
            "pdfLaTeX 干净编译（rc=0，13 页，252.7 KB，14.8s）"
        ],
        "highlights_en": [
            "Adds official Brazilian abnTeX2 Beamer slide coverage for LATAM",
            "Demonstrates Portuguese navigation paired with ABNT2 bibliography citations",
            "Zero extra font installs needed on TeX Live 2025",
            "Clean pdfLaTeX build (rc=0, 13 pages, 252.7 KB, 14.8s)"
        ],
        "options_table": [
            ("abntex2-modelo-slides.tex", "主入口", "默认", "完整 13 页葡语 ABNT2 演示示范"),
            ("abntex2-modelo-references.bib", "文献示例", "-", "标准 ABNT 引用条目")
        ],
        "ai_tips_zh": [
            "示例封面保留上游原始占位文本 v<VERSION>，使用时直接替换为正式报告日期即可。",
            "示例矢量图位于 figures/，已配置 \\graphicspath{{figures/}}。"
        ],
        "troubleshooting_zh": [
            "在只读 TEXMFVAR 沙箱中若触发字体缓存提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。"
        ],
    },
    {
        "id": "posters/inria-poster",
        "category": "posters", "slug": "inria-poster",
        "name_zh": "Inria Chile 彩虹渐变纯矢量学术海报模板（无 minted 版）",
        "name_en": "Inria Chile Gradient Pure-TikZ Academic Poster",
        "tagline_zh": "MIT 极高颜值双栏渐变标题条海报，内含 5 幅纯 TikZ 矢量示意图（61 KB）",
        "tagline_en": "MIT striking gradient-header 2-column poster with 5 pure-TikZ vector diagrams",
        "description_zh": "智利 Inria 研究中心（Inria Chile）设计的极高颜值学术海报模板（Inria-Chile/inria-latex-poster，MIT 协议）。使用鲜明的渐变色条块（inriablock / takeaway / callout / inform / findingblock）与 5 幅精美的纯 TikZ 矢量示例图（柱面网格、韦恩图、玫瑰图、循环流程图）。本仓库已移除 minted 依赖（免 shell-escape）、校徽文件及专有字体设定，改用 TeX Live 内置 Latin Modern 与 fontawesome5，61.2 KB 零警告编译通过。",
        "description_en": "High-impact academic poster from Inria Chile (MIT) featuring gradient section bars, takeaway/callout/inform/finding blocks, and 5 pure-TikZ vector diagrams (cylinder grid, Venn, rose plots, infinite loop). Removed minted (-no-shell-escape safe), institutional logo, and proprietary font calls for portable XeLaTeX builds.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Inria Chile", "upstream_url": "https://github.com/Inria-Chile/inria-latex-poster", "stars": 0,
        "entry": "inria-poster.tex", "cls_file": "beamerthemeInriaPoster.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex inria-poster.tex", "manual_cmd": "xelatex inria-poster.tex && bibtex inria-poster && xelatex inria-poster.tex",
        "compile_status": "verified",
        "tags": ["学术海报", "智利", "拉美", "TikZ", "渐变", "MIT"],
        "highlights_zh": [
            "极具辨识度的渐变色条块视觉层次与 takeaway / callout 强调框",
            "随附 sample-figs/ 下 5 幅可复用的纯 TikZ 矢量学术插图",
            "已安全剥离 minted 与专有字体，零校徽零大体积位图（仅 61.2 KB）",
            "XeLaTeX 干净编译（rc=0，1 页，61.2 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Eye-catching gradient headers with takeaway, callout, and finding boxes",
            "Includes 5 reusable pure-TikZ diagrams inside sample-figs/",
            "Safe portable build: minted, logo, and custom system fonts removed (61.2 KB)",
            "Clean XeLaTeX build (rc=0, 1 page, 61.2 KB, 0 missing glyphs)"
        ],
        "options_table": [
            ("beamercolorthemeinria.sty", "配色方案", "-", "含多组渐变与纯色官方灵感配比"),
            ("findingblock / takeaway", "特色强调框", "-", "突出核心结论、提示与警示要点"),
            ("sample-figs/*.tex", "矢量插图", "-", "5 幅可直接改写的纯 TikZ 科研图")
        ],
        "ai_tips_zh": [
            "如需代码高亮，请在 verbatim 中排版或使用无需 shell-escape 的 listings。",
            "如需加入机构徽标，确认授权后置于 theme/ 并取消 \\IfFileExists 注释。"
        ],
        "troubleshooting_zh": [
            "本仓库已将 fontawesome7 调整为 TeX Live 2025 自带的 fontawesome5，避免缺包报错。"
        ],
    },
    {
        "id": "slides/beamer-academic",
        "category": "slides", "slug": "beamer-academic",
        "name_zh": "深蓝极简学术答辩与论文汇报 Beamer（Transformer 示例）",
        "name_en": "Deep-Blue Academic Paper Defense Beamer (Transformer Demo)",
        "tagline_zh": "MIT 极简深蓝中文双语 28 页论文精读示范（便携 Fandol 字体 + 纯 TikZ 结构图）",
        "tagline_en": "MIT minimalist deep-blue 28-slide Chinese paper-reading deck w/ TikZ diagrams",
        "description_zh": "清爽克制的深蓝学术答辩与论文汇报 Beamer 主题（Faust-Donf/beamer-academic，MIT 协议）。完整内置 28 页经典论文 Attention Is All You Need 中文精读幻灯片，涵盖背景公式、双栏文字与纯 TikZ 多头注意力结构图。本仓库已将原 macOS 私有字体（Heiti SC）切换为便携开源 Fandol 字体，并修复空徽标判断逻辑。",
        "description_en": "Clean deep-blue minimalist academic Beamer theme (MIT) featuring a complete 28-slide Chinese reading-group deck on Attention Is All You Need, complete with formulas and pure-TikZ multi-head attention diagrams. Switched macOS-only fonts to portable Fandol CJK and fixed empty-logo guard.",
        "lang": "zh/en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Faust-Donf", "upstream_url": "https://github.com/Faust-Donf/beamer-academic", "stars": 0,
        "entry": "defense.tex", "cls_file": "beamerthemeAcademic.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex defense.tex", "manual_cmd": "xelatex defense.tex && xelatex defense.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "论文汇报", "深度学习", "TikZ", "中文", "MIT"],
        "highlights_zh": [
            "开箱即用的 28 页高质量中文论文精读示范（Transformer 全文解析）",
            "沉稳深蓝极简细线设计，高对比度投影与灰度打印俱佳",
            "已修复空徽标判断与私有字体依赖，Linux/macOS/Windows 通用 Fandol",
            "XeLaTeX 干净编译（rc=0，28 页，373.8 KB，10.8s），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Complete 28-slide Transformer reading-group example out of the box",
            "Understated deep-blue ruled aesthetic with strong projection contrast",
            "Fixed empty-logo guard and switched to portable Fandol CJK fonts",
            "Clean XeLaTeX build (rc=0, 28 pages, 373.8 KB, 10.8s, 0 missing glyphs)"
        ],
        "options_table": [
            ("\\useblue", "主题配色", "默认", "深蓝极简科研汇报配色方案"),
            ("\\setlogo{file}", "封面徽标", "空", "默认留空，填写授权图片路径即可显示")
        ],
        "ai_tips_zh": [
            "如无需显示封面“指导教师/专业”空标签，可在 defense.tex 中清空对应 \\setcoverlabels。",
            "基于此骨架改写新论文组会稿时可直接复用其中的双栏+TikZ 结构图布局。"
        ],
        "troubleshooting_zh": [
            "使用 [fontset=fandol] 确保跨平台编译无需依赖 macOS/Windows 商业中文字体。"
        ],
    },
    {
        "id": "papers/algorithmlite",
        "category": "papers", "slug": "algorithmlite",
        "name_zh": "algorithmlite 轻量无障碍算法浮动体宏包（CTAN）",
        "name_en": "algorithmlite Lightweight Tagged-PDF Algorithm Float (CTAN)",
        "tagline_zh": "LPPL-1.3c+ 日本 CTAN 新锐算法浮动体包，不劫持 caption 且支持 Tagged PDF",
        "tagline_en": "LPPL-1.3c+ modern CTAN algorithm float compatible with caption & Tagged PDF",
        "description_zh": "日本开发者 Munehiro Yamamoto 发布的现代轻量算法浮动体宏包（munepi/algorithmlite v1.1，LPPL-1.3c+ 协议）。避免传统 float 宏包全局重定义 \\caption 的兼容性问题，原生支持 [H] 放置、pdfLaTeX/XeLaTeX/LuaLaTeX/upLaTeX 以及新一代无障碍 Tagged PDF，零外部图片。",
        "description_en": "Lightweight modern algorithm float package on CTAN (v1.1, LPPL-1.3c+) that avoids float's invasive \\caption redefinition. Supports [H] placement, all major TeX engines (incl. LuaLaTeX/upLaTeX), and modern Tagged PDF accessibility.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "Munehiro Yamamoto", "upstream_url": "https://github.com/munepi/algorithmlite", "stars": 0,
        "entry": "algorithmlite.tex", "cls_file": "algorithmlite.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf algorithmlite.tex", "manual_cmd": "pdflatex algorithmlite.tex && pdflatex algorithmlite.tex",
        "compile_status": "verified",
        "tags": ["算法排版", "CTAN", "Tagged-PDF", "日本", "LPPL-1.3c+", "极简"],
        "highlights_zh": [
            "解决传统 float/algorithm 宏包与定制 \\caption 格式冲突的老难题",
            "原生兼容新一代 LaTeX 无障碍 Tagged PDF（DocumentMetadata）",
            "全面支持 pdfLaTeX / XeLaTeX / LuaLaTeX / pLaTeX / upLaTeX",
            "pdfLaTeX 极速编译（rc=0，3 页，177.4 KB，2.7s），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Avoids float package conflicts with custom journal/thesis caption styling",
            "Built-in Tagged PDF accessibility support (v1.1, 2026)",
            "Works across pdfLaTeX, XeLaTeX, LuaLaTeX, pLaTeX, and upLaTeX",
            "Fast clean pdfLaTeX build (rc=0, 3 pages, 177.4 KB, 2.7s)"
        ],
        "options_table": [
            ("algorithm / algorithm*", "浮动体环境", "-", "支持单栏、双栏与 [H] 原位放置"),
            ("\\listofalgorithms", "算法清单", "-", "自动生成与图表清单样式一致的索引")
        ],
        "ai_tips_zh": [
            "遵守 LPPL-1.3c+ 协议，请原样保留 algorithmlite.sty 文件名与版权声明。",
            "搭配 algorithmic 或 algpseudocode 使用即可轻松排出无冲突算法框。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零未解引用，直接引入 algorithmlite.sty 即可使用。"
        ],
    },
    {
        "id": "notes/matsukawa-report",
        "category": "notes", "slug": "matsukawa-report",
        "name_zh": "日本研究室简约双线实验与技术报告模板（LuaLaTeX）",
        "name_en": "Japanese Lab Minimalist Report Template (LuaLaTeX)",
        "tagline_zh": "MIT 日本 Matsukawa 研究室 7 页完整报告模板，含详尽图表与文献示范",
        "tagline_en": "MIT clean 7-page Japanese lab report template with figures & bibliography",
        "description_zh": "日本松川研究室（matsukawa-group）开源的日文技术/实验报告模板（matsukawa-group/report_template_LaTeX，MIT 协议）。使用 LuaLaTeX 编译，采用端庄双线蓝色封面、中性占位邮箱与完整 7 页示范正文（含插图、交叉引用与参考文献）。本仓库已将 figure/tiger.pdf 迁至 figures/tiger.pdf 以适配 Git 追踪，并排除 latexmkrc 与冗余手册 PDF。",
        "description_en": "Clean Japanese lab and technical report template from Matsukawa Group (MIT). Uses LuaLaTeX with a crisp blue double-ruled cover, neutral placeholder emails, and 7 pages demonstrating figures, cross-references, and bibliography. Moved figure/tiger.pdf to figures/ for Git tracking.",
        "lang": "ja", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Matsukawa Group", "upstream_url": "https://github.com/matsukawa-group/report_template_LaTeX", "stars": 0,
        "entry": "main.tex", "cls_file": "settings.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -lualatex main.tex", "manual_cmd": "lualatex main.tex && bibtex main && lualatex main.tex && lualatex main.tex",
        "compile_status": "verified",
        "tags": ["实验报告", "日本", "日文", "LuaLaTeX", "MIT", "零警告"],
        "highlights_zh": [
            "清爽克制的双线标题报告封面，零校徽零个人隐私数据",
            "样式集中封装于 settings.sty，内容文件 main.tex 极简清晰",
            "完整展示日英混排、图表交叉引用与参考文献排版规范",
            "LuaLaTeX 干净编译（rc=0，7 页，175.3 KB），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Refined blue double-ruled cover with zero logos or personal data",
            "Styling cleanly isolated inside settings.sty",
            "Full 7-page Japanese example covering figures, refs, and bibliography",
            "Clean LuaLaTeX build (rc=0, 7 pages, 175.3 KB, 0 missing glyphs)"
        ],
        "options_table": [
            ("settings.sty", "样式配置文件", "-", "集中维护字体、页边距、标题与参考文献风格"),
            ("figures/tiger.pdf", "示例矢量图", "-", "经典开源测试矢量插图（已迁至 figures/）")
        ],
        "ai_tips_zh": [
            "只读缓存沙箱运行 LuaLaTeX 时，请将 TEXMFVAR、TEXMFCACHE 与 XDG_CACHE_HOME 指向可写目录。"
        ],
        "troubleshooting_zh": [
            "已排除上游 latexmkrc，直接使用 latexmk -norc -no-shell-escape -lualatex main.tex。"
        ],
    },
    {
        "id": "thesis/unitn-thesis",
        "category": "thesis", "slug": "unitn-thesis",
        "name_zh": "意大利特伦托大学信息工程学位论文模板（无校徽版）",
        "name_en": "University of Trento DISI Thesis Template (Italy, Logo-Free)",
        "tagline_zh": "MIT 意大利高校简洁学位论文骨架（9 页，校徽已替换为占位框）",
        "tagline_en": "MIT clean Italian University of Trento thesis scaffold (9 pp, logo placeholder)",
        "description_zh": "意大利特伦托大学（University of Trento）信息工程与计算机科学系学生社区维护的学位论文模板（unitn-drive/thesis，MIT 协议）。结构清爽简洁，含标准双栏导师/学生封面、摘要、目录、示例章节与参考文献。本仓库已移除校徽目录 images/logo/ 并替换为占位框。",
        "description_en": "Clean thesis template maintained by students at the University of Trento's DISI department (MIT). Provides balanced cover metadata, abstract, TOC, sample chapter, and bibliography. Excluded institutional crest images/logo/ in favor of a framed placeholder.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "unitn-drive", "upstream_url": "https://github.com/unitn-drive/thesis", "stars": 0,
        "entry": "main.tex", "cls_file": "book (modular)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "意大利", "欧洲", "极简", "MIT", "无校徽"],
        "highlights_zh": [
            "经典欧式小大写学位论文封面，左右对齐导师与学生元数据",
            "模块化管理 chapters/、etc/ 与 attachments/，结构轻快易改",
            "已安全移除真实校徽并替换为简洁占位框",
            "pdfLaTeX 干净编译（rc=0，9 页，161.0 KB，7.1s），0 缺字 0 未解引用"
        ],
        "highlights_en": [
            "Classic European small-caps thesis cover with split supervisor/student block",
            "Clean modular chapters/, etc/, and attachments/ folder structure",
            "University crest safely omitted in favor of framed placeholder box",
            "Clean pdfLaTeX build (rc=0, 9 pages, 161.0 KB, 7.1s, 0 missing glyphs)"
        ],
        "options_table": [
            ("main.tex", "主控文件", "-", "配置论文标题、学院、导师与章节引入"),
            ("etc/abstract.tex", "摘要文件", "-", "独立撰写中/英/意摘要")
        ],
        "ai_tips_zh": [
            "正式提交前请自行获取学校授权徽标替换封面占位框。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零未解引用。"
        ],
    },
    {
        "id": "books/acm-templates",
        "category": "books", "slug": "acm-templates",
        "name_zh": "ACM/ICPC 算法竞赛代码模板书（中文 214 页）",
        "name_en": "ACM/ICPC Competitive Programming Algorithm Book (214 pp, Chinese)",
        "tagline_zh": "MIT 中文算法书籍模板（12 章、C++ 代码高亮、纯 TikZ 图论封面）",
        "tagline_en": "MIT Chinese algorithm book (12 chapters, listings C++, pure-TikZ graph cover)",
        "description_zh": "面向算法竞赛与数据结构课程的中文书籍型 LaTeX 模板（gyshgx868/acm-templates，MIT 协议）。全书共 12 章、214 页，涵盖 STL、搜索、数据结构、图论、动态规划、字符串、数学与计算几何等模块，通过 listings 自动引入独立 .cpp 源文件。本仓库已移除来源不明的 cover.jpg，改绘纯 TikZ 有向图封面。",
        "description_en": "Chinese book-class LaTeX template for competitive programming and algorithms (MIT). Spans 12 chapters and 214 pages covering STL, search, data structures, graphs, DP, strings, math, and geometry, pulling standalone .cpp sources via listings. Replaced unverified cover.jpg with a pure-TikZ directed graph cover.",
        "lang": "zh", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "gyshgx868", "upstream_url": "https://github.com/gyshgx868/acm-templates", "stars": 0,
        "entry": "main.tex", "cls_file": "book + ctexcap", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["书籍", "算法", "中文", "listings", "MIT", "ACM"],
        "highlights_zh": [
            "模块化目录组织：各章节直接引入独立 .cpp 代码文件，便于维护与复用",
            "已替换为简洁纯 TikZ 有向图矢量封面，无版权存疑位图",
            "XeLaTeX 干净编译（rc=0，214 页，1677.1 KB，23.3s）",
            "覆盖 STL、图论、数据结构、数论与计算几何等完整竞赛专题"
        ],
        "highlights_en": [
            "Modular chapter layout importing standalone .cpp files via listings",
            "Replaced unverified cover bitmap with a clean pure-TikZ graph cover",
            "Clean XeLaTeX build (rc=0, 214 pages, 1677.1 KB, 23.3s)",
            "Comprehensive coverage across STL, graphs, DP, strings, math, and geometry"
        ],
        "options_table": [
            ("main.tex", "主控文件", "-", "组织 12 个算法章节与目录"),
            ("format.tex", "格式与代码高亮", "-", "自定义 listings C++ 配色与页眉页脚"),
            ("cover.tex", "矢量封面", "-", "纯 TikZ 有向图封面与版权信息")
        ],
        "ai_tips_zh": [
            "新增算法模块时只需添加 .cpp 与对应 .tex，并在主控文件 \\input 引入即可。"
        ],
        "troubleshooting_zh": [
            "ctexcap 在新版 TeX Live 中会产生弃用警告但不影响输出；game_theory 中存在 1 个 lmroman 缺失字符提示。"
        ],
    },
    {
        "id": "books/reledmac-critical-edition",
        "category": "books", "slug": "reledmac-critical-edition",
        "name_zh": "reledmac / reledpar 古籍校勘与双语对勘示例",
        "name_en": "reledmac / reledpar Critical Edition and Parallel Text Examples",
        "tagline_zh": "CTAN 权威四层校勘记与双栏/对页平行文本排版（LPPL-1.3+）",
        "tagline_en": "Canonical CTAN four-tier critical apparatus and parallel text (LPPL-1.3+)",
        "description_zh": "收录自上游 maieul/ledmac（CTAN reledmac/reledpar，LPPL-1.3+ 协议）的最小可复现官方示例集：1-criticalnotes.tex 展示四层脚注校勘记（A 段落、B 双栏、C 三栏、D 行内）与边注行号；3-reledpar_mwe.tex 展示双栏及对页平行文本对勘。直接复用 TeX Live 内置宏包，体积极致轻量。",
        "description_en": "Minimal canonical upstream examples from maieul/ledmac (CTAN reledmac/reledpar, LPPL-1.3+): 1-criticalnotes.tex demonstrates four-series critical apparatus footnotes (paragraph, 2-col, 3-col, inline) with marginal line numbers, and 3-reledpar_mwe.tex demonstrates parallel column and facing-page typesetting using TeX Live packages.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3+", "origin": "github",
        "author": "Maieul Rouquette, Peter R. Wilson", "upstream_url": "https://github.com/maieul/ledmac", "stars": 0,
        "entry": "1-criticalnotes.tex", "cls_file": "article + reledmac/reledpar", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf 1-criticalnotes.tex", "manual_cmd": "pdflatex 1-criticalnotes.tex && pdflatex 1-criticalnotes.tex",
        "compile_status": "verified",
        "tags": ["书籍", "人文", "校勘记", "平行文本", "CTAN", "LPPL"],
        "highlights_zh": [
            "完整演示 A/B/C/D 四套独立校勘脚注版式与长词条缩写 \\lemma",
            "附带 3-reledpar_mwe.tex 双栏与对页（facing pages）平行文本示例",
            "直接调用 TeX Live 内置宏包，仅 3 个文件（7.4 KB）",
            "两个示例均由 pdfLaTeX 零错误零警告编译（rc=0）"
        ],
        "highlights_en": [
            "Shows A/B/C/D critical apparatus series with \\lemma abbreviations",
            "Includes 3-reledpar_mwe.tex for side-by-side column and facing-page texts",
            "Lightweight 3-file starter (7.4 KB) relying on TeX Live packages",
            "Both examples compile cleanly with pdfLaTeX (rc=0, 0 warnings)"
        ],
        "options_table": [
            ("1-criticalnotes.tex", "校勘记主示例", "-", "四层脚注与行号引用"),
            ("3-reledpar_mwe.tex", "平行文本示例", "-", "左右栏与跨页对勘排版")
        ],
        "ai_tips_zh": [
            "编写古籍、法典或双语对照书籍时，可在 reledpar 中同步编号两端段落。"
        ],
        "troubleshooting_zh": [
            "需至少编译两遍以稳定行号与脚注锚点，使用 latexmk 可自动完成。"
        ],
    },
    {
        "id": "posters/aig-poster",
        "category": "posters", "slug": "aig-poster",
        "name_zh": "哈根大学 AI 组学术海报模板（A1/A0 无徽标版）",
        "name_en": "FernUni Hagen AIG Academic Poster Template (A1/A0, Logo-Free)",
        "tagline_zh": "CC-BY-4.0 德国高校 tikzposter 海报，含主题底纹、图标卡片与二维码",
        "tagline_en": "CC-BY-4.0 German tikzposter theme with header motifs, icon blocks, and QR code",
        "description_zh": "源自德国哈根函授大学人工智能研究组开源模板集（aig-hagen/aig-templates 中 AIG_poster 子目录，CC-BY-4.0 协议）。基于 tikzposter 与 FiraSans，内置 argumentation / logic / learning 等多套矢量页眉底纹、Font Awesome 图标标题块、TikZ 论辩框架图及底部二维码。本仓库已移除校徽图片并隐藏空徽标白底标签。",
        "description_en": "Academic poster sub-template from FernUniversitaet in Hagen's Artificial Intelligence Group (CC-BY-4.0). Built on tikzposter and FiraSans with selectable vector header motifs (argumentation, logic, learning), Font Awesome icon blocks, a pure-TikZ argumentation graph, and footer QR code. Institutional logos removed and empty tab suppressed.",
        "lang": "en", "engine": "pdfLaTeX", "license": "CC-BY-4.0", "origin": "github",
        "author": "Artificial Intelligence Group, FernUni Hagen", "upstream_url": "https://github.com/aig-hagen/aig-templates", "stars": 0,
        "entry": "aigposter.tex", "cls_file": "tikzposter + aigpostersettings.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf aigposter.tex", "manual_cmd": "pdflatex aigposter.tex && pdflatex aigposter.tex",
        "compile_status": "verified",
        "tags": ["海报", "德国", "tikzposter", "二维码", "CC-BY-4.0", "无校徽"],
        "highlights_zh": [
            "支持一键切换 A1/A0 与竖版/横版四种尺寸配置",
            "内置 argumentation、logic、learning 等矢量背景纹样与醒目赭黄分割线",
            "已移除机构徽标并将 \\aig@drawtab 改为仅在传入 \\posterlogos 时渲染",
            "pdfLaTeX 干净编译（rc=0，1 页，187.5 KB，5.9s）"
        ],
        "highlights_en": [
            "Switchable A1/A0 portrait and landscape layout presets",
            "Built-in vector header motifs with crisp navy/ochre academic palette",
            "Logos removed and floating white tab hidden when \\posterlogos is empty",
            "Clean pdfLaTeX build (rc=0, 1 page, 187.5 KB, 5.9s)"
        ],
        "options_table": [
            ("\\postermotif", "页眉底纹", "argumentation", "可选 argumentation / logic / beliefchange / learning / inconsistency / none"),
            ("\\posterlogos", "徽标插槽", "空", "默认留空不绘制白底框；可按需传入合作机构徽标"),
            ("\\posterqr", "底部二维码", "URL + 文本", "自动生成论文或代码仓库二维码")
        ],
        "ai_tips_zh": [
            "可将左侧空白区域扩展为实验结果柱状图或方法流程图，保持 1-2 米可读字号。"
        ],
        "troubleshooting_zh": [
            "日志中会出现 3 行无害的 TikZ nullfont 提示，不影响海报矢量渲染与导出。"
        ],
    },
    {
        "id": "homework-exams/exam-randomizechoices",
        "category": "homework-exams", "slug": "exam-randomizechoices",
        "name_zh": "exam-randomizechoices 随机选项选择题试卷宏包",
        "name_en": "exam-randomizechoices Randomized MCQ Exam Package",
        "tagline_zh": "CTAN 扩展 exam 文档类，支持打乱选项顺序与自动生成三栏答案表",
        "tagline_en": "CTAN exam.cls extension with shuffled MCQ choices and auto answer key table",
        "description_zh": "基于经典 exam 文档类的 CTAN 宏包与 10 页完整演示（jesseopdenbrouw/exam-randomizechoices，LPPL-1.3+ 协议）。可自动随机打乱竖排、行内与复选框选择题的选项顺序，并用红斜体标出正确答案、导出 .keylist 文件及三栏答案对照表。本仓库已为示例末尾的超长密钥行添加 seqsplit 自动换行以消除 Overfull hbox。",
        "description_en": "CTAN package and 10-page demo extending exam.cls with randomized multiple-choice options across vertical, inline, and checkbox layouts (LPPL-1.3+). Automatically highlights correct choices, exports .keylist files, and renders a 3-column key table. Wrapped the demo's raw keylist line with seqsplit to eliminate a 1708pt overfull hbox.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3+", "origin": "github",
        "author": "Jesse E. J. op den Brouw", "upstream_url": "https://github.com/jesseopdenbrouw/exam-randomizechoices", "stars": 0,
        "entry": "exam-randomizechoices.tex", "cls_file": "exam + exam-randomizechoices.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf exam-randomizechoices.tex", "manual_cmd": "pdflatex exam-randomizechoices.tex && pdflatex exam-randomizechoices.tex",
        "compile_status": "verified",
        "tags": ["试卷", "题库", "随机选项", "CTAN", "LPPL", "exam"],
        "highlights_zh": [
            "原生支持竖排、行内与复选框三种随机选项布局，并支持 keeplast 固定末项",
            "自动汇总生成分栏答案对照表（\\printkeytable）及可导出文本密钥列表",
            "已修复上游第 10 页超宽密钥行溢出问题",
            "pdfLaTeX 零错误、零溢出、零缺字编译（rc=0，10 页，84.7 KB，4.0s）"
        ],
        "highlights_en": [
            "Supports vertical, inline, and checkbox randomized MCQs with keeplast option",
            "Auto-generates multi-column answer key tables and exportable .keylist files",
            "Fixed upstream p.10 overfull keylist line via seqsplit",
            "Clean pdfLaTeX build (rc=0, 10 pages, 84.7 KB, 4.0s, 0 overfull/missing)"
        ],
        "options_table": [
            ("keeplast", "选项固定", "关", "保留“以上皆非”等末位选项位置"),
            ("\\printkeytable", "答案表", "-", "按题号范围输出三栏答案对照表"),
            ("\\writekeylist", "导出密钥", "-", "将随机化答案顺序写入本地 .keylist 文件")
        ],
        "ai_tips_zh": [
            "通过修改随机种子即可一次生成多套防作弊 A/B/C 卷及对应教师答案表。"
        ],
        "troubleshooting_zh": [
            "使用复选框题型时默认答案表可能显示 ??，建议正式制卷前核对 \\printkeytable 输出。"
        ],
    },
    {
        "id": "papers/template-articulo",
        "category": "papers", "slug": "template-articulo",
        "name_zh": "Template-Articulo 拉美西语双栏学术论文模板",
        "name_en": "Template-Articulo Spanish Two-Column Article Template (LATAM)",
        "tagline_zh": "MIT 智利高校社区西语论文模板（含多作者 ORCID、环绕图与公式工具）",
        "tagline_en": "MIT Chilean community Spanish article template (ORCID authors, wrapped figs)",
        "description_zh": "由拉丁美洲智利开发者维护的西班牙语学术论文模板（Template-Latex/Template-Articulo，MIT 协议）。采用清爽的 letter 纸双栏排版，提供模块化配置、多作者/机构/ORCID 宏、环绕插图、多行公式、三线表与附录支持。本仓库已移除来源不明的示例插图并替换为 mwe 标准占位图，同时将作者邮箱与 ORCID 匿名化为示例占位值。",
        "description_en": "Spanish two-column academic article template maintained by Chilean contributors (MIT). Features modular configs, multi-author ORCID macros, wrapped figures, multi-line equations, tables, and appendices. Replaced unverified sample images with mwe placeholders and anonymized sample author email/ORCID.",
        "lang": "es", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Pablo Pizarro R.", "upstream_url": "https://github.com/Template-Latex/Template-Articulo", "stars": 0,
        "entry": "main.tex", "cls_file": "article (modular)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["论文", "西班牙语", "拉丁美洲", "双栏", "MIT", "ORCID"],
        "highlights_zh": [
            "开箱即用支持西语标题、摘要、脚注、参考文献与附录双栏切换",
            "内置 \\addauthor 与 \\insertimageleft 等简洁封装宏",
            "已将示例位图替换为 mwe 矢量占位图，邮箱/ORCID 已匿名化",
            "pdfLaTeX 干净编译（rc=0，5 页，448.8 KB，10.1s）"
        ],
        "highlights_en": [
            "Turnkey Spanish article layout with abstracts, footnotes, refs, and appendix",
            "Convenient \\addauthor and \\insertimageleft helper macros",
            "Clean mwe placeholder figures and anonymized email/ORCID metadata",
            "Clean pdfLaTeX build (rc=0, 5 pages, 448.8 KB, 10.1s)"
        ],
        "options_table": [
            ("spanish", "babel 语言", "spanish", "支持切换 spanish / english 等语言选项"),
            ("template_config.tex", "全局配置", "-", "集中控制页边距、图片目录、颜色与超链接"),
            ("\\addauthor", "作者元数据", "-", "支持可选 ORCID 编号与单位脚注")
        ],
        "ai_tips_zh": [
            "切换到英文论文时只需修改 \\documentclass 中的语言选项并更新标题字段。"
        ],
        "troubleshooting_zh": [
            "替换自己的图片时只需将图片放入新建的 img/ 目录并在 template_config.tex 设置 \\defaultimagefolder。"
        ],
    },
    {
        "id": "notes/uol-physics-report",
        "category": "notes", "slug": "uol-physics-report",
        "name_zh": "奥尔登堡大学物理实验报告文档类（德语/英语示例）",
        "name_en": "University of Oldenburg Physics Lab Report Class (DE/EN Sample)",
        "tagline_zh": "LPPL-1.3c 德语 CTAN 实验报告类，含 siunitx 德式小数逗号与 circuitikz",
        "tagline_en": "LPPL-1.3c German CTAN physics lab class with siunitx DE locale and circuitikz",
        "description_zh": "基于 CTAN 文档类 uol-physics-report（captainsuchard/uol-physics-report，LPPL-1.3c 协议）构建的完整实验报告示例。由官方 .dtx/.ins 安全解包生成文档类，并附带原创 RC 低通滤波实验报告 main.tex，完整展示导师/助教/实验组员封面、自动目录、tcolorbox 公式框、circuitikz 电路图及 siunitx 德语逗号不确定度表格。",
        "description_en": "Complete physics lab report starter built on the CTAN uol-physics-report class (LPPL-1.3c), unpacked safely from .dtx/.ins. Includes an original RC low-pass filter lab report demonstrating supervisor/tutor/partner cover metadata, auto TOC, tcolorbox formula box, circuitikz schematic, and siunitx German decimal-comma uncertainty tables.",
        "lang": "de", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Jan Eike Suchard", "upstream_url": "https://github.com/captainsuchard/uol-physics-report", "stars": 0,
        "entry": "main.tex", "cls_file": "uol-physics-report.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["实验记录", "物理", "德语", "siunitx", "circuitikz", "CTAN", "LPPL"],
        "highlights_zh": [
            "原生配置 siunitx 德语小数逗号与不确定度括号（locale=DE）",
            "自动生成含 Betreuer/Tutor/Gruppenmitglieder 信息块的封面与目录页",
            "内置 circuitikz、tcolorbox 与 cleveref，适合大学基础物理实验报告",
            "pdfLaTeX 干净编译（rc=0，4 页，187.8 KB，7.6s）"
        ],
        "highlights_en": [
            "Preconfigured siunitx German decimal comma and separated uncertainties",
            "Automatic cover page and TOC with supervisor, tutor, and partner entries",
            "Ready-to-use circuitikz, tcolorbox, and cleveref integration",
            "Clean pdfLaTeX build (rc=0, 4 pages, 187.8 KB, 7.6s)"
        ],
        "options_table": [
            ("\\partner", "实验组员", "-", "四个参数：名、姓、邮箱与学号"),
            ("\\module", "课程编号", "-", "自动填充封面与页眉课程名称"),
            ("\\group", "组号", "04", "文档类自动添加前缀 Gruppe ")
        ],
        "ai_tips_zh": [
            "\\maketitle 已自动生成目录，无需在正文中重复调用 \\tableofcontents。"
        ],
        "troubleshooting_zh": [
            "如使用英语撰写，可将文档类选项由 ngerman 改为 english 并调整 siunitx locale。"
        ],
    },
    {
        "id": "diagrams/janosh-diagrams",
        "category": "diagrams", "slug": "janosh-diagrams",
        "name_zh": "janosh/diagrams 物理、化学与机器学习矢量图库（72 幅源码）",
        "name_en": "janosh/diagrams Physics, Chemistry & ML TikZ Collection (72 Sources)",
        "tagline_zh": "MIT 知名科研绘图集，仅收纯 .tex 源码（125 KB），覆盖 3D 曲面/DFT/CNN/费曼图",
        "tagline_en": "MIT scientific TikZ gallery (72 pure .tex sources, 125 KB, zero heavy binaries)",
        "description_zh": "收录自高知名度开源科研图库 janosh/diagrams（MIT 协议）。本仓库仅保留 72 幅纯矢量 .tex 源文件与许可文件（总计 125.6 KB，完全剥离上游 264 MB 预渲染图片），涵盖二维卷积、CycleGAN、Dropout、玻色-爱因斯坦分布 3D 曲面、Kohn-Sham 循环、费曼单圈图、欧拉角与材料信息学等跨学科科研插图。",
        "description_en": "Curated pure-source edition of janosh/diagrams (MIT). Includes all 72 standalone .tex diagrams (125.6 KB total, omitting 264 MB of pre-rendered images) spanning CNN convolutions, CycleGAN, Bose-Einstein 3D surfaces, Kohn-Sham SCF cycles, Feynman loops, Euler angles, and materials science.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Janosh Riebesell", "upstream_url": "https://github.com/janosh/diagrams", "stars": 0,
        "entry": "assets/2d-convolution/2d-convolution.tex", "cls_file": "standalone + tikz/pgfplots", "work_dir": "assets/2d-convolution",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf 2d-convolution.tex", "manual_cmd": "pdflatex 2d-convolution.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "TikZ", "pgfplots", "物理", "机器学习", "MIT"],
        "highlights_zh": [
            "72 幅独立 standalone 矢量图源码按主题目录组织，总体积仅 125.6 KB",
            "实测编译代表作（2D 卷积、玻色-爱因斯坦 3D、费曼圈图、CycleGAN、Kohn-Sham）5/5 通过 rc=0",
            "零外部位图依赖，可直接 \\input 或作为矢量 PDF 嵌入论文与幻灯片",
            "完整保留 MIT 协议声明与原作者署名"
        ],
        "highlights_en": [
            "72 standalone TikZ/pgfplots diagrams in only 125.6 KB of pure source",
            "Verified 5/5 representative builds cleanly with pdfLaTeX (rc=0)",
            "Zero external raster dependencies; ready for publication embedding",
            "Preserves MIT license and upstream author attribution"
        ],
        "options_table": [
            ("assets/2d-convolution/", "深度学习", "-", "2D 卷积核滑动与输出特征图计算示意"),
            ("assets/bose-einstein-distribution-3d/", "统计物理", "-", "pgfplots 3D 复平面分布曲面"),
            ("assets/feynman-diagram-loop/", "量子场论", "-", "费曼单圈图与 RG 方程"),
            ("assets/kohn-sham-cycle/", "计算材料", "-", "DFT 自洽场迭代流程图")
        ],
        "ai_tips_zh": [
            "进入任意子目录单独执行 pdflatex 或 latexmk 即可输出紧密裁剪的矢量 PDF。"
        ],
        "troubleshooting_zh": [
            "3D pgfplots 网格曲面图首次编译耗时约 10-15 秒属正常现象。"
        ],
    },
    {
        "id": "diagrams/opentikz",
        "category": "diagrams", "slug": "opentikz",
        "name_zh": "OpenTikZ 大模型与系统架构矢量图模板集（无品牌徽标版）",
        "name_en": "OpenTikZ AI/ML & Systems Vector Diagrams (Brand-Free)",
        "tagline_zh": "MIT / CC0-1.0 现代 AI 架构图：FlashAttention、LoRA、GAN、ResNet 与编码器-解码器",
        "tagline_en": "MIT/CC0 AI architecture schematics: FlashAttention, LoRA, GAN, ResNet, Encoder-Decoder",
        "description_zh": "收录自 OpenTikZ 社区（代码 MIT，内容 CC0-1.0）。本仓库精选并剥离全部第三方品牌图标目录 icons/brands/ 与引用它们的两个模板，保留 10 幅纯矢量 AI/ML 与系统架构图源码（69.3 KB），包含 FlashAttention 显存层级与性能对比、LoRA 低秩微调、GAN、ResNet 残差块、Encoder-Decoder、流程图与分布式训练框图。",
        "description_en": "Brand-free curated edition of OpenTikZ (MIT code / CC0-1.0 content). Excludes icons/brands/ and brand-referencing templates, retaining 10 standalone AI/ML and systems architecture schematics (69.3 KB) including FlashAttention, LoRA, GAN, ResNet block, Encoder-Decoder, flowchart, and distributed training.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT / CC0-1.0", "origin": "github",
        "author": "OpenTikZ contributors", "upstream_url": "https://github.com/opentikz/opentikz", "stars": 0,
        "entry": "examples/flash-attention/figure.tex", "cls_file": "standalone + tikz", "work_dir": "examples/flash-attention",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf figure.tex", "manual_cmd": "pdflatex figure.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "深度学习", "LLM", "TikZ", "MIT", "CC0"],
        "highlights_zh": [
            "紧贴现代大模型与深度学习论文插图需求（FlashAttention、LoRA、ResNet）",
            "色彩体系克制柔和（蓝/绿/琥珀），适合 NeurIPS/ICML/ICLR 双栏版面",
            "已剔除全部第三方品牌图标，零商标风险",
            "5 幅代表作独立目录 pdfLaTeX 实测 5/5 通过（rc=0，1.6-1.7s）"
        ],
        "highlights_en": [
            "Modern LLM/DL paper figures ready for adaptation (FlashAttention, LoRA, ResNet)",
            "Refined low-saturation blue/teal/amber academic palette",
            "Zero third-party brand logos included",
            "Verified 5/5 representative builds cleanly with pdfLaTeX (rc=0)"
        ],
        "options_table": [
            ("examples/flash-attention/", "LLM 架构", "-", "显存金字塔、分块循环与 GPT-2 耗时对比"),
            ("examples/lora/", "参数高效微调", "-", "训练态旁路矩阵与合并态权重对比"),
            ("examples/gan/", "生成模型", "-", "生成器 G 与判别器 D 对抗流程"),
            ("templates/resnet-block/", "基础模块", "-", "残差跳跃连接标准块")
        ],
        "ai_tips_zh": [
            "请务必在目标图所在子目录内独立编译，避免不同 figure.tex 或 template.tex 重名覆盖。"
        ],
        "troubleshooting_zh": [
            "不要将 opentikz// 整体加入 TEXINPUTS，否则同名文件会被错误检索。"
        ],
    },
    {
        "id": "diagrams/tikz-physics",
        "category": "diagrams", "slug": "tikz-physics",
        "name_zh": "tikz-physics 高能物理费曼图与喷注示意图",
        "name_en": "tikz-physics High-Energy Physics Feynman & Jet Diagrams",
        "tagline_zh": "MIT LuaLaTeX + tikz-feynman 粒子对撞初态辐射（ISR）与双叉喷注锥示意",
        "tagline_en": "MIT LuaLaTeX tikz-feynman diagrams for ISR recoil and boosted jet cones",
        "description_zh": "高能物理粒子对撞研究使用的极简矢量费曼图集合（matthewfeickert/tikz-physics，MIT 协议，仅 5.1 KB）。结合 tikz-feynman 自动布局与半透明喷注锥（jet cone），清晰刻画初态辐射（ISR）、重粒子衰变 X->bb 及反冲方向标注。需使用 LuaLaTeX 编译。",
        "description_en": "Compact high-energy physics diagram collection (MIT, 5.1 KB) built with tikz-feynman and shaded jet cones to depict initial-state radiation (ISR), X->bb decays, and recoil kinematics. Requires LuaLaTeX.",
        "lang": "en", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "Matthew Feickert", "upstream_url": "https://github.com/matthewfeickert/tikz-physics", "stars": 0,
        "entry": "Xbb_2prong_ISR_recoil/Xbb_2prong_ISR_recoil.tex", "cls_file": "standalone + tikz-feynman", "work_dir": "Xbb_2prong_ISR_recoil",
        "compile_cmd": "latexmk -norc -no-shell-escape -lualatex Xbb_2prong_ISR_recoil.tex", "manual_cmd": "lualatex Xbb_2prong_ISR_recoil.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "费曼图", "高能物理", "LuaLaTeX", "MIT"],
        "highlights_zh": [
            "将费曼传播子（胶子/夸克/虚线粒子）与三维椭圆喷注锥自然叠加",
            "3 幅源码全部在 2.4-2.5s 内由 LuaLaTeX 干净编译通过（rc=0）",
            "体积极小（5.1 KB），适合作为粒子物理论文绘图模板快速魔改"
        ],
        "highlights_en": [
            "Combines tikz-feynman propagators with shaded 3D-style jet cones",
            "All 3 diagrams compile cleanly with LuaLaTeX in ~2.5s (rc=0)",
            "Ultra-lightweight 5.1 KB starter ideal for HEP papers and talks"
        ],
        "options_table": [
            ("Xbb_2prong_ISR_recoil/", "双叉喷注", "-", "含反冲箭头与 ISR/X->bb 标注"),
            ("Xbb_ISR/", "ISR 辐射", "-", "初态胶子辐射完整过程"),
            ("Xbb_ISR_recoil/", "反冲示意", "-", "简化版双喷注平衡结构")
        ],
        "ai_tips_zh": [
            "tikz-feynman 的自动图布局算法必须使用 LuaLaTeX 引擎。"
        ],
        "troubleshooting_zh": [
            "如在 pdfLaTeX 下运行会出现布局警告，请切换为 -lualatex。"
        ],
    },
    {
        "id": "diagrams/latex-blochsphere",
        "category": "diagrams", "slug": "latex-blochsphere",
        "name_zh": "blochsphere 三维量子布洛赫球绘图宏包",
        "name_en": "blochsphere 3D Quantum Bloch Sphere Package",
        "tagline_zh": "LPPL-1.3c 纯 TikZ 透视布洛赫球、经纬网格与门操作演化轨迹",
        "tagline_en": "LPPL-1.3c pure-TikZ perspective Bloch sphere with gates and state trajectories",
        "description_zh": "用于绘制三维量子比特布洛赫球的专业宏包（matthewwardrop/latex-blochsphere，LPPL-1.3c 协议）。由官方 .dtx/.ins 安全解包生成 blochsphere.sty，并附带无需 minted 的独立 example.tex 示例，精确呈现透视遮挡球面、虚实经纬线、|0>/|1> 本征态及红色旋转演化轨道。",
        "description_en": "LaTeX package for drawing 3D quantum Bloch spheres (LPPL-1.3c). Unpacked cleanly from blochsphere.dtx/.ins with a self-contained example.tex (no minted required) featuring shaded perspective sphere, front/back gridlines, eigenstate labels, and rotation trajectories.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Matthew Wardrop", "upstream_url": "https://github.com/matthewwardrop/latex-blochsphere", "stars": 0,
        "entry": "example.tex", "cls_file": "standalone + blochsphere.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "量子计算", "TikZ", "CTAN", "LPPL"],
        "highlights_zh": [
            "原生区分球面可见前景（实线）与背面遮挡（半透明虚线）",
            "支持自由配置半径、俯仰角（tilt）与方位角（rotation）",
            "pdfLaTeX 干净编译（rc=0，1 页，31.7 KB，2.2s），无需 minted"
        ],
        "highlights_en": [
            "Automatically distinguishes front-side solid and back-side dashed arcs",
            "Configurable radius, tilt, and azimuthal rotation parameters",
            "Clean pdfLaTeX build (rc=0, 1 page, 31.7 KB, 2.2s, no minted)"
        ],
        "options_table": [
            ("radius", "球体半径", "1.5 cm", "控制输出布洛赫球物理尺寸"),
            ("tilt", "俯仰视角", "15", "绕水平轴旋转观察角度（度）"),
            ("rotation", "方位视角", "-20", "绕垂直轴旋转观察角度（度）")
        ],
        "ai_tips_zh": [
            "可直接用于量子计算课程讲义与论文中的单比特门（X/Y/Z/H/R）路径演示。"
        ],
        "troubleshooting_zh": [
            "仅编译 example.tex 即可；blochsphere.dtx 源码文档依赖 minted，无需直接运行。"
        ],
    },
    {
        "id": "diagrams/tikz-dimline",
        "category": "diagrams", "slug": "tikz-dimline",
        "name_zh": "tikz-dimline 工程制图尺寸标注宏包",
        "name_en": "tikz-dimline Engineering CAD Dimension Line Package",
        "tagline_zh": "LPPL / WTFPL 轻量尺寸线标注宏包，附原创 L 型支架机械图示例",
        "tagline_en": "LPPL/WTFPL dimensioning package with original L-bracket CAD sample",
        "description_zh": "轻量级 TikZ 工程尺寸标注宏包（renard/tikz-dimline，双授权 LPPL / WTFPL）。可快速绘制带延长线、双向箭头与居中白底数值标签的水平、竖直及斜向尺寸线。因上游说明文档依赖 minted，本仓库附带原创 L 型机械支架 CAD 示例 main.tex，直观展示孔径、中心线与分层彩色标注。",
        "description_en": "Lightweight TikZ dimensioning package (dual LPPL/WTFPL) for drawing crisp horizontal, vertical, and angled CAD dimension arrows with extension lines. Paired with an original L-bracket mechanical drawing main.tex (no minted required).",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL / WTFPL", "origin": "github",
        "author": "Sebastien Gross", "upstream_url": "https://github.com/renard/tikz-dimline", "stars": 0,
        "entry": "main.tex", "cls_file": "standalone + tikz-dimline.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "工程制图", "CAD", "TikZ", "LPPL"],
        "highlights_zh": [
            "一条 \\dimline 命令即可自动生成延长线、箭头与断线居中文字标签",
            "原创 L 型支架示例演示点划线中心线、多层彩色尺寸标注与直径符号",
            "极简 3 个文件（9.6 KB），pdfLaTeX 快速编译通过（rc=0）"
        ],
        "highlights_en": [
            "Single \\dimline command renders extension lines, arrows, and centered labels",
            "Original L-bracket drawing illustrates centerlines and multi-color dimensions",
            "Ultra-minimal 3-file package (9.6 KB), clean pdfLaTeX build (rc=0)"
        ],
        "options_table": [
            ("color", "标注颜色", "black", "支持区分总尺寸与局部尺寸层级"),
            ("extension start length", "起点延长线", "0.2 cm", "设置负值可控制向内/向外延伸方向"),
            ("extension end length", "终点延长线", "0.2 cm", "控制终点侧辅助延长线长度")
        ],
        "ai_tips_zh": [
            "注意 \\dimline{...}{...}{label} 末尾不需要添加 TikZ 分号。"
        ],
        "troubleshooting_zh": [
            "若使用 \\varnothing 直径符号，请确保导言区加载 \\usepackage{amssymb}。"
        ],
    },
    {
        "id": "posters/aau-poster",
        "category": "posters", "slug": "aau-poster",
        "name_zh": "丹麦奥尔堡大学深蓝 A0 学术海报（无徽标版）",
        "name_en": "Aalborg University Deep-Blue A0 Poster (Denmark, Logo-Free)",
        "tagline_zh": "BSD-3-Clause 北欧高校 xebaposter 三栏海报，配深海蓝标题带与简洁表公式",
        "tagline_en": "BSD-3-Clause Danish xebaposter 3-column layout with deep-blue banner",
        "description_zh": "提取自丹麦奥尔堡大学开源模板集（jkjaer/aauLatexTemplates 中 aauPoster 子目录，BSD-3-Clause 协议）。基于 xebaposter 构建清爽的三栏深蓝学术海报，完整演示多级列表、高斯分布公式、booktabs 三线表与参考文献。本仓库已移除校徽文件并保留占位框。",
        "description_en": "A0 three-column conference poster from Aalborg University's open template suite (jkjaer/aauLatexTemplates, BSD-3-Clause). Built on xebaposter with deep-blue banner, structured lists, equations, booktabs tables, and references. University logos removed with a clean placeholder.",
        "lang": "en", "engine": "pdfLaTeX", "license": "BSD-3-Clause", "origin": "github",
        "author": "Jesper Kjaer Nielsen", "upstream_url": "https://github.com/jkjaer/aauLatexTemplates", "stars": 0,
        "entry": "aauposter.tex", "cls_file": "xebaposter.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf aauposter.tex", "manual_cmd": "pdflatex aauposter.tex && pdflatex aauposter.tex",
        "compile_status": "verified",
        "tags": ["海报", "丹麦", "欧洲", "xebaposter", "BSD-3-Clause", "无校徽"],
        "highlights_zh": [
            "经典北欧深海蓝学术配色与高对比三栏卡片结构",
            "仅 2 个文件（16.3 KB），极速轻量",
            "已剥离校徽与冗余资源，零版权隐患",
            "pdfLaTeX 干净编译（rc=0，1 页，112.8 KB，5.1s），0 缺字 0 报错"
        ],
        "highlights_en": [
            "Classic deep-navy academic header and high-contrast 3-column grid",
            "Ultra-compact 2-file source (16.3 KB)",
            "University crests removed cleanly in favor of placeholder",
            "Clean pdfLaTeX build (rc=0, 1 page, 112.8 KB, 5.1s, 0 errors)"
        ],
        "options_table": [
            ("boxColorOne", "卡片底色", "white", "可自定义内容块背景色调"),
            ("headerbox", "内容块", "-", "通过 column/span/below 控制三栏网格排版")
        ],
        "ai_tips_zh": [
            "建议在 xebaposter 中使用 \\captionof 而非浮动体环境添加图表题注。"
        ],
        "troubleshooting_zh": [
            "已将示例中的 matrix 环境说明原样保留；如使用 MiKTeX 请确认已安装 xebaposter 与 sfmath。"
        ],
    },
    {
        "id": "slides/beamer-lncc",
        "category": "slides", "slug": "beamer-lncc",
        "name_zh": "巴西 LNCC 国家科学计算实验室 Beamer 主题（无徽标版）",
        "name_en": "LNCC Scientific Computing Beamer Theme (Brazil, Logo-Free)",
        "tagline_zh": "MIT 拉美科研机构钴蓝幻灯片，含醒目分节编号条与阴影定理框",
        "tagline_en": "MIT Brazilian research lab cobalt Beamer theme with numbered section dividers",
        "description_zh": "源自巴西国家科学计算实验室（LNCC）社区维护的轻量 Beamer 主题（volpatto/beamer-lncc，MIT 协议）。采用明快钴蓝色块标题页、独特左置浅蓝编号分节过渡页与柔和阴影定理卡片。本仓库已移除 logos/ 下全部机构徽标并替换为占位框。",
        "description_en": "Lightweight cobalt-blue Beamer theme from Brazil's National Laboratory for Scientific Computing community (MIT). Features rounded title banner, numbered section divider bars, and shadowed theorem blocks. Institutional logos omitted in favor of a subtle placeholder box.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Diego T. Volpatto", "upstream_url": "https://github.com/volpatto/beamer-lncc", "stars": 0,
        "entry": "presentation.tex", "cls_file": "beamer + beamerthemelncc.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf presentation.tex", "manual_cmd": "pdflatex presentation.tex && pdflatex presentation.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "巴西", "拉丁美洲", "MIT", "无校徽"],
        "highlights_zh": [
            "极具辨识度的分节过渡页（左侧浅蓝编号块 + 右侧钴蓝横幅）",
            "仅 7 个文件（7.1 KB），零位图依赖，开箱即用",
            "已剥离 LNCC 与 EAMC 徽标并保留简洁占位框",
            "pdfLaTeX 干净编译（rc=0，9 页，129.7 KB，5.8s）"
        ],
        "highlights_en": [
            "Distinctive section divider bar with pale-blue numbered badge",
            "Minimal 7-file theme (7.1 KB), zero raster dependencies",
            "Institutional logos safely replaced with placeholder box",
            "Clean pdfLaTeX build (rc=0, 9 pages, 129.7 KB, 5.8s)"
        ],
        "options_table": [
            ("beamercolorthemelncc.sty", "配色", "-", "集中定义主钴蓝与浅蓝强调色"),
            ("beamerinnerthemelncc.sty", "内主题", "-", "控制标题页、分节页与定理块样式"),
            ("beamerouterthemelncc.sty", "外主题", "-", "定义页眉横带、页码与右下角预留位")
        ],
        "ai_tips_zh": [
            "如需 16:9 宽屏，可在 \\documentclass[aspectratio=169]{beamer} 中切换并微调横幅宽度。"
        ],
        "troubleshooting_zh": [
            "日志中的 TikZ nullfont 分号提示为上游坐标语法遗留，不影响幻灯片输出。"
        ],
    },
    {
        "id": "notes/jp-lab-report",
        "category": "notes", "slug": "jp-lab-report",
        "name_zh": "日本理工科实验报告极简模板（LuaLaTeX）",
        "name_en": "Japanese STEM Lab Report Template (LuaLaTeX)",
        "tagline_zh": "MIT 日语 ltjsarticle 现代实验报告，附公式/表格/SI 单位代码片段与完整文档",
        "tagline_en": "MIT clean Japanese ltjsarticle lab report with modular snippets",
        "description_zh": "面向日本大学理工科本科与研究生实验课程的极简 LuaLaTeX 模板（satotomoya63m-alt/jp-lab-report-latex-template，MIT 协议）。使用标准 ltjsarticle 与独立 preamble.tex，并配套 equations/figures/tables/si-units 四个即插即用代码片段及 VSCode/Overleaf 中文/英文指南。",
        "description_en": "Minimalist LuaLaTeX template for Japanese STEM laboratory reports (MIT). Built on ltjsarticle with a clean preamble.tex, minimal starter, reusable snippets (equations, figures, tables, SI units), and setup guides.",
        "lang": "ja", "engine": "LuaLaTeX", "license": "MIT", "origin": "github",
        "author": "satotomoya63m-alt", "upstream_url": "https://github.com/satotomoya63m-alt/jp-lab-report-latex-template", "stars": 0,
        "entry": "template/main.tex", "cls_file": "ltjsarticle", "work_dir": "template",
        "compile_cmd": "latexmk -norc -no-shell-escape -lualatex main.tex", "manual_cmd": "lualatex main.tex && lualatex main.tex",
        "compile_status": "verified",
        "tags": ["实验记录", "日本", "日语", "LuaLaTeX", "ltjsarticle", "MIT"],
        "highlights_zh": [
            "原生兼容 TeX Live 2025 原野味（HaranoAji）日文字体，零额外字体配置",
            "按目的-原理-方法-结果-讨论-参考文献组织的标准理工实验结构",
            "附带 snippets/ 常用公式、图表与 SI 单位片段库",
            "LuaLaTeX 零错误零缺字编译（rc=0，2 页，76.6 KB，7.8s）"
        ],
        "highlights_en": [
            "Works out of the box with TeX Live 2025 HaranoAji Japanese fonts",
            "Standard STEM lab structure (Objective, Theory, Method, Results, Discussion)",
            "Includes reusable snippets/ for equations, figures, tables, and SI units",
            "Clean LuaLaTeX build (rc=0, 2 pages, 76.6 KB, 7.8s, 0 errors)"
        ],
        "options_table": [
            ("template/main.tex", "主模板", "-", "完整实验报告骨架"),
            ("examples/minimal/main.tex", "最小示例", "-", "极简起步文件"),
            ("snippets/", "片段库", "-", "公式、图片、表格与 siunitx 速查代码")
        ],
        "ai_tips_zh": [
            "直接进入 template/ 目录执行 lualatex main.tex 即可快速出稿。"
        ],
        "troubleshooting_zh": [
            "在受限环境下编译 LuaLaTeX 时需确保 TEXMFVAR / TEXMFCACHE 目录可写。"
        ],
    },
    {
        "id": "notes/fsphys-protokoll",
        "category": "notes", "slug": "fsphys-protokoll",
        "name_zh": "德国物理系经典实验批改封面与报告模板（Praktikumsprotokoll）",
        "name_en": "German Physics Praktikumsprotokoll Grading Cover & Report",
        "tagline_zh": "MIT 经典德式实验报告评分表封面（初交/返工/误差分析勾选框，无校徽）",
        "tagline_en": "MIT authentic German physics lab grading cover sheet and report (logo-free)",
        "description_zh": "源于卡尔斯鲁厄理工学院物理系学生会开源项目（fsphys/praktikum-protokollvorlage-latex，MIT 协议）。其极具特色的评分封面（deckblatt / titlepage）包含实验组员、初交与二次提交日期、返工理由框、误差计算勾选与助教签字栏，高度还原德国大学物理基础实验规范。本仓库已移除校徽 PDF 并匿名化联系邮箱。",
        "description_en": "Classic German physics lab report class created by the KIT Physics Student Council (MIT). Features the authentic boxed Praktikumsprotokoll grading cover sheet (submission dates, revision box, error analysis checkbox, tutor remarks). Institutional crest removed and email sanitized.",
        "lang": "de", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Fachschaft Physik am KIT", "upstream_url": "https://github.com/fsphys/praktikum-protokollvorlage-latex", "stars": 0,
        "entry": "main.tex", "cls_file": "include/protokollclass.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["实验记录", "物理", "德国", "德语", "评分表", "MIT", "无校徽"],
        "highlights_zh": [
            "高度拟真的德式大学物理实验提交/批改/返工评分表封面",
            "同时提供完整报告 main.tex 与独立封面 deckblatt.tex 两种用法",
            "已安全移除 include/kitlogo.pdf 校徽并替换为占位框，邮箱已匿名化",
            "pdfLaTeX 干净编译（rc=0，5 页，200.5 KB，16.8s）"
        ],
        "highlights_en": [
            "Authentic boxed German physics lab submission and grading cover sheet",
            "Supports both full report (main.tex) and standalone cover sheet (deckblatt.tex)",
            "Excluded kitlogo.pdf crest with placeholder frame and sanitized email",
            "Clean pdfLaTeX build (rc=0, 5 pages, 200.5 KB, 16.8s)"
        ],
        "options_table": [
            ("\\praktikum", "实验课程", "P2", "填写实验阶段编号（如 P1 / P2）"),
            ("\\gruppennr", "组号", "21", "实验小组两位编号"),
            ("deckblatt.tex", "独立封面", "-", "仅打印单页实验评分封面")
        ],
        "ai_tips_zh": [
            "正文章节拆分在 chap/ 下，可通过 \\input 灵活扩充数据分析与误差传递内容。"
        ],
        "troubleshooting_zh": [
            "如需去除封面底部默认学校文字，可按需修改 include/titlepage.tex 末行。"
        ],
    },
    {
        "id": "notes/modernclassnotes",
        "category": "notes", "slug": "modernclassnotes",
        "name_zh": "Modern Class Notes 现代课程讲义与工作纸框架（多语言）",
        "name_en": "Modern Class Notes Multilingual Lecture & Worksheet Framework",
        "tagline_zh": "LPPL-1.3c / MIT 双授权，2026 CTAN 新包，含讲义/提纲/作业三种模式与配色",
        "tagline_en": "Dual LPPL-1.3c/MIT 2026 CTAN class with notes, handout, and worksheet modes",
        "description_zh": "2026 年发布于 CTAN 的现代课程讲义与作业文档类（aurghya-0/Modern-Class-Notes-Latex，LPPL-1.3c 与 MIT 双授权）。支持 notes/handout/worksheet 三种模式与多套优雅配色，内置 [DEF]/[THM]/[EX]/[KEY]/Pro Tip/Warning 教学卡片、代码高亮、习题与解答切换，并提供英、德、法、中等多语言示例。",
        "description_en": "Modern CTAN course-notes framework (dual LPPL-1.3c/MIT). Offers notes, handout, and worksheet modes with switchable palettes, pedagogical callout boxes ([DEF]/[THM]/[EX]/[KEY]/Warning), code listings, exercise/solution toggles, and multilingual examples (EN/DE/FR/ZH).",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c / MIT", "origin": "github",
        "author": "Modern Class Notes Project", "upstream_url": "https://github.com/aurghya-0/Modern-Class-Notes-Latex", "stars": 0,
        "entry": "examples/01-complete-course-notes.tex", "cls_file": "modernclassnotes.cls", "work_dir": "examples",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf 01-complete-course-notes.tex", "manual_cmd": "pdflatex 01-complete-course-notes.tex && pdflatex 01-complete-course-notes.tex",
        "compile_status": "verified",
        "tags": ["讲义", "课程笔记", "CTAN", "多语言", "LPPL", "MIT"],
        "highlights_zh": [
            "一键切换 notes / handout / worksheet 三种排版模式与 ocean / amethyst 等配色",
            "结构清晰的教学卡片体系：定义、定理、证明、示例、警示、总结与代码框",
            "主示例 01-complete-course-notes.tex 零错误零缺字编译（rc=0，3 页，283.3 KB，3.7s）",
            "已移除构建脚本与预编译 PDF，保留完整文档类与多语言源码"
        ],
        "highlights_en": [
            "Switchable notes, handout, and worksheet modes with curated color palettes",
            "Rich pedagogical callouts: definitions, theorems, examples, warnings, code, exercises",
            "Main example compiles cleanly with pdfLaTeX (rc=0, 3 pages, 283.3 KB, 3.7s)",
            "Excluded build scripts and prebuilt PDFs; preserves full source and docs"
        ],
        "options_table": [
            ("mode", "文档模式", "notes", "可选 notes / handout / worksheet"),
            ("palette", "配色主题", "ocean", "支持 ocean / amethyst 等预设配色"),
            ("showsolutions", "显示解答", "true", "作业纸模式一键切换学生版/教师版")
        ],
        "ai_tips_zh": [
            "在根目录或确保 TEXINPUTS 包含仓库根目录（包含 modernclassnotes.cls）下编译 examples/ 中的示例。"
        ],
        "troubleshooting_zh": [
            "中文示例 07-chinese-worksheet-homework.tex 需在 XeLaTeX 下配置本机已安装的中文字体名；03-homework-worksheet.tex 存在上游换行小缺陷，主示例已验证无误。"
        ],
    },
    {
        "id": "slides/kaist-beamer",
        "category": "slides", "slug": "kaist-beamer",
        "name_zh": "韩国 KAIST 大田风格 Beamer 学术汇报主题（韩英双语，无徽标版）",
        "name_en": "KAIST Daejeon Beamer Presentation Theme (Korea, Hangul/EN, Logo-Free)",
        "tagline_zh": "MIT 韩国高校经典海军蓝 Beamer，原生默认无校徽，支持韩文与数学混排",
        "tagline_en": "MIT Korean navy-blue Beamer theme, logo-free default, XeLaTeX Hangul + math",
        "description_zh": "源自韩国科学技术院（KAIST）开源幻灯片模板（kaist-comet/KAIST-Beamer-Template 中 Daejeon 子主题，MIT 协议）。主题默认 kaistlogo=none，采用利落深海军蓝标题条与浅蓝页眉带，结合 xetexko 完整支持韩文、英文与衬线数学公式混排。本仓库已注释非预装的 Fira/Noto 字体指定以兼容 TeX Live 默认字体。",
        "description_en": "Daejeon sub-theme from KAIST-Beamer-Template (MIT, South Korea). Ships logo-free by default (kaistlogo=none) with crisp navy title bar, sky-blue frame header band, and native XeLaTeX Hangul + math support via xetexko. Commented out non-bundled Fira/Noto font declarations for portable builds.",
        "lang": "ko", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Changhyun Kwon", "upstream_url": "https://github.com/kaist-comet/KAIST-Beamer-Template", "stars": 0,
        "entry": "Daejeon-example.tex", "cls_file": "beamer + beamerthemeDaejeon.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex Daejeon-example.tex", "manual_cmd": "xelatex Daejeon-example.tex && xelatex Daejeon-example.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "韩国", "韩语", "XeLaTeX", "MIT", "无校徽"],
        "highlights_zh": [
            "补齐韩国高校 Beamer 空白，原生支持韩英双语与数学公式清晰混排",
            "默认开启 kaistlogo=none，零机构徽标与版权顾虑",
            "仅 7 个文件（15.5 KB），示例图片直接调用 mwe 标准占位图",
            "XeLaTeX 干净编译（rc=0，15 页，101.7 KB，9.1s）"
        ],
        "highlights_en": [
            "Fills Korean university Beamer gap with crisp Hangul/EN/math rendering",
            "Defaults to kaistlogo=none with zero bundled institutional crests",
            "Compact 7-file theme (15.5 KB) using mwe example-image placeholders",
            "Clean XeLaTeX build (rc=0, 15 pages, 101.7 KB, 9.1s)"
        ],
        "options_table": [
            ("kaistlogo", "徽标选项", "none", "默认关闭，不加载任何外部校徽"),
            ("\\department", "院系栏", "-", "显示在顶栏左侧的院系/课题组名称")
        ],
        "ai_tips_zh": [
            "若本机已安装 Fira Sans 与 Noto Sans KR，可取消导言区字体注释恢复原版无衬线观感。"
        ],
        "troubleshooting_zh": [
            "使用 XeLaTeX + xetexko 编译；无需任何外部脚本或图片目录。"
        ],
    },
    {
        "id": "thesis/stellenbosch-ee-report",
        "category": "thesis", "slug": "stellenbosch-ee-report",
        "name_zh": "南非斯泰伦博斯大学电子工程学位论文模板（无校徽版）",
        "name_en": "Stellenbosch University EE Thesis Template (South Africa, Logo-Free)",
        "tagline_zh": "MIT 非洲高校代表作，含南非语/英语双语学术诚信声明与矢量架构图",
        "tagline_en": "MIT South African thesis template with Afrikaans/EN plagiarism declaration",
        "description_zh": "库内首个非洲高校学位论文模板，源自南非斯泰伦博斯大学电子与电气工程系开源模板（kamperh/stellenbosch_ee_report_template，MIT 协议）。结构完整规范，包含简约框线封面、独特的南非语（Afrikaans）/英语双语学术诚信声明表、符号缩略语表、矢量神经网络图及贡献框。本仓库已移除校徽、手写签名图与虚构演示人名。",
        "description_en": "First African university thesis template in the hub, adapted from Stellenbosch University E&E Engineering (MIT, South Africa). Features a framed title page, distinctive bilingual Afrikaans/English plagiarism declaration table, nomenclature, vector Siamese-network schematic, and contributions box. Removed university crests, signature PNG, and mock names.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Herman Kamper", "upstream_url": "https://github.com/kamperh/stellenbosch_ee_report_template", "stars": 0,
        "entry": "stellenbosch_ee_report.tex", "cls_file": "report (modular)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf stellenbosch_ee_report.tex", "manual_cmd": "pdflatex stellenbosch_ee_report.tex && bibtex stellenbosch_ee_report && pdflatex stellenbosch_ee_report.tex && pdflatex stellenbosch_ee_report.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "南非", "非洲", "双语", "MIT", "无校徽"],
        "highlights_zh": [
            "首个非洲地区高校学位论文模板，拓展库内地域与语言多样性",
            "保留极具特色的南非语/英语双语学术诚信声明表格",
            "已剥离校徽与签名图片，并将示例矢量图规范迁移至 figures/ 目录",
            "pdfLaTeX 干净编译（rc=0，14 页，277.2 KB，12.1s）"
        ],
        "highlights_en": [
            "First African university template expanding global regional coverage",
            "Includes distinctive bilingual Afrikaans/English plagiarism declaration",
            "Crests and signature PNG removed; vector figure placed in figures/",
            "Clean pdfLaTeX build (rc=0, 14 pages, 277.2 KB, 12.1s)"
        ],
        "options_table": [
            ("frontmatter/title_page.tex", "封面", "-", "注释切换本科/硕士/博士四种学位声明"),
            ("frontmatter/declaration.tex", "诚信声明", "-", "双语南非语/英语学术声明与占位徽标"),
            ("figures/", "插图目录", "-", "存放论文矢量图表（含示例 cae_siamese.pdf）")
        ],
        "ai_tips_zh": [
            "已将示例图迁移至 figures/cae_siamese.pdf，替换真实图时保持在 figures/ 下即可避免被忽略。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零未解引用；BibTeX 参考文献开箱即用。"
        ],
    },
    {
        "id": "resumes/pmichaillat-latex-cv",
        "category": "resumes", "slug": "pmichaillat-latex-cv",
        "name_zh": "Pascal Michaillat 极简学术简历模板（多页 + 单页双版）",
        "name_en": "Minimalist Academic CV Template by Pascal Michaillat (Full + One-Page)",
        "tagline_zh": "MIT 经典克制学术排版，同时提供完整多页 CV 与单页精简版（零警告）",
        "tagline_en": "MIT classic minimalist academic CV with multi-page and one-page editions",
        "description_zh": "与库内 books/pmichaillat-latex-book 同源的高水准极简学术简历模板（pmichaillat/latex-cv，MIT 协议）。遵循严苛的传统西文排版美学，不靠花哨色块取胜，以匀称留白、细横线分节与 \\sep 圆点分隔呈现履历、访问、教育、编号论文、专著、基金与荣誉。同时附带 cv.tex（3 页完整版）与 onepage.tex（1 页精简版），示例使用虚构学者 Moritz-Maria von Igelfeld，零真实隐私。",
        "description_en": "Minimalist academic CV by Pascal Michaillat (MIT), companion to books/pmichaillat-latex-book. Emphasizes classic typography, crisp horizontal rules, generous whitespace, and bullet-separated entries across employment, visits, education, numbered publications, books, grants, and awards. Includes both 3-page cv.tex and 1-page onepage.tex using the fictional character Moritz-Maria von Igelfeld.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Pascal Michaillat", "upstream_url": "https://github.com/pmichaillat/latex-cv", "stars": 0,
        "entry": "cv.tex", "cls_file": "article + cv.sty / onepage.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf cv.tex", "manual_cmd": "pdflatex cv.tex && pdflatex cv.tex",
        "compile_status": "verified",
        "tags": ["简历", "学术CV", "极简", "单页", "多页", "MIT"],
        "highlights_zh": [
            "同时内置多页学术完整版（cv.tex，3 页）与单页精简版（onepage.tex，1 页）",
            "经典细线分节与居中小型大写姓名，极度适合教职、博后与博士申请",
            "示例人物为虚构文学角色 Moritz-Maria von Igelfeld，无真实个人隐私信息",
            "两套入口均由 pdfLaTeX 零错误零警告零溢出编译（rc=0，129.8 KB / 117.5 KB）"
        ],
        "highlights_en": [
            "Includes both full multi-page (cv.tex, 3 pp) and compact (onepage.tex, 1 p) versions",
            "Classic small-caps heading, clean rules, and balanced academic spacing",
            "Uses fictional Moritz-Maria von Igelfeld data with zero real PII",
            "Both editions compile cleanly with pdfLaTeX (rc=0, 0 warnings, 0 overfulls)"
        ],
        "options_table": [
            ("cv.tex / cv.sty", "多页版", "3 页", "含逆序编号论文列表、专著、基金与服务"),
            ("onepage.tex / onepage.sty", "单页版", "1 页", "浓缩核心履历与代表性成果"),
            ("\\cvfoot", "页脚信息", "L/C/R", "设置左下网址、居中邮箱与右下日期")
        ],
        "ai_tips_zh": [
            "使用 \\sep 分隔机构、职位与年份，使每条履历自动保持整齐节奏。"
        ],
        "troubleshooting_zh": [
            "零错误零警告；更换个人邮箱与主页网址只需修改导言区 \\cvfoot。"
        ],
    },
    {
        "id": "papers/review-reply",
        "category": "papers", "slug": "review-reply",
        "name_zh": "LaTeXReviewReplyTemplate 审稿逐点回复信模板（极简）",
        "name_en": "LaTeXReviewReplyTemplate Point-by-Point Reviewer Response Letter",
        "tagline_zh": "MIT 极简 6 KB 纯源码审稿回复信，自带灰色已答条与红色待办警示条",
        "tagline_en": "MIT minimalist 6 KB rebuttal letter with gray reply bars and red todo alerts",
        "description_zh": "由荷兰学者 G.J.J. van den Burg 维护的轻量审稿意见逐点回复信模板（GjjvdBurg/LaTeXReviewReplyTemplate，MIT 协议）。与库内 papers/review-response 风格显著不同：以单文件 reply_letter.tex 实现简洁紧凑的 E.1 / 1.1 编号、浅灰底回复条（\\reply）与醒目红色待办条（\\todo），方便合著者在提交前一眼定位尚未回复的意见。",
        "description_en": "Ultra-lightweight rebuttal letter template by G.J.J. van den Burg (MIT). Distinct from papers/review-response: a single 6 KB reply_letter.tex featuring compact E.1/1.1 numbering, shaded gray \\reply bars, and eye-catching red \\todo bars for co-author review tracking.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "G.J.J. van den Burg", "upstream_url": "https://github.com/GjjvdBurg/LaTeXReviewReplyTemplate", "stars": 0,
        "entry": "reply_letter.tex", "cls_file": "article", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf reply_letter.tex", "manual_cmd": "pdflatex reply_letter.tex",
        "compile_status": "verified",
        "tags": ["审稿回复", "Rebuttal", "论文投稿", "极简", "MIT"],
        "highlights_zh": [
            "单文件即开即用，零外部图片依赖（仅 5.8 KB）",
            "通过 \\todotrue / 红色待办条直观标注尚未定稿的审稿意见",
            "支持编辑决定（Editorial Decision）与多位审稿人自动交叉引用编号",
            "pdfLaTeX 零错误零警告编译（rc=0，1 页，56.3 KB，3.6s）"
        ],
        "highlights_en": [
            "Single-file template with zero external dependencies (5.8 KB)",
            "Distinctive red todo bars prevent missing unresolved reviewer comments",
            "Automatic numbered cross-referencing across editor and reviewer sections",
            "Clean pdfLaTeX build (rc=0, 1 page, 56.3 KB, 3.6s, 0 warnings)"
        ],
        "options_table": [
            ("\\point", "审稿意见", "-", "自动生成 E.1 / 1.1 层级编号与交叉引用标签"),
            ("\\reply", "灰色回复条", "-", "排版作者正式逐点回复内容"),
            ("\\todo", "红色待办条", "-", "高亮标记尚待补充或润色的回复项")
        ],
        "ai_tips_zh": [
            "将 \\point 与论文修订版行号结合，便于审稿人快速核验修改。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零警告。"
        ],
    },
    {
        "id": "slides/stanford-beamer",
        "category": "slides", "slug": "stanford-beamer",
        "name_zh": "斯坦福大学深红经典 Beamer 幻灯片主题（原作者规范版，无校徽）",
        "name_en": "Stanford Cardinal Beamer Theme (Canonical Upstream, Logo-Free)",
        "tagline_zh": "MIT 北美高校经典深红标题带与橄榄灰页脚设计（多主题衍生源头）",
        "tagline_en": "MIT canonical Stanford cardinal-red Beamer theme (logo-free, sanitized)",
        "description_zh": "众多高校 Beamer 主题（如此前排除的换色 fork zjjdes/UoM_beamer）的规范原作者仓库（sanhacheong/stanford-beamer-presentation，MIT 协议）。采用极具辨识度的斯坦福深红标题栏、柔和灰绿页脚与 \\examplebox / \\empy / \\empr 强调宏。本仓库已剥离全部校徽与 15 MB 演示 PDF，并匿名化示例作者与邮箱。",
        "description_en": "Canonical upstream Beamer theme by Sanha Cheong (MIT) that inspired numerous university rebrands. Features cardinal-red banners, muted sage footer, and \\examplebox/\\empr emphasis helpers. Removed institutional crests and heavy sample PDFs, and sanitized author email.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Sanha Cheong", "upstream_url": "https://github.com/sanhacheong/stanford-beamer-presentation", "stars": 0,
        "entry": "example_slides.tex", "cls_file": "beamer + beamerthemeStanford.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example_slides.tex", "manual_cmd": "pdflatex example_slides.tex && pdflatex example_slides.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "美国", "北美", "MIT", "无校徽"],
        "highlights_zh": [
            "溯源规范原作者版本，避免重复收录第三方换色 fork",
            "提供 \\examplebox 圆角高亮框与两级强调命令 \\empy / \\empr",
            "已剥离校徽与重型演示附件（仅 13.5 KB），匿名化示例邮箱",
            "pdfLaTeX 干净编译（rc=0，4 页，81.1 KB，5.6s）"
        ],
        "highlights_en": [
            "Canonical upstream source credited across downstream university forks",
            "Includes rounded \\examplebox and dual emphasis helpers \\empy / \\empr",
            "Stripped logos and heavy PDFs (13.5 KB total), sanitized sample contact",
            "Clean pdfLaTeX build (rc=0, 4 pages, 81.1 KB, 5.6s)"
        ],
        "options_table": [
            ("beamercolorthemestanford.sty", "配色", "-", "定义斯坦福深红与辅色"),
            ("beamerouterthemesimplefooter.sty", "页脚", "-", "三栏简洁低饱和页脚条")
        ],
        "ai_tips_zh": [
            "正式汇报前可自行在 \\logo{} 中填入获授权的机构徽标。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "slides/unsw-beamer",
        "category": "slides", "slug": "unsw-beamer",
        "name_zh": "澳大利亚新南威尔士大学 UNSW Beamer 主题（16:9，无校徽版）",
        "name_en": "UNSW Sydney Beamer Presentation Theme (Australia, 16:9, Logo-Free)",
        "tagline_zh": "MIT 大洋洲高校代表作，明黄方标封面与高对比三色信息块",
        "tagline_en": "MIT Oceanian 16:9 Beamer theme with UNSW yellow accent and tri-tone blocks",
        "description_zh": "库内首批大洋洲高校模板之一，源自澳大利亚新南威尔士大学开源幻灯片主题（lsy3/beamer-unsw-theme，MIT 协议）。采用 16:9 现代宽屏、极具标志性的明黄底块与底部黄条，搭配深灰/海军蓝/绯红三色块清晰区分普通、示例与警示信息。本仓库已移除 images/ 与 6.5 MB advance/ 目录，并为空徽标槽添加居中占位框。",
        "description_en": "One of the hub's first Oceanian university templates, adapted from UNSW Sydney (MIT). Features modern 16:9 widescreen, signature yellow badge and footer bar, and crisp tri-tone blocks (charcoal, navy, crimson). Excluded images/ and 6.5 MB advance/ directory, adding a clean centered logo placeholder.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Luke Wicent Sy (lsy3)", "upstream_url": "https://github.com/lsy3/beamer-unsw-theme", "stars": 0,
        "entry": "slides.tex", "cls_file": "beamer + beamerthemeunsw.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf slides.tex", "manual_cmd": "pdflatex slides.tex && pdflatex slides.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "澳大利亚", "大洋洲", "16:9", "MIT", "无校徽"],
        "highlights_zh": [
            "补齐大洋洲高校 Beamer 空白，视觉辨识度极高的明黄/白现代配色",
            "三色信息块对比鲜明（深灰 Standard / 海军蓝 Example / 绯红 Alert）",
            "已剥离校徽与重型演示目录（仅 10.2 KB），空徽标默认安全降级为占位框",
            "pdfLaTeX 干净编译（rc=0，6 页，71.8 KB，4.9s）"
        ],
        "highlights_en": [
            "Fills Oceania gap with vibrant yellow-and-white widescreen hierarchy",
            "High-contrast tri-tone standard, example, and alert blocks",
            "Stripped logos and 6.5 MB advance/ dir (10.2 KB clean source)",
            "Clean pdfLaTeX build (rc=0, 6 pages, 71.8 KB, 4.9s)"
        ],
        "options_table": [
            ("logo", "封面徽标", "空", "留空时自动居中显示占位框"),
            ("sidelogo", "页眉小徽标", "空", "留空时自动隐藏无报错")
        ],
        "ai_tips_zh": [
            "适合工程、生物医学与计算机方向的组会及会议宽屏汇报。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "slides/usyd-beamer",
        "category": "slides", "slug": "usyd-beamer",
        "name_zh": "澳大利亚悉尼大学 USYD 赭红/炭灰分割 Beamer 主题（无校徽版）",
        "name_en": "University of Sydney Split-Panel Beamer Theme (Australia, Logo-Free)",
        "tagline_zh": "MIT 大洋洲高校 16:9 现代建筑感对半分割封面与多外主题布局",
        "tagline_en": "MIT Oceanian 16:9 split ochre/charcoal Beamer with multiple outer themes",
        "description_zh": "库内第二套大洋洲高校模板，源自澳大利亚悉尼大学非官方 Beamer 主题（malramsay64/usyd-beamer-theme，MIT 协议）。保留完整内/外/配色/字体四模块（含默认、logobar 与 split 多种外主题切换）。本仓库已移除校徽与重型示例图，将封面右半区改造为建筑感炭灰几何分割块并附带原创 16:9 示例 main.tex。",
        "description_en": "Second Oceanian university theme in the hub, adapted from the unofficial University of Sydney Beamer theme (MIT). Ships all inner, outer (default, logobar, split), color, and font modules. Removed crests and heavy sample figures, substituting a crisp ochre/charcoal split cover with an original 16:9 main.tex showcase.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Malcolm Ramsay", "upstream_url": "https://github.com/malramsay64/usyd-beamer-theme", "stars": 0,
        "entry": "main.tex", "cls_file": "beamer + beamerthemeusyd.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "澳大利亚", "大洋洲", "16:9", "MIT", "无校徽"],
        "highlights_zh": [
            "极具设计感的悉尼大学赭红/炭灰 50/50 分割封面，无图片亦保持高水准",
            "保留 default / logobar / split 等多种外主题样式供自由切换",
            "已安全剥离 USYDLogo 与 USYDTitle.png 等专有图片资产（仅 20.6 KB）",
            "pdfLaTeX 干净编译（rc=0，4 页，116.1 KB）"
        ],
        "highlights_en": [
            "Architectural ochre-red/charcoal 50/50 split title slide with zero images",
            "Preserves multiple outer themes (default, logobar, split)",
            "All proprietary crests and large sample PNGs removed (20.6 KB total)",
            "Clean pdfLaTeX build (rc=0, 4 pages, 116.1 KB)"
        ],
        "options_table": [
            ("\\logo", "机构徽标", "空", "留空时渲染简约边框占位框"),
            ("\\titlegraphic", "封面右图", "空", "留空时自动填充炭灰纯色几何半栏"),
            ("beamerouterthemeusyd-split.sty", "分割外主题", "-", "可选多种页眉页脚组合风格")
        ],
        "ai_tips_zh": [
            "可使用 \\titlegraphic{your-photo.jpg} 随时将右侧炭灰半栏替换为获授权的校园或科研图片。"
        ],
        "troubleshooting_zh": [
            "已修复原主题在无图片情况下的空徽标报错，开箱即编。"
        ],
    },
    {
        "id": "books/dnd-5e-book",
        "category": "books", "slug": "dnd-5e-book",
        "name_zh": "DND-5e-LaTeX-Template 羊皮纸双栏手册与书类模板",
        "name_en": "DND-5e-LaTeX-Template Parchment Two-Column Book & Manual Class",
        "tagline_zh": "MIT 极高人气复古手册书类，含羊皮纸纹理、花体首字下沉、卷轴页脚与双栏卡片",
        "tagline_en": "MIT iconic parchment two-column rulebook class with drop caps and scrolls",
        "description_zh": "GitHub 上极富创意的书籍/手册类 LaTeX 模板（rpgtex/DND-5e-LaTeX-Template，MIT 协议）。与学术教材完全不同，完整实现了复古羊皮纸底纹、古典首字下沉、金色卷轴页脚、双栏分节及特色信息框。本仓库已移除 1.5 MB 高清纸纹与构建脚本，改用轻量 56.9 KB 纸纹并规范迁移至 images/ 目录。",
        "description_en": "Widely acclaimed parchment two-column manual/book class (MIT). Features subtle aged-paper backdrop, illuminated drop caps, scroll-styled footer, styled sidebars, and crisp serif hierarchy. Replaced heavy 1.5 MB background texture with the bundled 56.9 KB low-res paper texture relocated into images/.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Evan Bergeron & rpgTeX Team", "upstream_url": "https://github.com/rpgtex/DND-5e-LaTeX-Template", "stars": 0,
        "entry": "example.tex", "cls_file": "dndbook.cls / dnd.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["书籍", "手册", "复古", "双栏", "首字下沉", "MIT"],
        "highlights_zh": [
            "库内唯一复古奇幻手册/设定集排版风格，显著拓展 books 视觉多样性",
            "内置首字下沉、双栏目录、金色细线页脚卷轴与多色信息卡片",
            "将背景纸纹优化为轻量 56.9 KB 并迁至 images/ 避免 .gitignore 排斥",
            "pdfLaTeX 干净编译（rc=0，8 页，229.5 KB，7.6s）"
        ],
        "highlights_en": [
            "Unique parchment handbook/rulebook aesthetic expanding book layout variety",
            "Built-in illuminated drop caps, scroll footer, 2-col TOC, and callout boxes",
            "Optimized 56.9 KB paper texture placed under images/ for clean tracking",
            "Clean pdfLaTeX build (rc=0, 8 pages, 229.5 KB, 7.6s)"
        ],
        "options_table": [
            ("bg-full", "纸纹开关", "开", "可选关闭背景纹理以适配黑白打印"),
            ("dndbook.cls", "书类文件", "-", "完整双栏手册文档类与章节样式")
        ],
        "ai_tips_zh": [
            "编写桌上游戏规则书、社团设定集或趣味纪念手册时极具质感。"
        ],
        "troubleshooting_zh": [
            "若需纯白底省墨打印，可在文档类选项中加入 bg-none。"
        ],
    },
    {
        "id": "books/mattynaz-notes",
        "category": "books", "slug": "mattynaz-notes",
        "name_zh": "mattynaz/latex-notes 哈佛风格边注教材与讲义书类",
        "name_en": "mattynaz/latex-notes Margin-Note Textbook & Lecture Notes Class",
        "tagline_zh": "MIT 精致 Palatino 边注书类，含边栏课程信息、边注小图与浅灰定理框",
        "tagline_en": "MIT refined Palatino lecture-notes class with margin metadata, figures, and theorems",
        "description_zh": "简洁典雅的教材与课程讲义书类（mattynaz/latex-notes，MIT 协议）。使用 newpx (Palatino) 衬线字体，在宽阔右侧边注栏中优雅呈现教授/助教/地点元数据、小型 TikZ 图示、定义名称索引与行内旁注，正文则配有柔和浅灰底色定理/定义框。本仓库已修复 TeX Live 2025 下 newpxmath 与 amssymb 的 \\Bbbk 冲突。",
        "description_en": "Refined textbook and lecture-notes class (MIT) built around newpx (Palatino) typography. Features a generous right margin column for professor/scribe metadata, floating TikZ diagrams, definition labels, and sidenotes alongside shaded theorem boxes. Patched the TeX Live 2025 \\Bbbk conflict between newpxmath and amssymb.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Matthew Nazari", "upstream_url": "https://github.com/mattynaz/latex-notes", "stars": 0,
        "entry": "examples/example.tex", "cls_file": "notes.cls", "work_dir": "examples",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["书籍", "教材", "边注", "Palatino", "定理框", "MIT"],
        "highlights_zh": [
            "仅 5 个文件（38.8 KB），极致轻量但具备出版级学术专著气质",
            "右侧边栏天然承载小图、术语标注、元数据与补充注释",
            "已修复 TeX Live 2025 下 \\Bbbk 重复定义报错",
            "pdfLaTeX 干净编译（rc=0，5 页，195.1 KB，9.8s）"
        ],
        "highlights_en": [
            "Ultra-compact 5-file class (38.8 KB) with publication-grade proportions",
            "Wide right margin column hosts metadata, mini-figures, and sidenotes",
            "Fixed TeX Live 2025 \\Bbbk conflict in notes.cls",
            "Clean pdfLaTeX build (rc=0, 5 pages, 195.1 KB, 9.8s)"
        ],
        "options_table": [
            ("notes.cls", "文档类", "-", "统一管理边距几何、边注与定理环境"),
            ("examples/theorems.tex", "定理速查", "-", "独立演示多种定理与证明框样式")
        ],
        "ai_tips_zh": [
            "编译 examples/example.tex 时请确保 TEXINPUTS 包含仓库根目录以便找到 notes.cls。"
        ],
        "troubleshooting_zh": [
            "已在 notes.cls 中加载 amssymb 前添加 \\let\\Bbbk\\relax 解决新版 TeX Live 兼容问题。"
        ],
    },
    {
        "id": "resumes/moderncv",
        "category": "resumes", "slug": "moderncv",
        "name_zh": "moderncv 经典权威个人简历与求职信文档类",
        "name_en": "moderncv Classic Curriculum Vitae & Cover Letter Class",
        "tagline_zh": "LPPL-1.3c 全球最具影响力的 LaTeX 简历类，内置多套经典版式与配色",
        "tagline_en": "LPPL-1.3c canonical LaTeX CV class with classic, casual, banking, and fancy styles",
        "description_zh": "LaTeX 生态最经典的简历与求职信文档类（moderncv/moderncv，LPPL-1.3c 协议），内置 classic / casual / banking / oldstyle / fancy 等多套成熟版式与丰富主题色。本仓库已剔除发布脚本、个人照片与签名图，精简了模板中冗余的 30 余条社交示例行，并将 FontAwesome 图标适配至 TeX Live 2025 内置 fontawesome5。",
        "description_en": "The canonical LaTeX curriculum vitae and cover letter class (LPPL-1.3c) supporting classic, casual, banking, oldstyle, and fancy styles. Excluded release scripts, personal photo, and signature PNG; trimmed excessive demo social links and adapted icons for TeX Live 2025 fontawesome5 compatibility.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Xavier Danaux & moderncv maintainers", "upstream_url": "https://github.com/moderncv/moderncv", "stars": 0,
        "entry": "template.tex", "cls_file": "moderncv.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf template.tex", "manual_cmd": "pdflatex template.tex && pdflatex template.tex",
        "compile_status": "verified",
        "tags": ["简历", "求职信", "CTAN", "经典", "LPPL"],
        "highlights_zh": [
            "补齐库内此前缺失的 moderncv 权威文档类",
            "一键切换 classic / casual / banking / oldstyle / fancy 与 8 种配色",
            "已剥离照片/签名并精简多余社交行，首页版面均衡干净",
            "pdfLaTeX 干净编译（rc=0，3 页，312.4 KB）"
        ],
        "highlights_en": [
            "Adds the iconic canonical moderncv class to the hub",
            "Switchable classic, casual, banking, oldstyle, and fancy styles",
            "Stripped photo/signature and trimmed demo socials for a crisp page 1",
            "Clean pdfLaTeX build (rc=0, 3 pages, 312.4 KB)"
        ],
        "options_table": [
            ("\\moderncvstyle", "版式风格", "classic", "支持 classic / casual / banking / oldstyle / fancy"),
            ("\\moderncvcolor", "主题颜色", "blue", "支持 blue / black / burgundy / green / grey / orange / purple / red"),
            ("\\social", "社交图标", "4 项示例", "已保留 GitHub / LinkedIn / ORCID / Google Scholar")
        ],
        "ai_tips_zh": [
            "若本机尚未安装 fontawesome7，建议保持 classic 样式及当前 fontawesome5 兼容映射。"
        ],
        "troubleshooting_zh": [
            "已将 moderncviconsawesome.sty 中的新版本图标名回退映射至 fontawesome5 兼容名称。"
        ],
    },
    {
        "id": "resumes/limecv",
        "category": "resumes", "slug": "limecv",
        "name_zh": "limecv 清新青绿侧边栏现代简历类（CTAN）",
        "name_en": "limecv Sage-Green Modern Sidebar CV Class (CTAN)",
        "tagline_zh": "LPPL-1.3c 现代双栏侧边栏简历，自带语言进度条、技能点阵与项目卡片",
        "tagline_en": "LPPL-1.3c modern sidebar CV with language bars, skill dots, and project cards",
        "description_zh": "由比利时作者 Olivier Pieters 维护的现代 CTAN 简历文档类（opieters/limecv，LPPL-1.3c 协议）。由官方 src/limecv.dtx 安全解包生成 limecv.cls，拥有清新柔和的青绿侧边栏、个人简介、联系方式图标、语言熟练度进度条、圆点技能矩阵与项目徽标卡片。本仓库已将个人头像替换为 mwe 标准占位图并排除构建脚本。",
        "description_en": "Modern CTAN CV document class by Olivier Pieters (LPPL-1.3c), unpacked safely from src/limecv.dtx. Features a sage-green sidebar, bio summary, contact icons, language proficiency bars, dot-rated skills, and project cards. Replaced example portrait with an mwe placeholder and excluded build scripts.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Olivier Pieters", "upstream_url": "https://github.com/opieters/limecv", "stars": 0,
        "entry": "examples/mwe-latex.tex", "cls_file": "limecv.cls", "work_dir": "examples",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf mwe-latex.tex", "manual_cmd": "pdflatex mwe-latex.tex && pdflatex mwe-latex.tex",
        "compile_status": "verified",
        "tags": ["简历", "侧边栏", "现代", "CTAN", "LPPL"],
        "highlights_zh": [
            "高辨识度清新青绿侧边栏与圆形头像框，可视化展示语言与技能",
            "同时支持 pdfLaTeX / XeLaTeX / LuaLaTeX 三套示例入口",
            "安全解包 .dtx 生成 limecv.cls，头像已替换为标准占位图",
            "pdfLaTeX 干净编译（rc=0，2 页，155.9 KB，4.8s）"
        ],
        "highlights_en": [
            "Fresh sage-green sidebar with circular avatar, language bars, and skill dots",
            "Includes examples for pdfLaTeX, XeLaTeX, and LuaLaTeX",
            "Safely unpacked limecv.cls from .dtx; portrait replaced with mwe placeholder",
            "Clean pdfLaTeX build (rc=0, 2 pages, 155.9 KB, 4.8s)"
        ],
        "options_table": [
            ("examples/mwe-latex.tex", "pdfLaTeX 入口", "-", "直接编译的完整双页简历示例"),
            ("examples/mwe-xelatex.tex", "XeLaTeX 入口", "-", "支持自定义系统字体的现代引擎示例"),
            ("images/limecv-icon.pdf", "项目图标", "-", "演示项目卡片缩略图标（已归入 images/）")
        ],
        "ai_tips_zh": [
            "编译 examples/mwe-latex.tex 时确保 TEXINPUTS 包含仓库根目录以便读取 limecv.cls。"
        ],
        "troubleshooting_zh": [
            "已将示例项目图标迁移至 images/limecv-icon.pdf 并更新路径，避免被 .gitignore 排斥。"
        ],
    },
    {
        "id": "slides/bilkent-beamer",
        "category": "slides", "slug": "bilkent-beamer",
        "name_zh": "土耳其比尔肯特大学 Bilkent Beamer 幻灯片主题（无校徽版）",
        "name_en": "Bilkent University Beamer Theme (Turkey / Middle East, Logo-Free)",
        "tagline_zh": "MIT 土耳其/中东高校代表作，绯红顶底色带与钴蓝标题层次",
        "tagline_en": "MIT Turkish/Middle East Beamer theme with crimson bars and cobalt titles",
        "description_zh": "库内首个土耳其/中东高校 Beamer 主题（abuyukcakir/bilkent-beamer-template，MIT 协议）。采用极具辨识度的深绯红顶/底横带与比尔肯特蓝标题层级，内置渐进演示（pause）、列表、公式与参考文献示例。本仓库已移除 logo-uni.png 与预览图目录，保持纯源码轻量分发。",
        "description_en": "First Turkish / Middle East university Beamer theme in the hub (MIT). Features crimson top/bottom bands paired with cobalt headings, covering overlays, lists, equations, and bibliography. Removed logo-uni.png and bundled preview folder for a lightweight clean source.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Alican Buyukcakir", "upstream_url": "https://github.com/abuyukcakir/bilkent-beamer-template", "stars": 0,
        "entry": "main.tex", "cls_file": "beamer + beamerthemeBilkent.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "土耳其", "中东", "MIT", "无校徽"],
        "highlights_zh": [
            "拓展中东/欧亚交界高校 Beamer 多样性（土耳其比尔肯特大学配色体系）",
            "醒目绯红顶底栏 + 钴蓝标题，投影可读性优良",
            "已剥离校徽与冗余截图，仅 6 个纯源码文件（35.5 KB）",
            "pdfLaTeX 干净编译（rc=0，10 页，134.0 KB，10.9s）"
        ],
        "highlights_en": [
            "Expands Middle East / Eurasia Beamer coverage",
            "High-contrast crimson framing and cobalt titles for lecture halls",
            "Logo-free 6-file clean source (35.5 KB)",
            "Clean pdfLaTeX build (rc=0, 10 pages, 134.0 KB, 10.9s)"
        ],
        "options_table": [
            ("beamercolorthemeBilkent.sty", "配色", "-", "集中定义绯红与比尔肯特蓝"),
            ("beamerthemeBilkent.sty", "布局", "-", "配置页眉横条、页脚与可选右上徽标位")
        ],
        "ai_tips_zh": [
            "正式使用时可在 beamerthemeBilkent.sty 第 48 行取消注释并填入获授权徽标。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字；BibTeX 参考文献开箱即用。"
        ],
    },
    {
        "id": "slides/hkust-beamer",
        "category": "slides", "slug": "hkust-beamer",
        "name_zh": "香港科技大学 HKUST 简洁 Beamer 配色模板（无校徽版）",
        "name_en": "HKUST Navy & Gold Minimalist Beamer Starter (Hong Kong, Logo-Free)",
        "tagline_zh": "MIT 香港高校极简 3.7 KB 单文件幻灯片，深海蓝与鎏金经典底栏",
        "tagline_en": "MIT Hong Kong single-file Beamer starter with classic navy & gold footer",
        "description_zh": "面向香港科技大学（HKUST）的轻量 Beamer 起步模板（ArthurHowardMorris/HKUST_Beamer_Template，MIT 协议）。仅需单个 basicUSTBeamer.tex 文件（3.7 KB），定义经典的科大深海蓝（HKUSTblue）、鎏金（HKUSTgold）与浅灰阴影标题卡。本仓库已移除校徽目录 ustlogos/ 并替换为占位框。",
        "description_en": "Ultra-lightweight single-file HKUST Beamer starter (MIT, 3.7 KB). Defines classic HKUST navy blue, warm gold, and shadowed silver title card without requiring external theme files. Excluded ustlogos/ in favor of a clean placeholder box.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Arthur Morris", "upstream_url": "https://github.com/ArthurHowardMorris/HKUST_Beamer_Template", "stars": 0,
        "entry": "basicUSTBeamer.tex", "cls_file": "beamer (Madrid)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf basicUSTBeamer.tex", "manual_cmd": "pdflatex basicUSTBeamer.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "香港", "极简", "MIT", "无校徽"],
        "highlights_zh": [
            "补齐香港高校 Beamer 模板，仅 3 个文件（3.7 KB），极易二次定制",
            "内嵌 HKUST 深海蓝与鎏金三栏底栏色彩定义",
            "已剥离 ustlogos/ 校徽图片，零外部依赖",
            "pdfLaTeX 干净编译（rc=0，2 页，37.5 KB，4.6s）"
        ],
        "highlights_en": [
            "Fills Hong Kong university Beamer gap in a single 3.7 KB file",
            "Includes classic HKUST navy/gold footer color definitions",
            "Zero external logo or image dependencies",
            "Clean pdfLaTeX build (rc=0, 2 pages, 37.5 KB, 4.6s)"
        ],
        "options_table": [
            ("basicUSTBeamer.tex", "单文件入口", "-", "集中配置配色、标题、作者与帧内容")
        ],
        "ai_tips_zh": [
            "可按需将底栏中间金底黑字微调为白字或深灰底以进一步增强投影对比度。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "posters/uo-poster",
        "category": "posters", "slug": "uo-poster",
        "name_zh": "俄勒冈大学森绿三栏 tikzposter 学术海报（无徽标版）",
        "name_en": "University of Oregon Forest-Green tikzposter Template (Logo-Free)",
        "tagline_zh": "MIT 北美高校优雅森绿圆角卡片 A0 海报（示例图直接调用 mwe 占位）",
        "tagline_en": "MIT forest-green rounded-card A0 tikzposter using built-in mwe placeholders",
        "description_zh": "基于 tikzposter 构建的俄勒冈大学科学计算学术海报模板（ZaydH/uo_poster_template，MIT 协议）。采用沉稳清新的森绿标题栏与圆角卡片布局，适合计算机科学、物理与工程领域国际会议展示。本仓库已移除 img/uo_logo.pdf 校徽与预览图，示例插图直接复用 TeX Live 内置 example-image。",
        "description_en": "Clean forest-green academic conference poster built on tikzposter (MIT, University of Oregon style). Features refined rounded cards in a balanced three-column grid with built-in mwe example-image placeholders. Removed institutional logo PDF for clean redistribution.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Zayd Hammoudeh", "upstream_url": "https://github.com/ZaydH/uo_poster_template", "stars": 0,
        "entry": "uo_poster_template.tex", "cls_file": "tikzposter + uo-theme.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf uo_poster_template.tex", "manual_cmd": "pdflatex uo_poster_template.tex && bibtex uo_poster_template && pdflatex uo_poster_template && pdflatex uo_poster_template",
        "compile_status": "verified",
        "tags": ["海报", "美国", "北美", "tikzposter", "MIT", "无校徽"],
        "highlights_zh": [
            "清爽森绿主题与白底无框页眉，打印省墨且视觉舒朗",
            "三栏圆角卡片层次清晰，含图文、对比、备注、致谢与参考文献模块",
            "仅 5 个文件（15.0 KB），零外部位图依赖",
            "pdfLaTeX 干净编译（rc=0，1 页，108.0 KB）"
        ],
        "highlights_en": [
            "Ink-friendly crisp white header paired with forest-green rounded cards",
            "Balanced 3-column layout with results, comparison, remarks, and refs",
            "Ultra-clean 5-file source (15.0 KB) with zero external images",
            "Clean pdfLaTeX build (rc=0, 1 page, 108.0 KB)"
        ],
        "options_table": [
            ("uo-theme.sty", "主题样式", "-", "集中定义森绿配色、标题栏与圆角卡片样式"),
            ("refs.bib", "参考文献", "-", "标准 BibTeX 引用示例")
        ],
        "ai_tips_zh": [
            "可按会议尺寸要求在 \\documentclass 中调整 a0paper / portrait / landscape 参数。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字；如需放置校徽可在 uo-theme.sty 顶部恢复 \\includegraphics。"
        ],
    },
    {
        "id": "thesis/ntu-sg-thesis",
        "category": "thesis", "slug": "ntu-sg-thesis",
        "name_zh": "新加坡南洋理工大学 NTU 学位论文模板（无校徽版）",
        "name_en": "Nanyang Technological University (NTU Singapore) Thesis Template (Logo-Free)",
        "tagline_zh": "MIT 新加坡南大博士/硕士论文完整架构，含原创声明、符号缩略语与定理环境",
        "tagline_en": "MIT NTU Singapore thesis class with declarations, nomenclature, and theorems",
        "description_zh": "面向新加坡南洋理工大学（NTU）研究生论文规范的 LaTeX 模板（wang-chen/thesis_template_ntu，MIT 协议）。涵盖封面、原创声明、导师声明、署名归属页、中/英文摘要、符号缩略语表、分章附录与参考文献。本仓库已移除校徽、水印、签名与预览图，并将水印节点替换为空 TikZ 节点以保持干净编译。",
        "description_en": "LaTeX thesis template following NTU Singapore graduate submission guidelines (MIT). Covers cover page, originality/supervisor/authorship declarations, nomenclature, chapters, appendices, and bibliography. Removed institutional logos, watermark PNG, signature, and unused README screenshots.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Chen Wang", "upstream_url": "https://github.com/wang-chen/thesis_template_ntu", "stars": 0,
        "entry": "mythesis.tex", "cls_file": "Thesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf mythesis.tex", "manual_cmd": "pdflatex mythesis.tex && bibtex mythesis && pdflatex mythesis && pdflatex mythesis",
        "compile_status": "verified",
        "tags": ["学位论文", "新加坡", "NTU", "MIT", "无校徽"],
        "highlights_zh": [
            "补齐新加坡高校（南洋理工大学）研究生学位论文缺口",
            "内置原创性声明、导师声明与作者贡献归属等 NTU 专属前置页",
            "已剥离校徽、水印、签名与 449 KB 冗余截图，仅 17 个轻量文件（84 KB）",
            "pdfLaTeX 干净编译（rc=0，41 页，234.1 KB）"
        ],
        "highlights_en": [
            "Adds NTU Singapore graduate thesis guidelines to the hub",
            "Includes NTU-specific originality, supervisor, and authorship declarations",
            "Logo-, watermark-, and screenshot-free 17-file clean source (84 KB)",
            "Clean pdfLaTeX build (rc=0, 41 pages, 234.1 KB)"
        ],
        "options_table": [
            ("Thesis.cls", "论文文档类", "-", "定义页眉、封面占位、声明页与章节样式"),
            ("Hardbound-cover.tex", "精装封面", "-", "独立的精装外封面示例源文件"),
            ("Styles/mydefs.sty", "常用宏", "-", "集中管理数学符号与自定义环境")
        ],
        "ai_tips_zh": [
            "正式提交前可在 Thesis.cls 中恢复经授权的 NTU 校徽图片与背景水印。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字；已将原水印 \\includegraphics 替换为空 TikZ 节点避免语法报错。"
        ],
    },
    {
        "id": "thesis/nus-thesis",
        "category": "thesis", "slug": "nus-thesis",
        "name_zh": "新加坡国立大学 NUS 学位论文模板（示例图占位版）",
        "name_en": "National University of Singapore (NUS) Thesis Template (Placeholder Figures)",
        "tagline_zh": "MIT 新加坡国大博士/硕士论文模板，含 algorithm2e 伪代码与幽默演示正文",
        "tagline_en": "MIT NUS thesis class featuring algorithm2e pseudocode and clean chapter layout",
        "description_zh": "面向新加坡国立大学（NUS）博士与硕士论文规范的 LaTeX 模板（streamjoin/nusthesis，MIT 协议）。结构清晰，涵盖声明页、致谢、目录、图表清单、多章示例、algorithm2e 伪代码框、附录及攻读期间发表论文列表。本仓库已移除 signature.jpg、pic/ 与 exp/ 示例图目录（改用 TeX Live 内置 mwe 占位图）及 build.sh。",
        "description_en": "Clean LaTeX thesis template following NUS Singapore graduate formatting (MIT). Includes declaration, TOC, figures/tables lists, structured chapters, algorithm2e pseudocode blocks, appendices, and publications list. Removed signature/photo assets in favor of built-in mwe placeholders.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Qian Lin", "upstream_url": "https://github.com/streamjoin/nusthesis", "stars": 0,
        "entry": "main.tex", "cls_file": "nusthesis.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "新加坡", "NUS", "MIT", "算法伪代码"],
        "highlights_zh": [
            "补齐新加坡国立大学（NUS）学位论文模板，与南大构成新加坡双校覆盖",
            "内置精致 algorithm2e 伪代码竖线连接样式与多级子图示例",
            "零外部位图与脚本依赖，仅 22 个纯源码文件（54.9 KB）",
            "pdfLaTeX 干净编译（rc=0，41 页，296.4 KB）"
        ],
        "highlights_en": [
            "Adds NUS Singapore thesis guidelines alongside NTU",
            "Includes polished algorithm2e pseudocode blocks and subfigure layouts",
            "Pure 22-file source (54.9 KB) with zero external bitmap or script dependencies",
            "Clean pdfLaTeX build (rc=0, 41 pages, 296.4 KB)"
        ],
        "options_table": [
            ("nusthesis.cls", "论文文档类", "-", "定义 NUS 封面、声明、页眉与附录版式"),
            ("_global_settings.tex", "宏包配置", "-", "集中管理字体、超链接与算法环境设置")
        ],
        "ai_tips_zh": [
            "替换 chapters/ 中的 example-image 占位符即可快速填入自有实验图。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字；已移除上游 build.sh，直接使用 latexmk 即可复现。"
        ],
    },
    {
        "id": "thesis/iitd-thesis",
        "category": "thesis", "slug": "iitd-thesis",
        "name_zh": "印度理工学院德里分校 IIT Delhi 学位论文模板（无校徽版）",
        "name_en": "IIT Delhi Thesis & Synopsis Template (India / South Asia, Logo-Free)",
        "tagline_zh": "MIT 库内首个南亚/印度高校模板，支持 PhD/MS/MTech/BTech 与摘要模式",
        "tagline_en": "MIT first South Asian / Indian university template (PhD/MS/MTech/BTech & synopsis)",
        "description_zh": "库内首个南亚/印度高校模板（Saipraneet/iitdthesis，MIT 协议），适配印度理工学院德里分校（IIT Delhi）规范。通过文档类选项一站切换 PhD、MS、MTech、Dual、BTech、Other 及 synopsis 摘要模式，附带专属 iitd.bst 参考文献样式。本仓库已移除校徽 PNG 并替换为规整占位框，正文双图示例调用内置 mwe 占位图。",
        "description_en": "First South Asian / Indian university template in the hub (MIT, IIT Delhi). Supports PhD, MS, MTech, Dual, BTech, Other, and synopsis modes via class options, bundled with iitd.bst. Replaced institutional emblem PNGs with a clean framed placeholder and mwe sample figures.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Saipraneet Reddy K", "upstream_url": "https://github.com/Saipraneet/iitdthesis", "stars": 0,
        "entry": "thesis.tex", "cls_file": "iitddiss.cls + iitd.bst", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf thesis.tex", "manual_cmd": "pdflatex thesis.tex && bibtex thesis && pdflatex thesis.tex && pdflatex thesis.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "印度", "南亚", "IIT", "MIT", "无校徽"],
        "highlights_zh": [
            "实现南亚/印度高校模板零的突破（IIT Delhi 官方规范适配）",
            "同时支持学位论文与开题/摘要（synopsis）双形态及专属 iitd.bst",
            "纯源码 9 个文件（59.6 KB），已优化封面占位框底部间距",
            "pdfLaTeX 极速编译（rc=0，16 页，215.0 KB，2.3s）"
        ],
        "highlights_en": [
            "First South Asian / Indian institutional template in the collection",
            "Supports both full dissertations and synopsis mode with custom iitd.bst",
            "Clean 9-file source (59.6 KB) with balanced cover placeholder spacing",
            "Fast pdfLaTeX build (rc=0, 16 pages, 215.0 KB, 2.3s)"
        ],
        "options_table": [
            ("PhD / MS / MTech / BTech / Dual", "学位选项", "Other", "自动生成对应学位标题页与证书页"),
            ("synopsis", "文档形态", "关闭", "切换为 article 基类以生成论文摘要"),
            ("iitd.bst", "文献样式", "-", "按 IIT Delhi 格式排布 BibTeX 参考文献")
        ],
        "ai_tips_zh": [
            "使用 Other 选项时务必通过 \\program{...} 指定自定义学位名称。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字；已为封面占位框增加 0.25in 间距避免紧贴院系名。"
        ],
    },
    {
        "id": "posters/oist-poster",
        "category": "posters", "slug": "oist-poster",
        "name_zh": "日本冲绳科学技术大学院大学 OIST 四栏横版 baposter 海报（无徽标版）",
        "name_en": "OIST 4-Column Landscape baposter Template (Japan, Logo-Free)",
        "tagline_zh": "MIT 日本高校绯红圆角渐变头 A0 横版网格海报（Palatino 字体）",
        "tagline_en": "MIT Japanese university 4-col landscape A0 baposter with crimson rounded headers",
        "description_zh": "源自日本冲绳科学技术大学院大学（OIST）官方海报仓库的 Baposter 2 四栏横版模板（oist/LaTeX-template-OIST-posters，MIT 协议）。采用白底绯红圆角渐变标题栏与 Palatino 衬线字体，网格跨栏（span）与底端对齐（bottomaligned）简洁清晰。本仓库仅收录纯源码 5 个文件（53.4 KB），移除 28 MB 示例位图与校徽并替换为轻量占位框。",
        "description_en": "Clean 4-column landscape A0 academic poster extracted from OIST Japan's official poster repository (MIT, Baposter 2). Features crimson-accented rounded-right box headers, Palatino typography, and grid spanning. Excluded 28 MB of sample rasters and logos for a crisp 5-file source.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Jeremie Gillet (OIST)", "upstream_url": "https://github.com/oist/LaTeX-template-OIST-posters", "stars": 0,
        "entry": "Poster_Template.tex", "cls_file": "baposter.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf Poster_Template.tex", "manual_cmd": "pdflatex Poster_Template.tex && bibtex Poster_Template && pdflatex Poster_Template && pdflatex Poster_Template",
        "compile_status": "verified",
        "tags": ["海报", "日本", "baposter", "MIT", "无校徽"],
        "highlights_zh": [
            "补齐日本高校 A0 横版网格学术海报代表作（OIST 绯红视觉）",
            "灵活演示跨栏（span=3）与 bottomaligned 等高对齐技巧",
            "精简剥离 28 MB 示例大图与校徽，仅 5 个纯源码文件（53.4 KB）",
            "pdfLaTeX 干净编译（rc=0，1 页，51.4 KB，7.7s）"
        ],
        "highlights_en": [
            "Adds a Japanese institutional A0 landscape baposter layout",
            "Demonstrates multi-column spanning and bottomaligned box alignment",
            "Stripped 28 MB sample images and logos to a 5-file pure source (53.4 KB)",
            "Clean pdfLaTeX build (rc=0, 1 page, 51.4 KB, 7.7s)"
        ],
        "options_table": [
            ("columns", "网格列数", "4", "baposter 最多支持 6 列"),
            ("OIST", "主题色", "#C80019", "可在 Poster_Template.tex 顶部自由替换色值"),
            ("baposter.cls", "海报文档类", "-", "内置网格定位、圆角边框与渐变标题栏")
        ],
        "ai_tips_zh": [
            "如需切换竖版 A0，修改 \\documentclass 中的 landscape 为 portrait 并调整列数。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字；已清理 UPSTREAM_README.md 中的个人邮箱。"
        ],
    },
    {
        "id": "notes/lecture-note-subfiles",
        "category": "notes", "slug": "lecture-note-subfiles",
        "name_zh": "模块化 subfiles 课程讲义模板（含 3D pgfplots 曲面图）",
        "name_en": "Modular subfiles Lecture Notes Template with 3D pgfplots Surface",
        "tagline_zh": "MIT 土耳其 METU 物理系风格，支持章节独立编译与分离坐标轴 3D 绘图",
        "tagline_en": "MIT KOMA-Script + subfiles modular notes with detached-axis 3D pgfplots",
        "description_zh": "基于 scrartcl 与 subfiles 的轻量模块化课程讲义模板（kurabirko/latex-lecture-note-template，MIT 协议，源于土耳其 METU 物理系）。将封面、目录、各节及图表 assets 彻底拆分，支持多人协同与单节独立编译；内置分离式三维坐标轴（range3frame）pgfplots 曲面图示例。本仓库修复了主入口缺少封面宏定义导致的编译报错。",
        "description_en": "Ultra-light modular lecture notes built on scrartcl and subfiles (MIT, METU Physics style). Separates cover, TOC, sections, and TikZ/table assets for collaborative or standalone compilation. Includes a detached-axis 3D pgfplots surface example and fixes missing root cover macros.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Utku Birkan", "upstream_url": "https://github.com/kurabirko/latex-lecture-note-template", "stars": 0,
        "entry": "main.tex", "cls_file": "lecturenote.cls (scrartcl)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["笔记", "讲义", "subfiles", "pgfplots", "土耳其", "MIT"],
        "highlights_zh": [
            "演示 KOMA-Script + subfiles 多级目录协作与资产分离架构",
            "内含精致的 range3frame 分离坐标轴 3D pgfplots 曲面图代码",
            "极其轻巧，14 个纯源码文件仅 7.7 KB",
            "修复主文档封面宏缺失后 pdfLaTeX 干净编译（rc=0，4 页，202.0 KB）"
        ],
        "highlights_en": [
            "Clean KOMA-Script + subfiles hierarchy with separated assets",
            "Includes a striking range3frame detached-axis 3D pgfplots surface",
            "Featherweight 14-file pure source (7.7 KB)",
            "Clean pdfLaTeX build after fixing root cover macros (rc=0, 4 pages, 202.0 KB)"
        ],
        "options_table": [
            ("lecturenote.cls", "主文档类", "-", "基于 scrartcl，集成 mathtools/tikz/pgfplots/subfiles"),
            ("lecturenotePrint.cls", "打印样式", "-", "可选打印精简文档类变体"),
            ("tex/section01/sub03/assets/plot1.tex", "3D 绘图", "-", "可复用的分离坐标轴曲面图示例")
        ],
        "ai_tips_zh": [
            "新增章节时参照 tex/section01 复制目录并在 main.tex 中添加 \\subfile{}。"
        ],
        "troubleshooting_zh": [
            "已在 main.tex 补全 \\courseName 等宏并将 tex/cover.tex 改为 \\providecommand，主文件与单节均可编译。"
        ],
    },
    {
        "id": "books/subook",
        "category": "books", "slug": "subook",
        "name_zh": "SuBook 牛津风格宽边注教材与专著文档类",
        "name_en": "SuBook Oxford-Style Margin-Note Textbook & Book Class",
        "tagline_zh": "LPPL-1.3c 教材代表作，支持分部自动变色章徽、1.5 栏旁注、通栏图表与多彩定理框",
        "tagline_en": "LPPL-1.3c textbook class with part-colored chapter badges, sidenotes, and theorem boxes",
        "description_zh": "由 Changxing Su 开发的精致教材、讲义与专著文档类（ChangxingSu/subook，LPPL-1.3c 协议）。特色包括牛津大学出版社风格圆角章徽（随 Part 自动切换绯红/紫红等主色）、右侧本章导读、宽边注/旁注（sidenote/marginnote/marginfigure）、跨栏 fullpage 环境以及成套彩色定理/定义/备注框。本仓库已移除未引用的 README 截图目录，将双缝干涉矢量图迁至 images/ 并用 mwe 占位图替代其余示例位图，同时为 DejaVu Sans Mono 增加可移植回退。",
        "description_en": "Polished textbook, monograph, and lecture-note class by Changxing Su (LPPL-1.3c). Features Oxford-style rounded chapter badges that shift color per Part, margin mini-TOCs, rich sidenotes/marginnotes/marginfigures, a full-width page environment, and colorful theorem/definition/remark boxes. Stripped unused README screenshots, relocated f08Young.pdf to images/, replaced sample rasters with mwe placeholders, and added a portable fallback for DejaVu Sans Mono.",
        "lang": "en", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Changxing Su", "upstream_url": "https://github.com/ChangxingSu/subook", "stars": 0,
        "entry": "subook.tex", "cls_file": "subook.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex subook.tex", "manual_cmd": "xelatex subook.tex && biber subook && xelatex subook.tex && xelatex subook.tex",
        "compile_status": "verified",
        "tags": ["书籍", "教材", "边注", "定理框", "LPPL-1.3c"],
        "highlights_zh": [
            "补强最稀缺的 books（教材/专著）分类，排版辨识度极高",
            "牛津风格圆角章徽随 Part 自动变色，自带边栏本章导读",
            "内置 sidenote/marginnote/fullpage 及成套 amsthm + tcolorbox 环境",
            "XeLaTeX 干净编译（rc=0，29 页，212.1 KB，32.1s）"
        ],
        "highlights_en": [
            "Strengthens the underrepresented books category with distinctive editorial polish",
            "Oxford-style rounded chapter badges shift hue automatically across Parts",
            "Rich sidenote, marginnote, fullpage, and colored theorem/definition/remark environments",
            "Clean XeLaTeX build (rc=0, 29 pages, 212.1 KB, 32.1s)"
        ],
        "options_table": [
            ("Partcolor", "分部主色", "按 Part 切换", "在 subook.tex 中自定义各部主题色（红/蓝/紫/黄/棕）"),
            ("subook.cls", "主文档类", "-", "已为 DejaVu Sans Mono 添加 \\IfFontExistsTF 回退"),
            ("fullpage", "通栏环境", "-", "将公式或大图横跨正文栏与边注栏排版")
        ],
        "ai_tips_zh": [
            "启用中文正文时取消 subook.tex 中 \\usepackage{ctex} 注释并配置可用 CJK 字体。"
        ],
        "troubleshooting_zh": [
            "按 LPPL-1.3c 要求记录本地修改：subook.cls 第 76 行增加 DejaVu Sans Mono 缺失回退，章节内示例 PNG 替换为 mwe example-image-a/b/c，f08Young.pdf 迁至 images/。"
        ],
    },
    {
        "id": "thesis/naist-thesis",
        "category": "thesis", "slug": "naist-thesis",
        "name_zh": "日本奈良先端科学技术大学院大学 NAIST 英文学位论文模板",
        "name_en": "NAIST Graduate School of Information Science Thesis Template (Japan)",
        "tagline_zh": "MIT 日本高校极简 KOMA-Script 博士/硕士论文纯源码架构（15 KB）",
        "tagline_en": "MIT Japanese university minimalist KOMA-Script thesis template (15 KB)",
        "description_zh": "面向日本奈良先端科学技术大学院大学（NAIST）情报科学研究科博士/硕士论文的英文模板（kmiya/naist-thesis-tmpl-en，MIT 协议）。完全基于标准 KOMA-Script（scrreprt）与模块化 .tex 文件构建，不依赖定制 .sty 宏包，易于阅读与按学校规范快速魔改。内置封面、委员会页、英文摘要、目录、图表清单、分章与论文列表。",
        "description_en": "Clean English doctoral/master's thesis template for NAIST Graduate School of Information Science in Japan (MIT). Built purely on KOMA-Script scrreprt and modular .tex files without opaque custom .sty wrappers, making it effortless to read and customize. Includes title, committee page, abstract, TOC, LOF, chapters, and publication list.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Kazuki Miyahara", "upstream_url": "https://github.com/kmiya/naist-thesis-tmpl-en", "stars": 0,
        "entry": "thesis.tex", "cls_file": "scrreprt (KOMA-Script)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf thesis.tex", "manual_cmd": "pdflatex thesis.tex && pdflatex thesis.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "日本", "NAIST", "KOMA-Script", "MIT"],
        "highlights_zh": [
            "补齐日本奈良先端大（NAIST）英文学位论文模板",
            "零定制 .sty 黑盒，纯 scrreprt + 清晰分文件目录结构",
            "极致轻量，15 个纯源码文件仅 15.0 KB",
            "pdfLaTeX 干净编译（rc=0，14 页，128.5 KB，12.9s）"
        ],
        "highlights_en": [
            "Adds NAIST Japan English thesis formatting to the collection",
            "Pure scrreprt + modular .tex files with zero opaque custom .sty wrappers",
            "Ultra-lightweight 15-file pure source (15.0 KB)",
            "Clean pdfLaTeX build (rc=0, 14 pages, 128.5 KB, 12.9s)"
        ],
        "options_table": [
            ("tex/personal_setting.tex", "个人信息", "-", "集中填写论文类型、学位、专业、标题、作者与摘要"),
            ("tex/setting.tex", "版式与宏", "-", "配置 KOMA-Script 边距、hyperref 与交叉引用短宏"),
            ("tex/cmembers.tex", "答辩委员会", "-", "配置导师与审查委员表格")
        ],
        "ai_tips_zh": [
            "如需目录页包含目录自身，按上游 FAQ 将 tocbibind 的 nottoc 选项移除。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "thesis/ummto-thesis",
        "category": "thesis", "slug": "ummto-thesis",
        "name_zh": "阿尔及利亚 UMMTO 法语硕士论文模板（Memoire de Master，无校徽版）",
        "name_en": "UMMTO Algeria French Master's Thesis Template (Logo-Free)",
        "tagline_zh": "MIT 库内首个北非/马格里布及法语学位论文模板，含双语摘要、委员会页与法语 IEEE 样式",
        "tagline_en": "MIT first North African / Maghreb French memoire template with bilingual abstracts & IEEE-fr",
        "description_zh": "库内第二个非洲国家（阿尔及利亚/北非）及首个法语硕士毕业论文（Memoire de Master）模板（samysadi/ummto-latex，上游 README 明确声明 MIT 协议），面向提济乌祖莫鲁德·马梅里大学（UMMTO）计算机系。采用 XeLaTeX + polyglossia（法英双语），涵盖委员会封面、致谢、法英双语摘要、分部/分章、附录、缩略语表与本地化法语 IEEEtranS-fr.bst 参考文献样式。本仓库已移除校徽与本地重复字体文件、修复封面 tcolorbox 缺逗号与参考文献路径，并以 mwe 占位图替换示例 EPS。",
        "description_en": "Second African country (Algeria / Maghreb) and first French Master's thesis (Memoire) template in the hub (MIT declared in upstream README). Built on XeLaTeX + polyglossia (French/English) with jury cover, bilingual abstracts, parts/chapters, appendices, acronyms, and localized IEEEtranS-fr.bst. Removed logo and bundled duplicate math font, replaced sample EPS with mwe, and fixed a cover box comma and bibliography path.",
        "lang": "fr", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Samy Sadi", "upstream_url": "https://github.com/samysadi/ummto-latex", "stars": 0,
        "entry": "main.tex", "cls_file": "book + preamble/preamble.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "法语", "阿尔及利亚", "非洲", "北非", "MIT", "无校徽"],
        "highlights_zh": [
            "实现北非/马格里布高校与法语 Memoire 学位论文零的突破",
            "内置法英双语 polyglossia、答辩委员会封面与法语 IEEEtranS-fr.bst",
            "修复上游封面 tcolorbox 语法缺逗号与 BibTeX 路径，引用完整解析（[1]/[2]）",
            "XeLaTeX 干净编译（rc=0，47 页，141.7 KB，16.6s）"
        ],
        "highlights_en": [
            "Expands African coverage to North Africa / Maghreb and adds French Memoire layout",
            "Includes bilingual polyglossia, jury cover page, and localized IEEEtranS-fr.bst",
            "Fixes upstream cover box comma and bibliography path so all citations resolve cleanly",
            "Clean XeLaTeX build (rc=0, 47 pages, 141.7 KB, 16.6s)"
        ],
        "options_table": [
            ("frontmatter/definitions.tex", "论文元数据", "-", "集中定义法英标题、关键词、作者、导师与答辩日期"),
            ("frontmatter/title-page.tex", "答辩封面", "-", "已将 univ-logo.png 替换为规整占位框"),
            ("preamble/IEEEtranS-fr.bst", "法语文献样式", "-", "本地化法语排序型 IEEE 参考文献样式")
        ],
        "ai_tips_zh": [
            "正式使用独立 outdir 构建时，建议设置 BSTINPUTS 与 BIBINPUTS 指向模板根目录以便 BibTeX 读取 preamble/IEEEtranS-fr.bst。"
        ],
        "troubleshooting_zh": [
            "已修复上游 title-page.tex 的 outer arc=4pt 缺少逗号问题，并为 Latin Modern / EB Garamond 增加 \\IfFontExistsTF 回退。"
        ],
    },
    {
        "id": "papers/rebuttal-starter",
        "category": "papers", "slug": "rebuttal-starter",
        "name_zh": "克制风零蓝链接审稿逐点回复信模板（2026 MIT）",
        "name_en": "Restrained Zero-Blue Point-by-Point Rebuttal Starter (2026 MIT)",
        "tagline_zh": "MIT 2026 单文件审稿回复信，首屏编辑汇总三线表 + 砖红修订高亮，零脆弱宏包依赖",
        "tagline_en": "MIT 2026 single-file rebuttal starter with editor summary table and brick-red diffs",
        "description_zh": "极简克制风格的期刊/顶会大修逐点回复信模板（alcyonecraft/latex-rebuttal-starter，MIT 协议，2026）。开篇即提供 15 秒速览编辑汇总三线表（booktabs），审稿意见框仅用标准 xcolor+colortbl 绘制左侧深灰竖条（无需 tcolorbox/framed），修订摘录以克制砖红（#9E2A2B）高亮且全篇超链接无刺眼蓝框。仅 3 个纯源码文件（9.4 KB），开箱即用。",
        "description_en": "Restrained, zero-blue point-by-point peer-review response letter (MIT, 2026). Opens with a concise 15-second editor summary booktabs table, neutral-gray left-bordered reviewer boxes built with xcolor + colortbl (zero extra frame dependencies), and subtle dark brick-red diff highlighting. Clean 3-file source (9.4 KB).",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Alcyone (alcyonecraft)", "upstream_url": "https://github.com/alcyonecraft/latex-rebuttal-starter", "stars": 0,
        "entry": "rebuttal_starter.tex", "cls_file": "article", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf rebuttal_starter.tex", "manual_cmd": "pdflatex rebuttal_starter.tex",
        "compile_status": "verified",
        "tags": ["审稿回复", "论文", "Rebuttal", "MIT", "极简"],
        "highlights_zh": [
            "区别于现有 review-response（多色长篇）与 review-reply（无汇总表），主打编辑速览三线表",
            "零 tcolorbox/framed 脆弱依赖，仅需基础 colortbl/booktabs/xcolor",
            "全篇克制砖红修订标记 + hidelinks 无刺眼边框，打印友好",
            "pdfLaTeX 极速编译（rc=0，2 页，148.0 KB，3.1s）"
        ],
        "highlights_en": [
            "Distinctive editor-first booktabs summary table contrasting existing rebuttal templates",
            "Zero fragile frame packages; relies only on standard xcolor, colortbl, and booktabs",
            "Print-friendly brick-red diff highlighting with hidden link borders",
            "Fast pdfLaTeX build (rc=0, 2 pages, 148.0 KB, 3.1s)"
        ],
        "options_table": [
            ("\\reviewercomment{ID}{...}", "意见框", "-", "生成左侧深灰竖条的审稿意见区块"),
            ("\\revdiff{...}", "修订高亮", "#9E2A2B", "单行切换修订摘录砖红高亮色")
        ],
        "ai_tips_zh": [
            "提交期刊系统前可将 \\revdiff 改为纯黑或保留砖红，并在汇总表中同步更新页码与行号。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "diagrams/tikz-cd",
        "category": "diagrams", "slug": "tikz-cd",
        "name_zh": "tikz-cd 数学交换图权威示例与源码手册",
        "name_en": "tikz-cd Commutative Diagrams Canonical Source & Examples",
        "tagline_zh": "LPPL-1.3+ 数学绘图经典，涵盖拉回/推出、正合列、二维弯箭与三维纤维丛立方体",
        "tagline_en": "LPPL-1.3+ canonical commutative diagram source with pullbacks, bundles, and arrow tips",
        "description_zh": "由 Augusto Stoffel 维护的 tikz-cd 官方源码与完整示例手册（astoff/tikz-cd，LPPL-1.3+ 协议）。覆盖代数拓扑、范畴论与微分几何高频交换图：拉回/推出、Seifert-van Kampen 图、各类钩箭/双箭/虚箭、交叉线自动留白（crossing over）与三维纤维丛立方体，源码与渲染图左右对照，适合作为科研绘图直接抄改范例库。",
        "description_en": "Canonical source and example manual for tikz-cd by Augusto Stoffel (LPPL-1.3+). Showcases pullbacks, pushouts, exact sequences, arrow tip catalogs, curved 2-morphisms, crossing-over clearance, and 3D fiber bundle cubes side-by-side with exact LaTeX snippets.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3+", "origin": "github",
        "author": "Augusto Stoffel", "upstream_url": "https://github.com/astoff/tikz-cd", "stars": 0,
        "entry": "tikz-cd-doc.tex", "cls_file": "ltxdoc + tikz-cd.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf tikz-cd-doc.tex", "manual_cmd": "pdflatex tikz-cd-doc.tex && pdflatex tikz-cd-doc.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "TikZ", "交换图", "数学", "LPPL-1.3+"],
        "highlights_zh": [
            "补强 diagrams 分类的纯数学交换图细分领域（区别于神经网络/物理图）",
            "18 页源码与图例并排对照，附完整箭头样式速查表与测试集",
            "纯文本 7 个文件（99.9 KB），无任何外部位图依赖",
            "pdfLaTeX 干净编译（rc=0，18 页，355.8 KB，20.4s）"
        ],
        "highlights_en": [
            "Adds canonical category-theory and topology commutative diagrams to diagrams/",
            "18-page side-by-side snippet gallery with arrow tip catalogs and test suites",
            "Pure 7-file source (99.9 KB) with zero external bitmap assets",
            "Clean pdfLaTeX build (rc=0, 18 pages, 355.8 KB, 20.4s)"
        ],
        "options_table": [
            ("tikz-cd.sty", "宏包入口", "v1.0", "加载 TikZ 与 commutative diagrams 库"),
            ("tikz-cd-doc.tex", "示例手册", "-", "含拉回、推出、三维立方体与自定义样式完整源码"),
            ("tests/", "测试集", "-", "覆盖 LaTeX / Plain TeX / ConTeXt 三种用法")
        ],
        "ai_tips_zh": [
            "在 Beamer frame 内使用 tikzcd 时记得添加 [fragile] 选项或启用 ampersand replacement。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "notes/research-logbook",
        "category": "notes", "slug": "research-logbook",
        "name_zh": "可复现科研实验日志模板（Research Diary）",
        "name_en": "Reproducible Research Logbook & Experiment Diary Template",
        "tagline_zh": "MIT 计算机/机器学习实验记录本，含日期页眉、开关式 TikZ/代码/算法与提示框",
        "tagline_en": "MIT ML/CS research diary with date headers, toggleable TikZ/listings/algorithms, and tip boxes",
        "description_zh": "面向机器学习与工程实验日常记录的 LaTeX 研究日志模板（JJGO/research-logbook，MIT 协议）。通过 \\LISTINGStrue / \\ALGORITHMStrue / \\TiKZtrue 布尔开关按需加速编译；内置蓝框提示/警告环境、内置 TikZ 神经网络示意图、多图对比、混杂矩阵表格、文献引用与待办清单。本仓库已移除校徽与示例位图（替换为 mwe 占位图与轻量占位框），仅 5 个纯源码文件（30.7 KB）。",
        "description_en": "Clean research diary and experiment logbook template geared toward CS/ML labs (MIT). Features compile-speed boolean toggles for listings, algorithms, and TikZ, shaded tip/callouts, built-in TikZ neural network diagram, experiment tracking, tables, and TODO logs. Stripped logo and sample PNGs in favor of mwe placeholders (5 clean files, 30.7 KB).",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Jose Javier Gonzalez", "upstream_url": "https://github.com/JJGO/research-logbook", "stars": 0,
        "entry": "logbook.tex", "cls_file": "article + researchdiary_config.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf logbook.tex", "manual_cmd": "pdflatex logbook.tex && bibtex logbook && pdflatex logbook.tex && pdflatex logbook.tex",
        "compile_status": "verified",
        "tags": ["笔记", "实验记录", "科研日志", "机器学习", "MIT"],
        "highlights_zh": [
            "补强实用稀缺的科研实验记录/日志本场景（与现有 notes/project-logbook 风格互补）",
            "提供 listings / algorithms / TikZ 编译开关与日期自动页眉",
            "零外部位图依赖，仅 5 个纯源码文件（30.7 KB）",
            "pdfLaTeX 干净编译（rc=0，10 页，349.5 KB）"
        ],
        "highlights_en": [
            "Expands lab-notebook coverage alongside notes/project-logbook",
            "Boolean toggles for fast incremental compilation with auto-dated headers",
            "Zero external bitmap dependencies (5 clean files, 30.7 KB)",
            "Clean pdfLaTeX build (rc=0, 10 pages, 349.5 KB)"
        ],
        "options_table": [
            ("researchdiary_config.tex", "配置核心", "-", "定义页眉、tip 环境、颜色与编译开关"),
            ("\\LISTINGStrue / \\TiKZtrue", "加速开关", "开启", "日常记录可关闭不需要的重型模块")
        ],
        "ai_tips_zh": [
            "按周/按实验复制 section 即可持续累积成整学期可检索的实验记录 PDF。"
        ],
        "troubleshooting_zh": [
            "已修复首页 \\userName 与后续单词粘连的微距问题，并将示例 PNG 替换为内置 example-image-a/b/c。"
        ],
    },
    {
        "id": "posters/ucla-poster",
        "category": "posters", "slug": "ucla-poster",
        "name_zh": "加州大学洛杉矶分校 UCLA 晴空蓝白卡片学术海报（无校徽版）",
        "name_en": "UCLA Sky-Blue White-Card beamerposter Theme (Logo-Free)",
        "tagline_zh": "MIT 北美高校独立 beamerposter 主题（非 I6pd2 分支），高对比蓝金白卡片网格",
        "tagline_en": "MIT standalone UCLA beamerposter theme with crisp sky-blue backdrop and gold rule",
        "description_zh": "面向加州大学洛杉矶分校（UCLA）的简洁独立 beamerposter 学术海报主题（wusunlab/beamerposter-ucla，MIT 协议，非常见 I6pd2 换皮分支）。采用标志性 UCLA 蓝页眉/页脚、明黄分隔细线、淡蓝浅底与高对比纯白内容卡，层次通透清爽。本仓库已移除 logo-ucla-white.pdf 校徽并替换为轻量占位框，仅 5 个纯源码文件（9.2 KB）。",
        "description_en": "Clean standalone UCLA beamerposter theme (MIT, independent of I6pd2 forks). Pairs classic UCLA blue headers/footers and a slim gold accent rule with crisp white content cards on a soft pale-blue canvas. Removed logo-ucla-white.pdf for a tiny 5-file logo-free source (9.2 KB).",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Wu Sun", "upstream_url": "https://github.com/wusunlab/beamerposter-ucla", "stars": 0,
        "entry": "example.tex", "cls_file": "beamerposter + beamerthemeucla.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["海报", "美国", "UCLA", "beamerposter", "MIT", "无校徽"],
        "highlights_zh": [
            "独立编写的 beamerposter 配色与布局（非 I6pd2 换校名分支）",
            "淡蓝背景衬托纯白内容卡与明黄细线，远距投影/展板可读性佳",
            "极致精简，5 个纯源码文件仅 9.2 KB",
            "pdfLaTeX 干净编译（rc=0，1 页，80.0 KB，6.4s）"
        ],
        "highlights_en": [
            "Independently authored UCLA beamerposter theme (not an I6pd2 rebrand)",
            "High-legibility white cards on pale-blue backdrop with crisp gold accent line",
            "Ultra-light 5-file pure source (9.2 KB)",
            "Clean pdfLaTeX build (rc=0, 1 page, 80.0 KB, 6.4s)"
        ],
        "options_table": [
            ("beamercolorthemeucla.sty", "配色定义", "-", "集中管理 uclaBlue / uclaGold / uclaLightestBlue2"),
            ("beamerthemeucla.sty", "布局样式", "-", "配置页眉徽标占位、区块圆角与页脚")
        ],
        "ai_tips_zh": [
            "按会议要求调整 \\usepackage[size=a0,orientation=landscape,scale=1.4]{beamerposter} 参数即可切换尺寸与字号。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "slides/epfl-beamer",
        "category": "slides", "slug": "epfl-beamer",
        "name_zh": "瑞士洛桑联邦理工 EPFL 现代极简 Beamer 主题（2026 MIT，无校徽版）",
        "name_en": "EPFL Modern Asymmetric Beamer Theme (Switzerland, 2026 MIT, Logo-Free)",
        "tagline_zh": "MIT 2026 瑞士高校设计代表作，非对称红灰封面、顶部同行标题与极简页脚进度点",
        "tagline_en": "MIT 2026 Swiss modernist EPFL Beamer theme with asymmetric red/charcoal cover",
        "description_zh": "遵循瑞士洛桑联邦理工学院（EPFL）2019 视觉规范的 2026 新版 Beamer 主题（jupall/EPFLtemplate，MIT 协议）。采用极具瑞士现代主义美感的非对称 EPFL 红主块 + 深炭灰副标题块封面、极简同行标题栏、极细页脚与清晰三线表样式。本仓库已移除校徽图片、个人照片与 README 截图（改用轻量 LOGO 占位框与 mwe 占位图），并修复了样式内 EPFLRed 色值大小写一致性。",
        "description_en": "Modern 2026 EPFL Beamer theme inspired by EPFL's Swiss visual identity (MIT). Features an iconic asymmetric red/charcoal title layout, crisp inline header typography, clean booktabs tables, and minimal slide progress dot. Removed logos, personal photos, and preview snapshots in favor of clean LOGO boxes and mwe placeholders.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Julien Pallage", "upstream_url": "https://github.com/jupall/EPFLtemplate", "stars": 0,
        "entry": "main.tex", "cls_file": "beamer + beamerthemeEPFL.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && bibtex main && xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "瑞士", "欧洲", "EPFL", "MIT", "无校徽"],
        "highlights_zh": [
            "新增瑞士洛桑联邦理工（EPFL）2026 现代极简视觉方案",
            "模块化拆分为 color / inner / outer / main 四个样式文件",
            "仅 8 个纯源码文件（50.1 KB），零外部位图依赖",
            "XeLaTeX 干净编译（rc=0，30 页，124.6 KB，15.6s）"
        ],
        "highlights_en": [
            "Adds 2026 Swiss modernist EPFL Beamer design to slides/",
            "Cleanly modularized into color, inner, outer, and theme style files",
            "Pure 8-file source (50.1 KB) with zero external bitmap dependencies",
            "Clean XeLaTeX build (rc=0, 30 pages, 124.6 KB, 15.6s)"
        ],
        "options_table": [
            ("beamercolorthemeEPFL.sty", "配色", "-", "定义 EPFLRed / EPFLDarkGray / EPFLTeal 等标准色"),
            ("beamerinnerthemeEPFL.sty", "封面与区块", "-", "已将校徽替换为空白 LOGO 占位框"),
            ("beamerouterthemeEPFL.sty", "页眉页脚", "-", "极简同行标题栏、页码与进度点")
        ],
        "ai_tips_zh": [
            "正式汇报如需使用背景图封面（Style B），请在 main.tex 传入获授权图片路径。"
        ],
        "troubleshooting_zh": [
            "已将 inner/outer 样式中的 epflred 修正为与配色表一致的 EPFLRed，example-image 去除冗余后缀。"
        ],
    },
    {
        "id": "homework-exams/erc-grant",
        "category": "homework-exams", "slug": "erc-grant",
        "name_zh": "欧盟研究理事会 ERC 基金申请书模板（Part B1 + B2）",
        "name_en": "European Research Council (ERC) Grant Proposal Template (Part B1 & B2)",
        "tagline_zh": "LPPL-1.3c 欧洲旗舰基金模板，含 B1 个人履历/摘要与 B2 spreadtab 自动求和预算表及甘特图",
        "tagline_en": "LPPL-1.3c EU ERC proposal template with B1 CV/synopsis and B2 auto-sum spreadtab budget",
        "description_zh": "源自 Pierre Senellart 的欧盟研究理事会（ERC Consolidator）基金申请书模板（PierreSenellart/erc-latex-template，LPPL-1.3c 协议）。清晰拆分为 Part B1（扩展摘要、PI 履历、在研项目表与前期成果）和 Part B2（科学方案、自动求和 spreadtab 欧元预算表与 pgfgantt 甘特图），与库内 nsfc-application 形成中欧基金双壁互补。",
        "description_en": "EU European Research Council (ERC) Consolidator grant proposal template by Pierre Senellart (LPPL-1.3c). Separates Part B1 (synopsis, PI CV, ongoing projects, track record) and Part B2 (methodology, auto-calculating spreadtab EUR budget table, and pgfgantt chart), complementing nsfc-application.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Pierre Senellart", "upstream_url": "https://github.com/PierreSenellart/erc-latex-template", "stars": 0,
        "entry": "part-B1/erc-B1.tex", "cls_file": "erc.cls + erc-B1.cls / erc-B2.cls", "work_dir": "part-B1",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf erc-B1.tex", "manual_cmd": "pdflatex erc-B1.tex && biber erc-B1 && pdflatex erc-B1.tex && pdflatex erc-B1.tex",
        "compile_status": "verified",
        "tags": ["基金", "ERC", "欧洲", "预算表", "甘特图", "LPPL-1.3c"],
        "highlights_zh": [
            "补齐欧盟/国际大型科研基金申请书空白（与国自然 nsfc-application 互补）",
            "Part B2 内置 spreadtab 欧元自动汇总预算表与 pgfgantt 进度甘特图",
            "迁移 orcid.pdf 至 images/，修复 TL2025 \\FPmessagesfalse 兼容性",
            "pdfLaTeX 双部分干净编译（B1 rc=0 5 页 / B2 rc=0 2 页）"
        ],
        "highlights_en": [
            "Fills major international research grant gap alongside nsfc-application",
            "Part B2 features auto-calculating spreadtab EUR budget and pgfgantt timeline",
            "Relocated orcid.pdf to images/ and removed obsolete TL2025 \\FPmessagesfalse",
            "Both parts compile cleanly with pdfLaTeX (B1 5p / B2 2p, rc=0)"
        ],
        "options_table": [
            ("part-B1/erc-B1.tex", "Part B1 入口", "-", "封面、扩展摘要、CV、在研项目与前期成果"),
            ("part-B2/erc-B2.tex", "Part B2 入口", "-", "科学方案、spreadtab 预算表与 pgfgantt 甘特图"),
            ("erc-common.tex", "公共配置", "-", "集中维护 PI 姓名、缩写、标题与参考文献设置")
        ],
        "ai_tips_zh": [
            "编译 Part B1/B2 时请在各自子目录运行（或设置 TEXINPUTS/BIBINPUTS 指向根目录），并按最新年份资助指南核对页数与字号限制。"
        ],
        "troubleshooting_zh": [
            "已修复 part-B1/parts/cv.tex 中 orcid 相对路径，并注释 TL2025 已移除的 \\FPmessagesfalse。"
        ],
    },
    {
        "id": "homework-exams/exam-template",
        "category": "homework-exams", "slug": "exam-template",
        "name_zh": "简洁高校课程考试卷文档类（含诚信声明、公式表与作答框）",
        "name_en": "Clean University Exam Paper Class with Honor Code & Boxed Questions",
        "tagline_zh": "MIT 极简 12 KB 试卷文档类，自带封面诚信声明、考试说明、公式附录页与带框答题区",
        "tagline_en": "MIT minimalist 12 KB exam class with honor code, formula sheet, and boxed workspaces",
        "description_zh": "专为高校期中/期末笔试试卷设计的轻量自定义文档类（lowrank/exam-template，MIT 协议）。仅 5 个纯源码文件（12.3 KB），开箱提供标准化封面（课程名、课号、日期时间、姓名栏、学术诚信声明与考场规则）、可拆卸公式参考页（formula.tex）、带分值标签与大面积留白作答框的题目环境（\\boxquestion）以及草稿页。",
        "description_en": "Lightweight custom university exam document class (MIT, 5 clean files, 12.3 KB). Provides a clean cover with student name line, honor code pledge, exam instructions, optional formula sheet, boxed point-labeled questions with generous writing space, and scratch paper.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Yimin Zhong", "upstream_url": "https://github.com/lowrank/exam-template", "stars": 0,
        "entry": "main.tex", "cls_file": "exam.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["试卷", "课程作业", "考试", "MIT", "极简"],
        "highlights_zh": [
            "补强英文大学期中/期末笔试试卷极简模板（与中文 exam-zh 互补）",
            "内置学术诚信声明、考场须知、公式页与带分值作答框",
            "仅 5 个纯源码文件（12.3 KB），零外部图像依赖",
            "pdfLaTeX 极速编译（rc=0，5 页，99.2 KB，2.9s）"
        ],
        "highlights_en": [
            "Clean English printable exam class complementing Chinese exam-zh",
            "Includes honor code, instructions, formula sheet, and boxed workspaces",
            "Ultra-clean 5-file pure source (12.3 KB) with zero external images",
            "Fast pdfLaTeX build (rc=0, 5 pages, 99.2 KB, 2.9s)"
        ],
        "options_table": [
            ("exam.cls", "试卷文档类", "-", "定义 \\cover、\\honorcode、examinfo 与 \\boxquestion"),
            ("formula.tex", "公式附录", "-", "可选附页，在 main.tex 注释即可移除")
        ],
        "ai_tips_zh": [
            "复制 \\boxquestion{题号}{分值}{内容} 即可快速编排整套闭卷/半开卷试卷。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "diagrams/tikz-optics",
        "category": "diagrams", "slug": "tikz-optics",
        "name_zh": "tikz-optics 物理光学实验光路矢量绘图库与手册",
        "name_en": "tikz-optics Physics Optical Bench Vector Library & Manual",
        "tagline_zh": "LPPL-1.3 物理科研绘图经典，内置激光器、透镜、面镜、棱镜、狭缝、偏振片与 CCD 元件",
        "tagline_en": "LPPL-1.3 optical setup library with lasers, lenses, mirrors, prisms, slits, and detectors",
        "description_zh": "由 Michel Fruchart 编写的物理光学实验光路 TikZ 库与英文示例手册（fruchart/tikz-optics，代码与文档均采用 LPPL-1.3 / GPL-2 或 GFDL 双许可，本仓库选用 LPPL-1.3）。涵盖 HeNe 激光分光/迈克耳孙干涉光路、棱镜/透镜色散、偏振片、狭缝、各类反射镜/球面镜与探测器锚点定位，图例与完整源码左右对照。",
        "description_en": "Vector TikZ library and English manual for physics optical setups by Michel Fruchart (dual-licensed; redistributed here under LPPL-1.3). Provides ready-to-use laser, lens, semi-transparent mirror, prism, slit, polarizer, and CCD sensor shapes with anchor guides and side-by-side code snippets.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3", "origin": "github",
        "author": "Michel Fruchart", "upstream_url": "https://github.com/fruchart/tikz-optics", "stars": 0,
        "entry": "doc/tikz-optics.en.tex", "cls_file": "tikzlibraryoptics.code.tex", "work_dir": "doc",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf tikz-optics.en.tex", "manual_cmd": "pdflatex tikz-optics.en.tex && pdflatex tikz-optics.en.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "物理", "光学", "TikZ", "LPPL-1.3"],
        "highlights_zh": [
            "补强物理实验/光学工程矢量光路绘图空白（激光、透镜、分光镜、CCD）",
            "34 页权威英文图例手册，左右对照展示光路图与源码及锚点",
            "纯文本 10 个文件（280.7 KB），无外部位图依赖",
            "修复 TL2025 fourier-orns \\danger 递归报错后 pdfLaTeX 干净编译（rc=0，34 页）"
        ],
        "highlights_en": [
            "Fills physics/optics experimental bench diagram gap (lasers, lenses, mirrors, CCD)",
            "34-page English manual with side-by-side rendered optics and exact TikZ code",
            "Pure 10-file source (280.7 KB) with zero external bitmap dependencies",
            "Clean pdfLaTeX build on TL2025 after fixing \\danger recursion (rc=0, 34 pages)"
        ],
        "options_table": [
            ("tikzlibraryoptics.code.tex", "核心库", "-", "提供 \\usetikzlibrary{optics} 全部光学元件形状"),
            ("doc/tikz-optics.en.tex", "英文手册", "-", "34 页光路示例与完整参数参考"),
            ("examples/minimal.tex", "最小示例", "-", "两行代码快速上手透镜与反射镜")
        ],
        "ai_tips_zh": [
            "在独立项目中使用时将 tikzlibraryoptics.code.tex 放入项目根目录或 TEXINPUTS 即可直接 \\usetikzlibrary{optics}。"
        ],
        "troubleshooting_zh": [
            "按 LPPL 记录本地修改：doc/tikz-optics.en.tex 中将与 TL2025 fourier-orns 递归冲突的 \\warning / \\danger 做了重定义与文本替换。"
        ],
    },
    {
        "id": "books/easybook",
        "category": "books", "slug": "easybook",
        "name_zh": "easybook 中文书籍与学位论文现代文档类（v2025ae）",
        "name_en": "easybook Modern Chinese Book & Thesis Class (v2025ae, LPPL-1.3c+)",
        "tagline_zh": "LPPL-1.3c+ 2025 新锐中文书类，内置 easybase 核心宏包、键值模块配置与双栏手册",
        "tagline_en": "LPPL-1.3c+ 2025 Chinese textbook & thesis class with key-value modules & cnltx manual",
        "description_zh": "由瞿毅维护的现代中文书籍、教材与学位论文文档类（texno3/easybook，v2025ae，LPPL-1.3c+ 协议）。基于 ctexbook 构建，通过统一 \\ctexset 键值接口按需配置字体、超链接、页眉页脚、定理（thmt/keytheorems）、参考文献（biblatex-gb7714）、边注与附录；另附兼容 elegantbook 样式的 eb-elegantbook.sty。本仓库已从 .ins/.dtx 解包生成 easybook.cls 并省略非 ASCII 旧版兼容目录。",
        "description_en": "Modern Chinese textbook, monograph, and thesis class by Qu Yi (v2025ae, LPPL-1.3c+). Built on ctexbook with unified key-value modules for fonts, headers/footers, theorems, gb7714 bibliography, margin notes, and appendices, plus an optional eb-elegantbook style layer. Unpacked easybook.cls from .ins/.dtx and omitted the legacy non-ASCII compat directory.",
        "lang": "zh", "engine": "XeLaTeX", "license": "LPPL-1.3c+", "origin": "github",
        "author": "Qu Yi", "upstream_url": "https://github.com/texno3/easybook", "stars": 0,
        "entry": "easybook.tex", "cls_file": "easybook.cls (from .dtx)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex easybook.tex", "manual_cmd": "xelatex easybook.tex && biber easybook && xelatex easybook.tex && xelatex easybook.tex",
        "compile_status": "verified",
        "tags": ["书籍", "教材", "中文", "学位论文", "LPPL-1.3c+"],
        "highlights_zh": [
            "补强 books 分类稀缺的 2025 新锐中文原创书籍文档类",
            "统一 \\ctexset 键值接口管理定理、图表题注、脚注、页眉与文献",
            "已从 easybook.ins 解包生成 easybook.cls，默认使用 Fandol 开源中文字体",
            "XeLaTeX 干净编译（rc=0，42 页，643.1 KB，52.8s）"
        ],
        "highlights_en": [
            "Adds a maintained 2025 Chinese book & thesis class to books/",
            "Unified key-value modules for theorems, captions, footnotes, headers, and refs",
            "Unpacked easybook.cls with portable Fandol CJK defaults",
            "Clean XeLaTeX build (rc=0, 42 pages, 643.1 KB, 52.8s)"
        ],
        "options_table": [
            ("easybook.cls", "主文档类", "v2025ae", "已从 easybook.dtx 解包就位"),
            ("eb-elegantbook/", "扩展样式", "-", "可选兼容 elegantbook 视觉风格的宏包"),
            ("cnltx-doc/", "手册依赖", "-", "编译 easybook.tex 42 页手册时需加入 TEXINPUTS")
        ],
        "ai_tips_zh": [
            "编写新书时直接使用 \\documentclass[fontset=fandol]{easybook}，无需加载 cnltx-doc 目录。"
        ],
        "troubleshooting_zh": [
            "编译 42 页手册时请设置 TEXINPUTS=.:./cnltx-doc: 与 BIBINPUTS=./cnltx-doc:。"
        ],
    },
    {
        "id": "resumes/azhar-resume",
        "category": "resumes", "slug": "azhar-resume",
        "name_zh": "现代双栏胶囊技能标签单页简历（2026 MIT，ATS 友好）",
        "name_en": "Modern 2-Column Pill-Badge ATS Resume (2026 MIT)",
        "tagline_zh": "MIT 2026 清爽青灰双栏 paracol 单页工程师简历，带圆角胶囊技能徽章",
        "tagline_en": "MIT 2026 teal/slate two-column paracol resume with rounded pill skill badges",
        "description_zh": "2026 年新版极简工程师单页简历模板（azhar-sayyad/resume-template，MIT 协议）。基于 paracol 实现清爽双栏比例布局，配合青灰配色与圆角胶囊技能标签（tcolorbox/TikZ 风格徽章），兼顾视觉层次与 ATS 文本解析友好度。仅 3 个纯源码文件（9.2 KB），全部联系信息均为 example.com 占位符。",
        "description_en": "Sleek 2026 one-page software engineer resume (MIT). Uses paracol for crisp asymmetric two-column balance paired with teal accents and rounded grey pill badges for technical skills. Ultra-clean 3-file pure source (9.2 KB) with safe placeholder contact info.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Azhar Sayyad", "upstream_url": "https://github.com/azhar-sayyad/resume-template", "stars": 0,
        "entry": "main.tex", "cls_file": "article + paracol", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["简历", "双栏", "ATS", "MIT", "极简"],
        "highlights_zh": [
            "区别于经典单栏工程师简历，采用清爽青灰双栏 + 胶囊技能标签",
            "文本层顺序清晰，兼容主流 ATS 解析",
            "仅 3 个纯源码文件（9.2 KB），零外部图像依赖",
            "pdfLaTeX 极速编译（rc=0，1 页，172.1 KB，4.5s）"
        ],
        "highlights_en": [
            "Fresh teal/slate two-column layout with pill-shaped skill badges",
            "Clean selectable text layer friendly to ATS parsers",
            "Tiny 3-file pure source (9.2 KB) with zero external images",
            "Fast pdfLaTeX build (rc=0, 1 page, 172.1 KB, 4.5s)"
        ],
        "options_table": [
            ("main.tex", "单文件入口", "-", "集中维护个人信息、配色、双栏内容与胶囊标签")
        ],
        "ai_tips_zh": [
            "使用 \\skilltag{...} 宏即可快速增删或重排技术栈胶囊徽章。"
        ],
        "troubleshooting_zh": [
            "已清理 UPSTREAM_README.md 中的 Emoji，默认编译零错误零缺字。"
        ],
    },
    {
        "id": "resumes/europasscv2025",
        "category": "resumes", "slug": "europasscv2025",
        "name_zh": "欧盟 Europass 2025 规范多语言简历（无徽标版）",
        "name_en": "Europass 2025 Multilingual EU CV Template (Logo-Free)",
        "tagline_zh": "LPPL-1.3c 欧洲申请标准简历，含 CEFR 语言能力网格、7 套配色与 5 国语言包",
        "tagline_en": "LPPL-1.3c European CV class with CEFR language grid, 7 color themes, and 5 locales",
        "description_zh": "面向欧洲高校与机构申请的 2025 新版 Europass 风格 LaTeX 简历文档类（Supercaly/europasscv2025，LPPL-1.3c 协议）。内置标准 CEFR 语言能力对照表（听/读/说/写）、7 套配色方案（colors/ecv_*.def）与英/德/匈/意/罗 5 套多语言本地化定义（locale/ecv_*.def）。本仓库启用内置 nologo 选项并移除官方徽标与头像 SVG。",
        "description_en": "2025 Europass-style CV class tailored for European academic and institutional applications (LPPL-1.3c). Includes the signature CEFR language skills grid, 7 color definitions, and 5 locale packs (EN/DE/HU/IT/RO). Enabled built-in nologo option and excluded bundled logo/avatar SVGs.",
        "lang": "en", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Supercaly", "upstream_url": "https://github.com/Supercaly/europasscv2025", "stars": 0,
        "entry": "europasscv2025_en.tex", "cls_file": "europasscv2025.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex europasscv2025_en.tex", "manual_cmd": "xelatex europasscv2025_en.tex",
        "compile_status": "verified",
        "tags": ["简历", "欧洲", "Europass", "多语言", "LPPL-1.3c", "无校徽"],
        "highlights_zh": [
            "补齐欧盟/欧洲申请标准 Europass 2025 规范简历空白",
            "内置 CEFR 语言水平矩阵、7 套配色与 5 国语言本地化文件",
            "直接启用文档类原生 nologo 选项，零外部徽标/照片依赖",
            "XeLaTeX 干净编译（rc=0，2 页，49.9 KB，4.8s）"
        ],
        "highlights_en": [
            "Fills official-style EU Europass 2025 CV gap in resumes/",
            "Includes CEFR language matrix, 7 color themes, and 5 European locales",
            "Uses native nologo class option with zero external logo or photo assets",
            "Clean XeLaTeX build (rc=0, 2 pages, 49.9 KB, 4.8s)"
        ],
        "options_table": [
            ("nologo", "文档类选项", "启用", "隐藏页脚官方徽标以避免商标依赖"),
            ("colors/ecv_*.def", "配色主题", "default", "支持蓝/深蓝/绿/深绿/紫/深紫等 7 套配色"),
            ("locale/ecv_*.def", "界面语言", "english", "内置英/德/匈/意/罗 5 种欧洲语言包")
        ],
        "ai_tips_zh": [
            "如需生成带参考文献的学术版 Europass 简历，改用同目录 europasscv2025_bib_en.tex 作为入口。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字；已移除 europass_logo.svg 与 photo.svg。"
        ],
    },
    {
        "id": "slides/spectrum-beamer",
        "category": "slides", "slug": "spectrum-beamer",
        "name_zh": "Spectrum 光谱渐变现代 Beamer 主题（Sam Carter）",
        "name_en": "Spectrum Rainbow-Gradient Beamer Theme (Sam Carter, LPPL-1.3c)",
        "tagline_zh": "LPPL-1.3c 知名维护者作品，全光谱渐变封面、深靛顶栏与 Standout 强调帧",
        "tagline_en": "LPPL-1.3c Beamer & ltx-talk theme with spectrum gradient cover and standout frames",
        "description_zh": "由知名 Beamer 维护者 Sam Carter 编写的现代演示主题（samcarter/beamertheme-spectrum，LPPL-1.3c 协议）。标志性全光谱渐变标题封面搭配深靛蓝压条与白字投影，内页简洁克制，提供章节页与 Standout 强调帧，并同时提供面向新一代 ltx-talk 的 talkthemespectrum.sty。本仓库以 example/beamertheme-spectrum-example.tex 作为干净起步入口。",
        "description_en": "Modern presentation theme by prominent Beamer maintainer Sam Carter (LPPL-1.3c). Features a striking full-spectrum gradient cover with deep indigo bar and crisp shadowed title, clean content frames, section dividers, standout slides, and companion talkthemespectrum.sty for ltx-talk.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Sam Carter", "upstream_url": "https://github.com/samcarter/beamertheme-spectrum", "stars": 0,
        "entry": "example/beamertheme-spectrum-example.tex", "cls_file": "beamer + beamerthemespectrum.sty", "work_dir": "example",
        "compile_cmd": "TEXINPUTS=..: latexmk -norc -no-shell-escape -pdf beamertheme-spectrum-example.tex", "manual_cmd": "TEXINPUTS=..: pdflatex beamertheme-spectrum-example.tex",
        "compile_status": "verified",
        "tags": ["幻灯片", "Beamer", "渐变", "极简", "LPPL-1.3c"],
        "highlights_zh": [
            "来自 Beamer 社区核心维护者 Sam Carter 的现代极简主题",
            "同时支持传统 Beamer 与新一代 ltx-talk 双样式",
            "11 个纯源码文件（67.3 KB），附纯 TikZ 渐变背景源文件",
            "pdfLaTeX 极速编译（rc=0，4 页，60.0 KB，4.7s）"
        ],
        "highlights_en": [
            "Authored by core Beamer maintainer Sam Carter",
            "Includes both classic Beamer and experimental ltx-talk theme files",
            "Clean 11-file source (67.3 KB) with TikZ gradient background source",
            "Fast pdfLaTeX build (rc=0, 4 pages, 60.0 KB, 4.7s)"
        ],
        "options_table": [
            ("themecolor", "主题主色", "默认靛蓝", "可切换 teal 等主色调"),
            ("titlegraphic", "封面底图", "spectrum", "内置全光谱渐变，也可替换为 tcolorbox 预设背景"),
            ("talkthemespectrum.sty", "ltx-talk", "-", "配套的新一代幻灯片类主题文件")
        ],
        "ai_tips_zh": [
            "在 example/ 目录编译时将 TEXINPUTS 设为 ..:（或将 .sty 文件移至主文档同目录）。"
        ],
        "troubleshooting_zh": [
            "示例入口零错误零缺字；上游文档源文件 beamertheme-spectrum-doc.tex 另依赖 tcbpagefootnote.sty，建议优先使用 example/ 起步。"
        ],
    },
    {
        "id": "books/latex-textbook",
        "category": "books", "slug": "latex-textbook",
        "name_zh": "UC Berkeley 嵌入式教材风格 LaTeX 书籍模板（含教师解答开关）",
        "name_en": "UC Berkeley Style Textbook Template with Toggleable Solutions (CC-BY-4.0)",
        "tagline_zh": "CC-BY-4.0 经典工程教材架构，灰带大号章标题 + \\SOLUTIONS 习题解答双版开关",
        "tagline_en": "CC-BY-4.0 engineering textbook class with grey chapter band and toggleable solutions",
        "description_zh": "源自 UC Berkeley Jeff C. Jensen / Sanjit A. Seshia / Edward A. Lee 的教材开源模板（elgeeko1/latex-textbook，CC-BY-4.0 协议）。采用醒目灰底大号数字章标题，支持通过 \\SOLUTIONS 布尔开关一键生成学生习题版与教师解析版（浅红圆角解答框）。本仓库已移除第三方数据手册 PDF 与封面 PDF，正文插图替换 Built-in mwe 占位图。",
        "description_en": "Engineering textbook template originating from UC Berkeley (Jensen, Seshia & Lee; CC-BY-4.0). Features a crisp grey-band chapter opener with oversized numeral and a toggleable \\SOLUTIONS switch producing either student problem sets or shaded solution callouts. Excluded third-party datasheet PDFs and replaced sample PNG with mwe.",
        "lang": "en", "engine": "pdfLaTeX", "license": "CC-BY-4.0", "origin": "github",
        "author": "Jeff C. Jensen, Sanjit A. Seshia, Edward A. Lee", "upstream_url": "https://github.com/elgeeko1/latex-textbook", "stars": 0,
        "entry": "book.tex", "cls_file": "book + book-preamble.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf book.tex", "manual_cmd": "pdflatex book.tex && bibtex book && pdflatex book.tex && pdflatex book.tex",
        "compile_status": "verified",
        "tags": ["书籍", "教材", "习题解答", "美国", "CC-BY-4.0"],
        "highlights_zh": [
            "经典 UC Berkeley 教材版式，补强 books 分类工程教材与习题集场景",
            "内置 \\SOLUTIONStrue/false 开关，一键切换学生版与教师解析版",
            "剥离 3.3 MB 外部 PDF 附件，仅 15 个纯源码文件（85.8 KB）",
            "pdfLaTeX 干净编译（rc=0，16 页，290.5 KB，14.2s）"
        ],
        "highlights_en": [
            "Classic UC Berkeley textbook design with exercises & worked solutions",
            "Single \\SOLUTIONS toggle switches between student and instructor editions",
            "Stripped 3.3 MB third-party PDFs to 15 clean source files (85.8 KB)",
            "Clean pdfLaTeX build (rc=0, 16 pages, 290.5 KB, 14.2s)"
        ],
        "options_table": [
            ("book-preamble.tex", "样式核心", "-", "配置灰带章标题、习题列表与解答框样式"),
            ("\\SOLUTIONS", "双版开关", "true", "切换是否在教材中渲染粉色 Solution 解答框")
        ],
        "ai_tips_zh": [
            "如需接入自定义封面 PDF，在 book.tex 第 92 行取消 \\includepdf 注释并放入封面文件。"
        ],
        "troubleshooting_zh": [
            "已移除 documents/ 数据手册检查中的 \\errmessage 报错并替换为 \\relax，编译零错误。"
        ],
    },
    {
        "id": "notes/oist-lab-report",
        "category": "notes", "slug": "oist-lab-report",
        "name_zh": "日本冲绳科学技术大学院大学 OIST 轮转实验报告模板（无徽标版）",
        "name_en": "OIST Laboratory Rotation Report Template (Japan, Logo-Free)",
        "tagline_zh": "MIT 日本 OIST 极简 KOMA-Script 实验室轮转报告（4.6 KB 纯源码）",
        "tagline_en": "MIT Japanese OIST minimalist KOMA-Script lab rotation report (4.6 KB)",
        "description_zh": "源自日本冲绳科学技术大学院大学（OIST）研究生院官方仓库的实验室轮转报告模板（oist/LaTeX-template-lab-rotation-report，MIT 协议）。基于 scrartcl 排版，清晰划分研究目标（Aims）、背景（Background）、方法（Methods）、结果（Results）与文献（References）结构。本仓库已移除校徽水印并修复示例链接下划线转义。",
        "description_en": "Clean KOMA-Script scrartcl laboratory rotation report from OIST Japan (MIT). Scaffolds Aims, Background, Methods, Results, and References with crisp DarkRed title styling. Removed institutional watermark logo and escaped an unescaped URL underscore.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "OIST Graduate School", "upstream_url": "https://github.com/oist/LaTeX-template-lab-rotation-report", "stars": 0,
        "entry": "lab_rotation_report.tex", "cls_file": "scrartcl (KOMA-Script)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf lab_rotation_report.tex", "manual_cmd": "pdflatex lab_rotation_report.tex",
        "compile_status": "verified",
        "tags": ["实验记录", "报告", "日本", "KOMA-Script", "MIT", "无校徽"],
        "highlights_zh": [
            "补强研究生实验室轮转（Lab Rotation）标准报告场景",
            "极致轻量，3 个纯源码文件仅 4.6 KB",
            "修复上游 URL 未转义下划线报错并剥离校徽水印",
            "pdfLaTeX 干净编译（rc=0，2 页，45.2 KB）"
        ],
        "highlights_en": [
            "Covers graduate lab rotation report workflow cleanly",
            "Ultra-light 3-file pure source (4.6 KB)",
            "Escaped upstream URL underscore and removed watermark logo",
            "Clean pdfLaTeX build (rc=0, 2 pages, 45.2 KB)"
        ],
        "options_table": [
            ("lab_rotation_report.tex", "单文件入口", "-", "含元信息区、报告须知与各核心章节")
        ],
        "ai_tips_zh": [
            "需要引用文献时取消导言区 natbib 注释并附加 .bib 文件。"
        ],
        "troubleshooting_zh": [
            "已修复原第 67 行 URL 中的未转义下划线，并清理 UPSTREAM_README.md 中的联系邮箱。"
        ],
    },
    {
        "id": "notes/profaw-lab-report",
        "category": "notes", "slug": "profaw-lab-report",
        "name_zh": "德国 HAW Hamburg 德语工科实验报告模板（Laborbericht-Vorlage）",
        "name_en": "German Engineering Lab Report Template with Grading Form (MIT)",
        "tagline_zh": "MIT 德语工科实验报告，自带标准分组/评阅登记表封面、代码清单与反馈修订章",
        "tagline_en": "MIT German HAW Hamburg lab report with grading cover table, listings & feedback log",
        "description_zh": "面向德国应用技术大学（HAW Hamburg）工科实验课程的德语实验报告模板（profAW/LaTeX-Laboratory-Report-Template，MIT 协议）。首页提供规范化实验信息与教师评阅/日期备注表格，正文涵盖引言、公式推导、代码清单（ListingSt.tex）、反思、文献、附录与基于教师反馈的修订记录章节。本仓库已移除校徽、构建垃圾文件与 .vsdx 源文件，示例图改用 mwe 占位。",
        "description_en": "German engineering laboratory report template (MIT, HAW Hamburg style). Opens with a structured group/instructor grading and feedback table, followed by intro, derivation, listings, reflection, bibliography, appendix, and feedback-revision chapter. Removed institutional logo, build junk, and replaced sample images with mwe.",
        "lang": "de", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "profAW", "upstream_url": "https://github.com/profAW/LaTeX-Laboratory-Report-Template", "stars": 0,
        "entry": "laborbericht.tex", "cls_file": "article + ListingSt.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf laborbericht.tex", "manual_cmd": "pdflatex laborbericht.tex && biber laborbericht && pdflatex laborbericht && pdflatex laborbericht",
        "compile_status": "verified",
        "tags": ["实验记录", "德语", "德国", "欧洲", "代码清单", "MIT", "无校徽"],
        "highlights_zh": [
            "补强德语工科实验报告与教师评阅反馈修订表场景",
            "包含自定义代码高亮样式 ListingSt.tex（示例结构化文本 ST 代码）",
            "剥离校徽与构建临时文件，仅 5 个纯源码文件（8.7 KB）",
            "pdfLaTeX 干净编译（rc=0，8 页，149.9 KB，15.0s）"
        ],
        "highlights_en": [
            "Adds authentic German engineering lab report with grading & feedback log",
            "Includes custom ListingSt.tex syntax style for structured text (ST) code",
            "Cleaned down to 5 pure source files (8.7 KB) with mwe placeholders",
            "Clean pdfLaTeX build (rc=0, 8 pages, 149.9 KB, 15.0s)"
        ],
        "options_table": [
            ("laborbericht.tex", "主文件入口", "-", "涵盖评阅表封面、正文、反思与修订章"),
            ("ListingSt.tex", "代码样式", "-", "为 IEC 61131-3 结构化文本（ST）定义高亮配色")
        ],
        "ai_tips_zh": [
            "直接替换首页 tabular 中的课程/分组信息与 mwe 占位图即可投入实验课使用。"
        ],
        "troubleshooting_zh": [
            "默认编译零错误零缺字。"
        ],
    },
    {
        "id": "papers/springer-nature",
        "category": "papers", "slug": "springer-nature",
        "name_zh": "Springer Nature 期刊投稿官方文档类（sn-jnl + 7 套文献样式）",
        "name_en": "Springer Nature Official Journal Submission Class (sn-jnl, 7 .bst Styles)",
        "tagline_zh": "LPPL-1.3c 国际顶刊标准投稿模板，内置 Nature/APS/MathPhys/Chicago/Vancouver 等 7 套样式",
        "tagline_en": "LPPL-1.3c Springer Nature sn-jnl class with 7 bundled publisher bibliography styles",
        "description_zh": "基于 Springer Nature 官方 sn-jnl.cls 的期刊投稿与预印本模板（RasmussenLab/paper_template，仓库 MIT，sn-jnl.cls 为 LPPL-1.3c）。一次性附带 sn-nature、sn-mathphys、sn-chicago、sn-vancouver、sn-apacite、sn-aps 与 sn-basic 共 7 套期刊参考文献样式，涵盖作者单位脚注、摘要、定理、算法伪代码、三线表与交叉引用示例。本仓库已将示例中的真实作者与邮箱全部脱敏为通用占位符，并修复重复 \\bibliographystyle 报错。",
        "description_en": "Journal submission template built on Springer Nature's official sn-jnl.cls (LPPL-1.3c; repo MIT). Bundles 7 official bibliography styles (Nature, MathPhys, Chicago, Vancouver, APA, APS, Basic), covering multi-affiliation frontmatter, algorithms, equations, tables, and cross-references. Sanitized all sample author names/emails and removed duplicate \\bibliographystyle.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Springer Nature / Rasmussen Lab", "upstream_url": "https://github.com/RasmussenLab/paper_template", "stars": 0,
        "entry": "sn-article.tex", "cls_file": "sn-jnl.cls + 7 .bst styles", "work_dir": ".",
        "compile_cmd": "BSTINPUTS=.:./bst: latexmk -norc -no-shell-escape -pdf sn-article.tex", "manual_cmd": "pdflatex sn-article.tex && bibtex sn-article && pdflatex sn-article && pdflatex sn-article",
        "compile_status": "verified",
        "tags": ["期刊投稿", "论文", "Springer", "Nature", "LPPL-1.3c"],
        "highlights_zh": [
            "补齐国际主流期刊出版商 Springer Nature（sn-jnl.cls）官方投稿模板",
            "自带 Nature / APS / MathPhys / Chicago / Vancouver / APA / Basic 7 套 .bst",
            "已彻底脱敏示例作者与邮箱并修复重复 \\bibliographystyle 报错",
            "pdfLaTeX 干净编译（rc=0，18 页，362.1 KB，5.3s）"
        ],
        "highlights_en": [
            "Adds Springer Nature's official sn-jnl.cls journal template to papers/",
            "Includes 7 ready-to-use publisher .bst styles (Nature, MathPhys, APS, etc.)",
            "Sanitized all sample author info and fixed duplicate \\bibliographystyle",
            "Clean pdfLaTeX build (rc=0, 18 pages, 362.1 KB, 5.3s)"
        ],
        "options_table": [
            ("sn-jnl.cls", "文档类", "LPPL-1.3c", "支持 sn-nature / sn-mathphys / sn-basic 等类选项"),
            ("bst/*.bst", "文献样式", "7 套", "覆盖自然、数理、医学、化学与社科主流引用规范")
        ],
        "ai_tips_zh": [
            "使用独立 outdir 编译时请加上 BSTINPUTS=.:./bst: 以便 BibTeX 定位 bst/ 目录样式文件。"
        ],
        "troubleshooting_zh": [
            "已注释 sn-article.tex 中与 sn-jnl.cls 冲突的重复 \\bibliographystyle{sn-nature}，所有 13 条引用正常解析。"
        ],
    },
    {
        "id": "homework-exams/karrlab-grant",
        "category": "homework-exams", "slug": "karrlab-grant",
        "name_zh": "美国联邦科研基金申请书文档类套件（NSF/NIH/DARPA/DOE/ARO）",
        "name_en": "US Federal Research Grant Classes Suite (NSF/NIH/DARPA/DOE/ARO, MIT)",
        "tagline_zh": "MIT CTAN grant 套件，一次解包 9 个美联邦资助机构文档类，集齐中美欧三大基金体系",
        "tagline_en": "MIT CTAN grant suite with 9 US federal agency classes (NSF/NIH/DARPA/DOE/ARO/ONR)",
        "description_zh": "由 Jonathan Karr（CTAN grant 宏包）维护的美国联邦科研基金申请书文档类套件（KarrLab/latex-grant，MIT 协议）。一次解包即包含 grant-nsf、grant-nih、grant-darpa、grant-doe、grant-aro、grant-afosr、grant-nrl、grant-onr 与基类 grant.cls 共 9 个文档类。与库内中国国自然（nsfc-application）及欧盟（erc-grant）共同构成中美欧三大旗舰基金模板矩阵。本仓库已为 uarial.sty 添加开源 helvet 回退并完成全部 9 个 .cls 解包。",
        "description_en": "CTAN grant class suite by Jonathan Karr (MIT) bundling 9 US federal funding agency classes: NSF, NIH, DARPA, DOE, ARO, AFOSR, NRL, ONR, and base grant.cls. Completes the hub's China (nsfc-application) / EU (erc-grant) / US grant trio. Added portable helvet fallback for uarial.sty and unpacked all 9 .cls files.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Jonathan Karr", "upstream_url": "https://github.com/KarrLab/latex-grant", "stars": 0,
        "entry": "examples/aro.tex", "cls_file": "grant-*.cls (9 classes)", "work_dir": "examples",
        "compile_cmd": "TEXINPUTS=../grant:.: latexmk -norc -no-shell-escape -pdf aro.tex", "manual_cmd": "TEXINPUTS=../grant:.: pdflatex aro.tex",
        "compile_status": "verified",
        "tags": ["基金", "NSF", "NIH", "DARPA", "美国", "MIT"],
        "highlights_zh": [
            "集齐中（NSFC）、欧（ERC）、美（NSF/NIH/DARPA/DOE/ARO）三大基金模板矩阵",
            "已从 grant.ins 解包全部 9 个资助机构 .cls，开箱即用",
            "为缺失的非自由字体宏包 uarial.sty 增加开源 helvet 缩放回退",
            "pdfLaTeX 双示例干净编译（aro.pdf rc=0 3 页 / nsf.pdf rc=0 3 页）"
        ],
        "highlights_en": [
            "Completes China (NSFC) / EU (ERC) / US (NSF/NIH/DARPA) grant trio",
            "All 9 agency .cls files unpacked and ready out of the box",
            "Portable helvet fallback replaces missing uarial.sty dependency",
            "Both ARO and NSF examples compile cleanly (rc=0, 3 pages each)"
        ],
        "options_table": [
            ("grant/grant-*.cls", "机构文档类", "9 个", "支持 NSF / NIH / DARPA / DOE / ARO / AFOSR / NRL / ONR"),
            ("examples/aro.tex", "ARO 示例", "-", "含白皮书封面、技术方案、文献与简介"),
            ("examples/nsf.tex", "NSF 示例", "-", "标准摘要、项目描述与参考文献骨架")
        ],
        "ai_tips_zh": [
            "编译 examples/ 下各示例时设置 TEXINPUTS=../grant:.:，并按最新资助指南核对页数与字号。"
        ],
        "troubleshooting_zh": [
            "已在 grant.dtx 及解包后的 grant.cls 中为 uarial.sty 添加 helvet 回退，避免缺字或中断。"
        ],
    },
    {
        "id": "slides/shibui-beamer",
        "category": "slides", "slug": "shibui-beamer",
        "name_zh": "Shibui 涩寂极简学术 Beamer 主题（12 配色 + 7 幅 TikZ 科研图）",
        "name_en": "Shibui Minimalist Beamer Theme (12 Palettes + 7 TikZ Research Diagrams)",
        "tagline_zh": "MIT 纯 TeX 零位图日语美学 Beamer 主题，内置 12 套配色方案与 7 幅独立 TikZ 示意图",
        "tagline_en": "MIT pure-TeX Japanese-aesthetic Beamer theme with 12 palettes and 7 TikZ diagrams",
        "description_zh": "以日本美学“渋い（Shibui）”命名的极简学术演讲 Beamer 主题（AmmarMian/Shibui-beamer，MIT 协议）。全库纯 TeX 源码、零位图依赖，内置 light/dark/solarized/nord/gruvbox/inei 等 12 套配色方案、三种进度条样式与多字体切换选项，并附带 7 幅涵盖雷达场景、ADMM 循环、Huber 损失函数与深度展开网络（LCRPCA）的 TikZ 矢量科研图。本仓库已为分栏 TikZ 图添加 \\resizebox 自适应缩放、修复 lcrpca_arch.tex 分支箭头与反馈连线，并将致谢页个人邮箱脱敏为占位符。",
        "description_en": "Minimalist academic Beamer theme inspired by the Japanese aesthetic principle of Shibui (MIT). 100% pure TeX with zero images, offering 12 color schemes, 3 progress bar modes, font options, and 7 modular TikZ research diagrams (radar scenes, ADMM cycle, Huber loss, unrolled LCRPCA). Scaled column TikZ diagrams to prevent overlap, fixed branching arrows in lcrpca_arch.tex, and sanitized the sample email.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Ammar Mian", "upstream_url": "https://github.com/AmmarMian/Shibui-beamer", "stars": 0,
        "entry": "main.tex", "cls_file": "beamerthemeShibui.sty + tikz/*.tex", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "极简", "日式美学", "TikZ", "MIT"],
        "highlights_zh": [
            "纯 TeX 零位图，内置 12 套配色（含暗色、Nord、Gruvbox 与阴翳礼赞 In'ei）",
            "附带 7 幅可复用的 TikZ 科研示意图（GPR/TWRI 场景、ADMM、Huber、深度展开）",
            "已修复分栏 TikZ 溢出与 lcrpca_arch.tex 箭头穿模，并脱敏示例邮箱",
            "XeLaTeX 干净编译（rc=0，84 页含动态展开，255.6 KB）"
        ],
        "highlights_en": [
            "100% pure TeX with 12 palettes (light, dark, Solarized, Nord, Gruvbox, In'ei)",
            "Includes 7 reusable TikZ research diagrams (radar, ADMM, Huber, deep unrolling)",
            "Fixed column TikZ overflow, lcrpca_arch.tex arrows, and sanitized sample email",
            "Clean XeLaTeX build (rc=0, 84 pages with overlays, 255.6 KB)"
        ],
        "options_table": [
            ("dark / nord / inei", "配色选项", "light", "共 12 套明暗主题可选"),
            ("progressbar=segmented", "进度条", "default", "支持 basic / segmented / none"),
            ("tikz/*.tex", "矢量科研图", "7 幅", "可独立抽出并嵌入论文或海报")
        ],
        "ai_tips_zh": [
            "如需跳过 overlay 展开导出打印讲义，可在 \\documentclass 添加 handout 选项。"
        ],
        "troubleshooting_zh": [
            "已在 sec1–sec5 为多幅固定尺寸 TikZ 图补充 \\resizebox 自适应缩放，避免窄栏文字重叠。"
        ],
    },
    {
        "id": "papers/elsarticle",
        "category": "papers", "slug": "elsarticle",
        "name_zh": "Elsevier 爱思唯尔期刊投稿官方文档类（elsarticle）",
        "name_en": "Elsevier Official Journal Submission Class (elsarticle, LPPL-1.3c)",
        "tagline_zh": "爱思唯尔官方维护的期刊投稿类，支持 preprint/1p/3p/5p 双栏布局与 3 套官方 .bst",
        "tagline_en": "Official STM-Document-Engineering elsarticle.cls with 1p/3p/5p modes & 3 .bst styles",
        "description_zh": "由 STM Document Engineering 为爱思唯尔（Elsevier）官方维护的期刊投稿文档类（STM-Document-Engineering/elsarticle，LPPL-1.3c 协议）。完整保留官方 elsarticle.cls、elsarticle.dtx/ins 及 num/harv/num-names 三套参考文献样式与全部官方模板文件未作修改；另增独立示例 elsarticle-demo.tex 直观展示 5p 双栏期刊排版（摘要、关键词、公式、booktabs 三线表、mwe 占位图、附录与脚注）。与 Springer Nature 模板共同补齐国际两大出版集团官方投稿矩阵。",
        "description_en": "Official Elsevier journal submission class maintained by STM Document Engineering (LPPL-1.3c). Keeps elsarticle.cls, .dtx/.ins, three official .bst styles, and upstream template files untouched; adds a standalone elsarticle-demo.tex showcasing the 5p two-column journal proof layout.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Elsevier / STM Document Engineering", "upstream_url": "https://github.com/STM-Document-Engineering/elsarticle", "stars": 0,
        "entry": "elsarticle-demo.tex", "cls_file": "elsarticle.cls + 3 .bst styles", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf elsarticle-demo.tex", "manual_cmd": "pdflatex elsarticle-demo.tex && pdflatex elsarticle-demo.tex",
        "compile_status": "verified",
        "tags": ["期刊投稿", "Elsevier", "论文", "双栏", "LPPL-1.3c"],
        "highlights_zh": [
            "补齐爱思唯尔官方期刊文档类，与 Springer Nature 构成国际顶刊双核心",
            "官方 elsarticle.cls、.bst 与 elsarticle-template-*.tex 100% 原始保留（符合 LPPL）",
            "附带开箱即用的 5p 双栏示例 elsarticle-demo.tex（无空白摘要占位页）",
            "pdfLaTeX 干净编译（rc=0，1 页满版双栏示例，145.6 KB，2.1s）"
        ],
        "highlights_en": [
            "Official Elsevier class complementing Springer Nature in papers/",
            "All official LPPL class, .bst, and template files preserved verbatim",
            "Adds clean elsarticle-demo.tex showcasing the final,5p,times,twocolumn layout",
            "Clean pdfLaTeX build (rc=0, 1 full two-column page, 145.6 KB, 2.1s)"
        ],
        "options_table": [
            ("preprint,12pt", "审稿模式", "默认", "单栏宽行距审稿排版"),
            ("final,3p,twocolumn", "3p 双栏", "-", "紧凑双栏期刊排版"),
            ("final,5p,times,twocolumn", "5p 双栏", "示例", "大版心 Times 字体期刊终稿样式")
        ],
        "ai_tips_zh": [
            "正式投稿时可从 elsarticle-template-num.tex 或 harv.tex 起步，并按目标期刊指南开启 graphicalabstract 与 highlights。"
        ],
        "troubleshooting_zh": [
            "为遵循 LPPL-1.3c，官方模板均原样保留；展示预览使用独立的 elsarticle-demo.tex。"
        ],
    },
    {
        "id": "posters/cta-poster",
        "category": "posters", "slug": "cta-poster",
        "name_zh": "CTA 切伦科夫望远镜阵列 A0 学术海报（天文观测台主题）",
        "name_en": "Cherenkov Telescope Array Observatory A0 Poster (MIT)",
        "tagline_zh": "MIT 国际天文台 Beamerposter + tcolorbox 深海蓝海报模板，支持日/夜与横/竖版",
        "tagline_en": "MIT astrophysics observatory A0 beamerposter/tcolorbox theme with 3 color modes",
        "description_zh": "由切伦科夫望远镜阵列天文台（CTA Observatory）开源的 A0 学术会议海报主题（cta-observatory/cta-latex-poster，MIT 协议）。采用 beamerposter + tcolorbox 等高分组卡片与深海蓝圆角摘要栏，支持 southnight、southday、northday 三套配色及 portrait/landscape 横竖版切换。本仓库已移除大体积望远镜照片与台标，改用纯色 TikZ 横幅与 LOGO 占位框，并为缺失的 Fira 字体添加开源 TeX Gyre Heros / Latin Modern Mono 自动回退。",
        "description_en": "Conference poster theme by the Cherenkov Telescope Array Observatory (MIT). Combines beamerposter with tcolorbox equal-height blocks, rounded abstract banner, and southnight/southday/northday palettes. Removed large photos/logos in favor of clean placeholders and added TeX Gyre Heros / LM Mono fallbacks when Fira fonts are absent.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "CTA Observatory", "upstream_url": "https://github.com/cta-observatory/cta-latex-poster", "stars": 0,
        "entry": "example.tex", "cls_file": "beamerthemectaposter.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex example.tex", "manual_cmd": "xelatex example.tex && xelatex example.tex",
        "compile_status": "verified",
        "tags": ["海报", "A0", "天文", "Beamerposter", "MIT"],
        "highlights_zh": [
            "来自国际大科学工程 CTA 天文台的实用 tcolorbox 等高分栏 A0 海报",
            "已剥离 11 MB 照片与台标，替换为纯矢量横幅与 mwe 占位图",
            "自动检测并回退至开源 TeX Gyre Heros / LM Mono，并修复未定义的 ctanavy 颜色",
            "XeLaTeX 干净编译（rc=0，1 页 A0，32.2 KB，13.8s）"
        ],
        "highlights_en": [
            "Astrophysics consortium A0 poster with equal-height tcolorbox grid",
            "Stripped 11 MB photos/logos in favor of clean TikZ header and placeholders",
            "Added portable TeX Gyre Heros / LM Mono font fallbacks and fixed ctanavy color",
            "Clean XeLaTeX build (rc=0, 1 A0 page, 32.2 KB, 13.8s)"
        ],
        "options_table": [
            ("southnight / southday / northday", "主题模式", "southnight", "三套天文台日夜配色"),
            ("landscape", "版式方向", "portrait", "传给主题即可切换横版海报")
        ],
        "ai_tips_zh": [
            "如需生成文献区，在 XeLaTeX 后补跑一次 biber example 即可填充 References 卡片。"
        ],
        "troubleshooting_zh": [
            "已将缺失的 Fira Sans/Mono 包裹 \\IfFontExistsTF 回退，并把未定义的 ctanavy 映射为 maincolor。"
        ],
    },
    {
        "id": "books/recipebook",
        "category": "books", "slug": "recipebook",
        "name_zh": "现代化模块食谱书籍模板（recipebook.cls）",
        "name_en": "Modern Modular Recipe Book Class (recipebook.cls, MIT)",
        "tagline_zh": "MIT 2025 杂志感双栏食谱书文档类，自带 SIL-OFL PublicSans 字体与多语言配置",
        "tagline_en": "MIT 2025 editorial cookbook class with bundled SIL-OFL PublicSans & babel localization",
        "description_zh": "由 itakurah 维护的现代化食谱书籍文档类（itakurah/latex-cookbook，MIT 协议，2025 年更新）。提供全出血顶部菜品图、柔和米色左侧配料栏、编号步骤区、自定义极简目录页与多语言配置文件 recipebook.cfg（支持切换英语/德语/法语/西班牙语等）。仓库内嵌 SIL-OFL 许可的 PublicSans 四字重字体，已将示例菜品照片替换为 mwe 占位图、脱敏示例作者名，并为未捆绑的商业标题字体 TheSeasons 添加开源 TeX Gyre Pagella 优雅回退。",
        "description_en": "Modern modular cookbook class (MIT, 2025) featuring full-bleed top headers, tinted ingredient sidebars, numbered instruction steps, minimalist TOC, and babel localization via recipebook.cfg. Keeps 4 bundled SIL-OFL PublicSans weights, swaps food photos for mwe placeholders, sanitizes author metadata, and adds a TeX Gyre Pagella fallback for the unbundled TheSeasons display font.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "itakurah", "upstream_url": "https://github.com/itakurah/latex-cookbook", "stars": 0,
        "entry": "main.tex", "cls_file": "recipebook.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex main.tex", "manual_cmd": "xelatex main.tex && xelatex main.tex",
        "compile_status": "verified",
        "tags": ["书籍", "食谱", "杂志排版", "多语言", "MIT"],
        "highlights_zh": [
            "拓展 books/ 至非学术生活与杂志化双栏画册排版场景",
            "保留 4 款 SIL-OFL PublicSans 开源字体，优雅回退缺失的 TheSeasons 标题体至 Pagella",
            "已替换菜品照片为 mwe 占位图并修正相对路径，脱敏 recipebook.cfg 示例作者",
            "XeLaTeX 干净编译（rc=0，9 页含封面/目录/7 篇食谱，78.9 KB，5.2s）"
        ],
        "highlights_en": [
            "Expands books/ into editorial lifestyle & cookbook layouts",
            "Bundles 4 SIL-OFL PublicSans fonts + TeX Gyre Pagella display fallback",
            "Swapped food photos to mwe placeholders and sanitized recipebook.cfg author",
            "Clean XeLaTeX build (rc=0, 9 pages, 78.9 KB, 5.2s)"
        ],
        "options_table": [
            ("recipebook.cfg", "全局配置", "english", "一键切换语言、书名、作者与 PDF 元数据"),
            ("recipes/*.tex", "模块食谱", "7 篇", "每道菜独立文件，通过 \\setRecipeMeta 管理")
        ],
        "ai_tips_zh": [
            "如需使用商业字体 TheSeasons，只需将对应 TTF 文件放入 fonts/ 目录，类文件会自动优先加载。"
        ],
        "troubleshooting_zh": [
            "已移除 recipes/*.tex 中 mwe 占位图前的 ./ 前缀，并为缺失的 TheSeasons 添加 \\IfFileExists 安全回退。"
        ],
    },
    {
        "id": "diagrams/tikz-sankey",
        "category": "diagrams", "slug": "tikz-sankey",
        "name_zh": "tikz-sankey 纯 TikZ 桑基图与冲积流量图宏包（2026）",
        "name_en": "tikz-sankey Native TikZ Sankey & Alluvial Flow Diagrams (LPPL-1.3c, 2026)",
        "tagline_zh": "LPPL-1.3c 2026 年纯 TikZ 流量可视化宏包，自动平衡节点与分流渐变色带",
        "tagline_en": "LPPL-1.3c 2026 native TikZ Sankey, alluvial, budget & pipeline flow package",
        "description_zh": "由 Florian Sihler 于 2026 年开发的原生 TikZ 桑基图与冲积图宏包（EagleoutIce/tikz-sankey，LPPL-1.3c 协议）。提供简洁的 \\sankeyNodes 与 \\sankeyFlows 声明式语法，原生支持 siunitx 单位、百分比自动归一化、列标题、填充纹理、渐变色带、节点回环及多级管线流图，无需任何外部脚本或 Python 依赖。本仓库仅收录纯 LPPL 宏包与无 minted 示例（tikz-sankey.sty、example.tex、readme-examples.tex）。",
        "description_en": "Declarative native TikZ Sankey and alluvial diagram package by Florian Sihler (LPPL-1.3c, 2026). Features automatic node sizing, siunitx units, share percentages, gradients, patterns, feedback loops, and multi-stage pipelines without external tools or shell-escape. Bundles tikz-sankey.sty and minted-free example files.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Florian Sihler", "upstream_url": "https://github.com/EagleoutIce/tikz-sankey", "stars": 0,
        "entry": "example.tex", "cls_file": "tikz-sankey.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf example.tex", "manual_cmd": "pdflatex example.tex && pdflatex example.tex",
        "compile_status": "verified",
        "tags": ["科研绘图", "TikZ", "桑基图", "冲积图", "LPPL-1.3c"],
        "highlights_zh": [
            "2026 年原生纯 TikZ 桑基图与冲积图，补齐能量/预算/数据流可视化空白",
            "声明式 \\sankeyNodes + \\sankeyFlows 语法，自动计算流量权重与百分比",
            "零位图、零 shell-escape、零外部依赖，支持渐变、纹理与回环连线",
            "pdfLaTeX 干净编译（rc=0，2 页 6 幅精美观感例图，78.4 KB，14.3s）"
        ],
        "highlights_en": [
            "2026 pure-TikZ Sankey & alluvial flow library filling a major diagrams/ gap",
            "Declarative \\sankeyNodes / \\sankeyFlows syntax with auto-balanced weights",
            "Zero images, zero shell-escape, supports gradients, patterns, and loops",
            "Clean pdfLaTeX build (rc=0, 2 pages showcasing 6 diagrams, 78.4 KB)"
        ],
        "options_table": [
            ("siunitx / value suffix", "单位显示", "可选", "直接与 siunitx 数值格式集成"),
            ("column sep=auto", "列间距", "自动", "按节点标签宽度自适应排版"),
            ("flow opacity / flow tint", "色带样式", "默认", "支持透明度与渐变混色")
        ],
        "ai_tips_zh": [
            "可查阅 readme-examples.tex 复用更多预算分配、能量转换与分类冲积图代码片段。"
        ],
        "troubleshooting_zh": [
            "已省略需 minted 的开发文档源码 tikz-sankey-doc.tex，确保在 -no-shell-escape 下开箱即用。"
        ],
    },
    {
        "id": "posters/uioposter",
        "category": "posters", "slug": "uioposter",
        "name_zh": "奥斯陆大学（UiO）极简学术海报文档类（竖/横双版）",
        "name_en": "University of Oslo Minimalist Academic Poster Class (uioposter, MIT)",
        "tagline_zh": "挪威北欧极简炭黑猩红自定义 uioposter 文档类，同时支持 portrait 与 landscape",
        "tagline_en": "Scandinavian charcoal-and-crimson custom uioposter.cls with portrait & landscape modes",
        "description_zh": "由奥斯陆大学数学系 Martin Helsø 维护的北欧极简学术海报文档类（uio-latex/uioposter，MIT 协议）。独立于 gemini/baposter/tikzposter 体系，以炭黑标题栏、猩红大标题与高对比度灰/黑/红卡片呈现极强现代感，同时内置竖版 portrait.tex 与横版 landscape.tex。本仓库已移除校徽与阿波罗装饰矢量图，改为 LOGO 占位框，并修复示例图大小与页脚文字位置使其留白匀称。",
        "description_en": "Custom Nordic minimalist poster class from the University of Oslo (MIT). Distinct from gemini/baposter/tikzposter, featuring a charcoal header, scarlet display title, crisp gray/black/red block cards, and both portrait.tex and landscape.tex starters. Removed trademarked UiO logos in favor of a LOGO placeholder and adjusted figure sizing and footer placement.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Martin Helsø (UiO)", "upstream_url": "https://github.com/uio-latex/uioposter", "stars": 0,
        "entry": "portrait.tex", "cls_file": "uioposter.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf portrait.tex", "manual_cmd": "pdflatex portrait.tex && pdflatex portrait.tex",
        "compile_status": "verified",
        "tags": ["海报", "北欧", "挪威", "A0", "MIT"],
        "highlights_zh": [
            "补齐北欧（挪威）独立自定义海报文档类，风格鲜明极简",
            "同时附带 portrait.tex（竖版）与 landscape.tex（横版）双示例",
            "已剥离校徽与校方装饰图，修正 Results 占位图尺寸及页脚基线",
            "pdfLaTeX 干净编译（rc=0，1 页 A0，84.5 KB，5.3s）"
        ],
        "highlights_en": [
            "Adds a distinct Scandinavian custom poster class from Norway (UiO)",
            "Includes both portrait.tex and landscape.tex starter layouts",
            "Stripped UiO logos, replaced missing figure with sized mwe placeholder, aligned footer",
            "Clean pdfLaTeX build (rc=0, 1 A0 page, 84.5 KB, 5.3s)"
        ],
        "options_table": [
            ("portrait.tex / landscape.tex", "版式示例", "portrait", "支持横竖双方向 A0 海报"),
            ("block / exampleblock / alertblock", "卡片配色", "灰/黑/红", "三级视觉强调对比清晰")
        ],
        "ai_tips_zh": [
            "如需插入机构徽标，可编辑 uioposter.cls 中 headline 模板里的 LOGO 占位框。"
        ],
        "troubleshooting_zh": [
            "已将原示例 \\missingfigure 替换为居中的 example-image-a（0.58\\linewidth），并将底部 textblock 下移至 0.962。"
        ],
    },
    {
        "id": "notes/labbook",
        "category": "notes", "slug": "labbook",
        "name_zh": "CTAN labbook 经典科研实验记录本官方文档类",
        "name_en": "CTAN labbook Classic Laboratory Notebook Class (LPPL-1.3c)",
        "tagline_zh": "按日期与实验编号自动组织目录和索引的经典实验室日志文档类",
        "tagline_en": "Classic CTAN laboratory notebook class organizing entries by date, experiment & index",
        "description_zh": "CTAN 经典科研实验记录本类 labbook（LaTeX-Package-Repositories/labbook，LPPL-1.3c 协议，由 Frank Küster 维护）。内置 \\labday、\\experiment 与 \\subexperiment 三级实验结构，自动维护实验目录与主题索引，已安全解包 labbook.cls 并保留全部官方示例文件，另附现代化的光学光谱标定演示 labbook-demo.tex（含 booktabs 数据表、siunitx 不确定度与误差公式）。",
        "description_en": "Classic CTAN laboratory notebook class (LPPL-1.3c) supporting hierarchical \\labday, \\experiment, and \\subexperiment logs with automatic TOC and index. Unpacked labbook.cls cleanly from labbook.ins and added a modern optical spectroscopy calibration showcase (labbook-demo.tex) using booktabs and siunitx.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Frank Küster", "upstream_url": "https://github.com/LaTeX-Package-Repositories/labbook", "stars": 0,
        "entry": "labbook-demo.tex", "cls_file": "labbook.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf labbook-demo.tex", "manual_cmd": "pdflatex labbook-demo.tex && pdflatex labbook-demo.tex",
        "compile_status": "verified",
        "tags": ["实验记录", "科研日志", "CTAN", "LPPL-1.3c"],
        "highlights_zh": [
            "补齐标准 CTAN 级实验记录本类，按实验日期与编号自动生成目录",
            "已安全从 labbook.ins 解包 labbook.cls 及全部官方德/英模板片段",
            "新增现代光学光谱标定演示 labbook-demo.tex（含 siunitx 与 booktabs）",
            "pdfLaTeX 干净编译（rc=0，8 页，170.9 KB，5.0s）"
        ],
        "highlights_en": [
            "Canonical CTAN laboratory notebook class with date/experiment hierarchy",
            "Safely unpacked labbook.cls and official sample files from labbook.ins",
            "Includes modern labbook-demo.tex featuring siunitx uncertainties & booktabs",
            "Clean pdfLaTeX build (rc=0, 8 pages, 170.9 KB, 5.0s)"
        ],
        "options_table": [
            ("idxtotoc", "索引入目录", "启用", "自动将主题索引条目写入目录"),
            ("\\labday / \\experiment", "日志结构", "-", "三级实验记录与自动交叉索引")
        ],
        "ai_tips_zh": [
            "在 TeX Live 2025 下不建议混用 labbook 的 hyperref 选项与外置 \\usepackage{hyperref}，以避免 \\theHlabday 重复定义。"
        ],
        "troubleshooting_zh": [
            "labbook-demo.tex 已移除 hyperref 选项冲突，默认双遍 pdfLaTeX 零报错完成。"
        ],
    },
    {
        "id": "thesis/pgcomp-ufba",
        "category": "thesis", "slug": "pgcomp-ufba",
        "name_zh": "巴西巴伊亚联邦大学（UFBA）PGCOMP 计算机学位论文类",
        "name_en": "UFBA PGCOMP Computer Science Thesis Suite (Brazil, ABNT2, MIT)",
        "tagline_zh": "拉美巴西 MIT 学位论文套件，含印刷级环绕封皮/书脊与本/硕/博/开题/资格 5 套模板",
        "tagline_en": "Brazilian MIT ABNT2 thesis class with print-ready wraparound jacket & 5 degree templates",
        "description_zh": "由巴西巴伊亚联邦大学计算机科学研究生项目（PGCOMP-UFBA）开源的学位论文套件（MIT 协议，基于 abnTeX2）。一次提供本科、硕士、博士、开题与资格考核共 5 套完整入口（template-{bsc,msc,phd,prop,qual}.tex），独具印刷级环绕式封皮与书脊（ufbacover.sty，含裁切线）。本仓库已移除 5.0 MB 校徽 EPS 与 81 KB 已签署审批表 PDF，替换为纯矢量 LOGO 占位框及 mwe 示例图。",
        "description_en": "ABNT2-based thesis suite from PGCOMP at the Federal University of Bahia, Brazil (MIT). Ships 5 entry templates (BSc, MSc, PhD, proposal, qualification) plus a print-ready wraparound book jacket with spine and crop marks (ufbacover.sty). Removed the 5.0 MB crest EPS and signed approval-form PDF in favor of clean LOGO/mwe placeholders.",
        "lang": "pt", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "PGCOMP-UFBA", "upstream_url": "https://github.com/PGCOMP-UFBA/pgcomp-ufba-latex", "stars": 0,
        "entry": "template-phd.tex", "cls_file": "ufbathesis.cls + ufbacover.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf template-phd.tex", "manual_cmd": "pdflatex template-phd.tex && bibtex template-phd && pdflatex template-phd.tex && pdflatex template-phd.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "巴西", "拉美", "葡萄牙语", "ABNT2", "MIT"],
        "highlights_zh": [
            "持续拓展拉美葡萄牙语学位论文生态（巴西东北高校代表）",
            "罕见自带印刷级环绕封皮、书脊与裁切线的 ufbacover.sty 样式",
            "已彻底剔除 5.0 MB 校徽 EPS 与已签署审批表个人 PDF，全套仅 436.8 KB",
            "pdfLaTeX 干净编译（rc=0，44 页含封皮/目录/葡语摘要/正文，433.1 KB，6.3s）"
        ],
        "highlights_en": [
            "Expands Latin American Portuguese thesis coverage (UFBA, Brazil)",
            "Features a print-ready wraparound jacket with spine & crop marks",
            "Stripped 5.0 MB crest EPS and signed approval PDF (down to 436.8 KB total)",
            "Clean pdfLaTeX build (rc=0, 44 pages, 433.1 KB, 6.3s)"
        ],
        "options_table": [
            ("template-{bsc,msc,phd}.tex", "学位入口", "phd", "覆盖本/硕/博三阶段论文"),
            ("template-{prop,qual}.tex", "过程文档", "-", "开题报告与博士资格考核模板")
        ],
        "ai_tips_zh": [
            "编译后需运行一次 bibtex template-phd 解析 ABNT2 参考文献。"
        ],
        "troubleshooting_zh": [
            "已为 ufbacover.sty 和 ufbathesis.cls 中的校徽调用增加 \\IfFileExists 安全占位框，并替换示例图。"
        ],
    },
    {
        "id": "papers/phd-proposal",
        "category": "papers", "slug": "phd-proposal",
        "name_zh": "博士学位研究计划书极简模板（phd_proposal.cls）",
        "name_en": "Minimalist PhD Research Proposal Class (phd_proposal.cls, MIT)",
        "tagline_zh": "MIT 轻量博士开题与研究计划书文档类，支持宽边距、另页起排与草稿隐藏图片模式",
        "tagline_en": "Lightweight MIT PhD proposal class with widemargins, newpage & draft-figure toggles",
        "description_zh": "由 Noga H. Rotman 编写的极简博士研究计划书文档类（r02b/Latex-PhD_Proposal_Template，MIT 协议，仅 8.9 KB）。封装导师、学院、可选徽标、摘要与正文章节结构，并提供 widemargins、newpage 及 removefigures/draft 等实用选项，便于应对高校限页数且不含插图的提交规定。已移除示例校徽图片并注释可选 \\logo 行。",
        "description_en": "Clean lightweight PhD research proposal class (MIT, 8.9 KB) by Noga H. Rotman. Provides metadata macros for supervisor/institution/optional logo plus widemargins, newpage, and figure-removal toggles tailored to university page-limit rules. Removed sample logo asset and commented the optional \\logo line.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Noga H. Rotman", "upstream_url": "https://github.com/r02b/Latex-PhD_Proposal_Template", "stars": 0,
        "entry": "phd_proposal_example.tex", "cls_file": "phd_proposal.cls + phd_proposal.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf phd_proposal_example.tex", "manual_cmd": "pdflatex phd_proposal_example.tex && pdflatex phd_proposal_example.tex",
        "compile_status": "verified",
        "tags": ["研究计划", "博士开题", "学术申请", "MIT"],
        "highlights_zh": [
            "补齐轻量化博士开题 / Research Proposal 文档类场景",
            "仅 5 个纯文本文件（8.9 KB），零图片零多余依赖",
            "内置 widemargins / newpage / removefigures 选项适配限页要求",
            "pdfLaTeX 干净编译（rc=0，2 页，78.9 KB，2.3s）"
        ],
        "highlights_en": [
            "Fills the lightweight PhD research proposal / candidacy template gap",
            "Only 5 pure-text files (8.9 KB) with zero external assets",
            "Built-in widemargins, newpage, and removefigures options for strict page limits",
            "Clean pdfLaTeX build (rc=0, 2 pages, 78.9 KB, 2.3s)"
        ],
        "options_table": [
            ("widemargins", "页边距", "示例", "启用更宽的审阅边距"),
            ("newpage", "摘要分页", "示例", "标题摘要页后自动换页"),
            ("draft / removefigures", "去图模式", "可选", "方便统计不含插图的正文页数")
        ],
        "ai_tips_zh": [
            "如需学校徽标，可将图片放入 figures/logo.png 并取消注释 \\logo{png}。"
        ],
        "troubleshooting_zh": [
            "已注释示例中的 \\logo{png}，确保无本地徽标文件时也能零报错直接编译。"
        ],
    },
    {
        "id": "slides/novabeamer",
        "category": "slides", "slug": "novabeamer",
        "name_zh": "NovaBeamer 深红阴影横幅极简学术幻灯片主题",
        "name_en": "NovaBeamer Crimson Card Minimalist Presentation Theme (LPPL-1.3c+)",
        "tagline_zh": "LPPL-1.3c 单文件现代深红圆角横幅 Beamer 主题，清爽双栏/公式/定理/三线表示例",
        "tagline_en": "Single-file LPPL-1.3c modern crimson-banner Beamer theme with math, theorems & booktabs",
        "description_zh": "由 Riccardo Martelli 维护的单文件极简学术 Beamer 主题（Riccardo-Martelli/NovaBeamer-Theme，LPPL-1.3c+ 协议）。以柔和投影的深红圆角横幅作为封面、章节页与内容页标题栏，配合细灰线页脚呈现极高屏读舒适度。仓库仅 15.7 KB，已移除演示 PDF 与无关媒体图，将示例图片替换为 mwe 占位图并将示例作者名脱敏为占位符。",
        "description_en": "Single-file minimalist Beamer theme (LPPL-1.3c+) featuring a crisp drop-shadow crimson banner across title, section, and content frames with a hairline gray footer. Compact 15.7 KB footprint; stripped prebuilt PDFs and unused media, swapped the sample figure for mwe, and sanitized the sample author.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Riccardo Martelli", "upstream_url": "https://github.com/Riccardo-Martelli/NovaBeamer-Theme", "stars": 0,
        "entry": "novabeamer-example.tex", "cls_file": "beamerthemenovabeamer.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf novabeamer-example.tex", "manual_cmd": "pdflatex novabeamer-example.tex && bibtex novabeamer-example && pdflatex novabeamer-example.tex && pdflatex novabeamer-example.tex",
        "compile_status": "verified",
        "tags": ["Beamer", "极简", "单文件", "深红", "LPPL-1.3c"],
        "highlights_zh": [
            "单文件主题（仅 15.7 KB），即插即用、易于改色定制",
            "深红圆角投影标题栏 + 极细灰线页脚，兼顾投影对比度与留白",
            "完整展示公式、彩色提示框、双栏、定理、booktabs 三线表与引用",
            "pdfLaTeX 干净编译（rc=0，16 页含动态展开，176.2 KB，8.5s）"
        ],
        "highlights_en": [
            "Single-file theme (15.7 KB total), trivial to drop into any talk",
            "Crimson drop-shadow header banner with crisp hairline footer",
            "Demonstrates formulas, blocks, columns, theorems, booktabs, and BibTeX",
            "Clean pdfLaTeX build (rc=0, 16 pages with overlays, 176.2 KB, 8.5s)"
        ],
        "options_table": [
            ("aspectratio=169", "屏幕比例", "16:9", "默认宽屏学术汇报比例"),
            ("beamerthemenovabeamer.sty", "主题文件", "单文件", "修改主色宏即可整体换肤")
        ],
        "ai_tips_zh": [
            "直接修改 beamerthemenovabeamer.sty 中的主色定义即可快速适配任意课题组配色。"
        ],
        "troubleshooting_zh": [
            "已将示例图路径替换为 example-image-a 并修正扁平目录后的 novabeamer-ref 引用路径。"
        ],
    },
    {
        "id": "books/sidenotesplus",
        "category": "books", "slug": "sidenotesplus",
        "name_zh": "sidenotesplus 双面对称宽边注书籍/报告宏包",
        "name_en": "sidenotesplus Twoside Margin Notes & Wide-Figure Package (LPPL-1.3c)",
        "tagline_zh": "LPPL-1.3c 经典宽边注宏包增强版，支持边栏图表、边引文、红色批注与跨栏大图",
        "tagline_en": "LPPL-1.3c margin notes, side figures/tables, side citations & full-width floats",
        "description_zh": "由 Anton Vrba 维护的宽边注排版宏包 sidenotesplus（anton-vrba/sidenotesplus，LPPL-1.3c 协议）。兼容标准 article/book 等文档类并保留双面对称布局，提供浮动/固定边注、边栏图表与边栏表格、侧边题注（sidecaption）、红色修订批注（\\sidealert）、biblatex 边引文及跨越边栏的通栏大图。仅收录纯净源码与示例，已剔除预编译 PDF。",
        "description_en": "Margin-note and wide-float package by Anton Vrba (LPPL-1.3c). Preserves twoside symmetry across standard LaTeX classes with floating/fixed margin notes, margin figures and tables, side captions, toggleable red \\sidealert notes, biblatex side citations, and full-width spanning figures. Omitted prebuilt PDFs.",
        "lang": "en", "engine": "pdfLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "Anton Vrba", "upstream_url": "https://github.com/anton-vrba/sidenotesplus", "stars": 0,
        "entry": "tests-sidenoteplus.tex", "cls_file": "sidenotesplus.sty", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf tests-sidenoteplus.tex", "manual_cmd": "pdflatex tests-sidenoteplus.tex && pdflatex tests-sidenoteplus.tex",
        "compile_status": "verified",
        "tags": ["书籍", "边注", "教材排版", "Tufte", "LPPL-1.3c"],
        "highlights_zh": [
            "无需替换整个文档类即可给任意教材/讲义/报告加上 Tufte 式宽边注",
            "原生支持双面对称、边栏图表、侧边题注与跨越边栏的通栏大图",
            "内置可开关的 \\sidealert 修订提示与 biblatex 边引文接口",
            "pdfLaTeX 干净编译（rc=0，4 页，200.6 KB，5.5s）"
        ],
        "highlights_en": [
            "Adds Tufte-style wide margins to standard article/book classes without lock-in",
            "Preserves twoside symmetry with margin floats, side captions & full-width figures",
            "Includes toggleable red \\sidealert review marks and biblatex side citations",
            "Clean pdfLaTeX build (rc=0, 4 pages, 200.6 KB, 5.5s)"
        ],
        "options_table": [
            ("alerton", "批注开关", "启用", "关闭后自动隐藏所有 \\sidealert 修订提示"),
            ("tests-sidenoteplusRagged.tex", "左对齐示例", "-", "附带非两端对齐边注演示")
        ],
        "ai_tips_zh": [
            "配合 geometry 的 marginparwidth=55mm 和 marginparsep=10mm 可获得最佳教材阅读比例。"
        ],
        "troubleshooting_zh": [
            "示例已直接使用 TeX Live 自带 mwe 占位图，默认双遍 pdfLaTeX 零报错。"
        ],
    },
    {
        "id": "resumes/open-cv",
        "category": "resumes", "slug": "open-cv",
        "name_zh": "Open CV 模块化英荷双语简历与求职信套装（SourceSansPro）",
        "name_en": "Open CV Modular EN/NL XeLaTeX Resume & Cover Letter Suite (LPPL-1.3c)",
        "tagline_zh": "LPPL-1.3c 现代深蓝时间轴 + 技能标签胶囊简历，附英/荷双语求职信与 SIL-OFL 字体",
        "tagline_en": "LPPL-1.3c modern navy timeline CV + cover letter with bundled SIL-OFL SourceSansPro",
        "description_zh": "由 tobethieren 维护的现代化模块化简历与求职信套装（tobethieren/open-cv-template，LPPL-1.3c 协议）。完整涵盖英语（src/en/）与荷兰语（src/nl/）两套 CV 及配套求职信模板，采用深蓝垂直时间轴、精致图标与浅灰圆角技能标签胶囊，并内置完整 SIL-OFL 许可的 SourceSansPro 七字重字体。本仓库已移除占位头像照片及构建脚本并注释 \\photo/\\foto 调用，默认无头像干净开箱即用。",
        "description_en": "Modern modular CV and cover letter suite (LPPL-1.3c) supporting both English (src/en/) and Dutch (src/nl/). Features a refined navy timeline axis, crisp iconography, subtle gray skill pills, and 7 bundled SIL-OFL SourceSansPro weights. Stripped the photo placeholder, previews, and build scripts; commented optional \\photo/\\foto calls.",
        "lang": "en", "engine": "XeLaTeX", "license": "LPPL-1.3c", "origin": "github",
        "author": "tobethieren", "upstream_url": "https://github.com/tobethieren/open-cv-template", "stars": 0,
        "entry": "cv.tex", "cls_file": "src/shared/opencv.cls", "work_dir": "src/en",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex cv.tex", "manual_cmd": "xelatex cv.tex && xelatex cv.tex",
        "compile_status": "verified",
        "tags": ["简历", "求职信", "荷兰语", "时间轴", "LPPL-1.3c"],
        "highlights_zh": [
            "库内最具现代工程美感的简历模板之一：深蓝时间轴 + 圆角技能胶囊",
            "同时附带英语（src/en/）与荷兰语（src/nl/）CV 及配套求职信",
            "内置 7 字重 SIL-OFL SourceSansPro 字体，跨平台 XeLaTeX 排版完全一致",
            "XeLaTeX 干净编译（rc=0，2 页，38.1 KB，5.9s）"
        ],
        "highlights_en": [
            "Crisp modern navy timeline layout with rounded skill tags and icons",
            "Includes English & Dutch CV and matching cover letter templates",
            "Bundles 7 SIL-OFL SourceSansPro weights for identical cross-platform output",
            "Clean XeLaTeX build (rc=0, 2 pages, 38.1 KB, 5.9s)"
        ],
        "options_table": [
            ("src/en/cv.tex / letter.tex", "英文套装", "默认", "英文简历与配套求职信"),
            ("src/nl/cv.tex / brief.tex", "荷兰语套装", "-", "荷兰语本地化简历与求职信")
        ],
        "ai_tips_zh": [
            "请在 src/en 或 src/nl 工作目录下使用 XeLaTeX 编译，以便相对路径加载 ../../assets/fonts/ 字体。"
        ],
        "troubleshooting_zh": [
            "已注释 profile.tex / profiel.tex 中的可选头像引用，如需头像可自行填入图片后取消注释。"
        ],
    },
    {
        "id": "resumes/full-width-cv",
        "category": "resumes", "slug": "full-width-cv",
        "name_zh": "Full-Width 满宽学术与工业通用简历模板（Palatino，2026）",
        "name_en": "Full-Width Academic & Industry CV Template (Palatino, MIT, 2026)",
        "tagline_zh": "MIT 2026 极简 10.7 KB 满宽简历类，Palatino 衬线 + 青蓝分隔线 + 图标对齐",
        "tagline_en": "Lightweight 2026 MIT Palatino & teal full-width CV for academia and industry",
        "description_zh": "由 Ali Habibi 于 2026 年发布的满宽学术与工业双用简历模板（tahahb79/Full-Width-Academic-Industry-CV-Resume-Template，MIT 协议，仅 10.7 KB）。采用经典 Palatino 衬线排版与青蓝细分割线，去除冗余侧边栏以最大化信息密度，内置教育、论文发表、科研项目、工作经历、技能与推荐人区块，且全部个人字段均为干净占位符。",
        "description_en": "Clean full-width academic and industry CV template (MIT, 2026, 10.7 KB) by Ali Habibi. Pairs Palatino serif typography with crisp teal rules, inline icons, and zero wasted margins across education, publications, projects, experience, skills, and references. All sample fields use generic placeholders.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Ali Habibi", "upstream_url": "https://github.com/tahahb79/Full-Width-Academic-Industry-CV-Resume-Template", "stars": 0,
        "entry": "cv-template.tex", "cls_file": "resume.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf cv-template.tex", "manual_cmd": "pdflatex cv-template.tex && pdflatex cv-template.tex",
        "compile_status": "verified",
        "tags": ["简历", "学术简历", "Palatino", "ATS", "MIT"],
        "highlights_zh": [
            "2026 年极简轻量实现（仅 4 个纯文本文件，10.7 KB）",
            "Palatino 经典衬线 + 青蓝细横线，ATS 友好且兼顾高信息密度",
            "所有示例姓名、邮箱、电话与推荐人均为通用占位符，开箱即改",
            "pdfLaTeX 干净编译（rc=0，2 页，79.7 KB，2.3s）"
        ],
        "highlights_en": [
            "Minimal 2026 release (4 pure-text files, 10.7 KB)",
            "Palatino serif + teal section rules with high ATS readability",
            "Every contact and reference field is a clean generic placeholder",
            "Clean pdfLaTeX build (rc=0, 2 pages, 79.7 KB, 2.3s)"
        ],
        "options_table": [
            ("resume.cls", "文档类", "-", "封装顶部居中联系方式、区块标题与条目宏")
        ],
        "ai_tips_zh": [
            "如需压缩为一页单页简历，可将页边距与 \\vspace 略微收紧并精简推荐人区。"
        ],
        "troubleshooting_zh": [
            "全套零外部字体与图片依赖，在标准 TeX Live 下秒速编译。"
        ],
    },
    {
        "id": "thesis/dccuchile-tesis",
        "category": "thesis", "slug": "dccuchile-tesis",
        "name_zh": "智利大学（U. de Chile）FCFM 官方西语学位论文文档类",
        "name_en": "Universidad de Chile FCFM Spanish Thesis Class (umemoria.cls, MIT)",
        "tagline_zh": "拉美智利 MIT 西班牙语本/硕学位论文官方模板（umemoria.cls），清爽极简零依赖",
        "tagline_en": "Official MIT Spanish thesis & memoria class from Universidad de Chile FCFM (LATAM)",
        "description_zh": "由智利大学物理与数学科学学院（FCFM, Universidad de Chile）开源维护的西班牙语学位论文与毕业设计文档类（dccuchile/memoria-tesis-latex，MIT 协议，仅 24 KB）。支持 Memoria de Título 与 Tesis de Magíster 双学位模式，涵盖西语封面、指导教师与答辩委员会、致谢、自动目录、分章正文、附录与参考文献。已剥离校徽与学院 PDF，改为 LOGO 安全占位框并调整间距消除文字接触。",
        "description_en": "Official Spanish thesis and memoria class from FCFM at Universidad de Chile (MIT, 24 KB). Supports both undergraduate Memoria and MSc Tesis layouts with committee frontmatter, acknowledgments, TOC, chapters, appendices, and BibTeX. Stripped university crest PDFs in favor of a spaced LOGO placeholder and mwe sample figure.",
        "lang": "es", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "ADI / FCFM, Universidad de Chile", "upstream_url": "https://github.com/dccuchile/memoria-tesis-latex", "stars": 0,
        "entry": "main.tex", "cls_file": "umemoria.cls", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf main.tex", "manual_cmd": "pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex",
        "compile_status": "verified",
        "tags": ["学位论文", "智利", "拉美", "西班牙语", "MIT"],
        "highlights_zh": [
            "补齐拉美智利顶尖高校西班牙语学位论文官方模板（仅 24 KB）",
            "清晰分章组织（intro / cap2 / cap3 / conclu / anexoA / bibliografia.bib）",
            "已剥离校徽 PDF 并修正 umemoria.cls 占位框与文字间距",
            "pdfLaTeX 干净编译（rc=0，20 页，133.9 KB，4.9s）"
        ],
        "highlights_en": [
            "Adds Universidad de Chile's official Spanish thesis class (only 24 KB)",
            "Clean multi-file chapter layout with bibliography and appendices",
            "Stripped crest PDFs and refined LOGO box spacing on the title page",
            "Clean pdfLaTeX build (rc=0, 20 pages, 133.9 KB, 4.9s)"
        ],
        "options_table": [
            ("umemoria.cls", "论文类", "MIT", "支持 Memoria（本科）与 Tesis（硕士）选项")
        ],
        "ai_tips_zh": [
            "编译后运行 bibtex main 即可生成西班牙语规范参考文献表。"
        ],
        "troubleshooting_zh": [
            "已为 umemoria.cls 中的 imagenes/escudoU2014.pdf 添加 \\IfFileExists 安全占位框（1.4cm + 0.35cm 间距）。"
        ],
    },
    {
        "id": "homework-exams/bracu-exam",
        "category": "homework-exams", "slug": "bracu-exam",
        "name_zh": "孟加拉国 BRAC 大学标准考试试卷模板（南亚高校）",
        "name_en": "BRAC University Exam Paper Template (Bangladesh, South Asia, MIT)",
        "tagline_zh": "南亚孟加拉国 MIT 轻量 exam.cls 试卷模板，含分卷、右栏分值、多图题与四类答题区",
        "tagline_en": "South Asian MIT exam.cls paper template with parts, MCQ, figure grids & 4 answer areas",
        "description_zh": "由 Mahdi Moosa 为孟加拉国 BRAC 大学编写的轻量级标准试卷模板（mahdi-moosa/bracu_exam_template，MIT 协议，仅 5.8 KB）。基于 exam.cls，内置课程信息宏与学生姓名/学号卷头、Part A/B 分卷与连续题号继承、右栏括号分值、单行选择题、三列并行插图题，以及留白、横线、方框、虚线与短填词行五种答题区样式。已移除校徽 PDF 并替换为 LOGO 占位框与 mwe 示例图。",
        "description_en": "Lightweight exam.cls paper template from BRAC University, Bangladesh (MIT, 5.8 KB). Expands South Asian coverage beyond India with course-header macros, Part A/B question numbering, right-margin bracketed points, inline MCQs, 3-up figure rows, and blank/ruled/boxed/dotted/short answer spaces. Replaced crest PDFs with LOGO and mwe placeholders.",
        "lang": "en", "engine": "pdfLaTeX", "license": "MIT", "origin": "github",
        "author": "Mahdi Moosa", "upstream_url": "https://github.com/mahdi-moosa/bracu_exam_template", "stars": 0,
        "entry": "bracu_exam_template.tex", "cls_file": "exam.cls (TeX Live)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -pdf bracu_exam_template.tex", "manual_cmd": "pdflatex bracu_exam_template.tex && pdflatex bracu_exam_template.tex",
        "compile_status": "verified",
        "tags": ["试卷", "考试", "孟加拉国", "南亚", "MIT"],
        "highlights_zh": [
            "将南亚高校覆盖由印度拓展至第二国（孟加拉国 BRAC University）",
            "一次性演示五种常见卷面答题区（留白/横线/方框/虚线/短填空）",
            "仅 3 个文件（5.8 KB），已移除校徽 PDF 并使用 mwe 占位图",
            "pdfLaTeX 干净编译（rc=0，2 页，102.3 KB，1.8s）"
        ],
        "highlights_en": [
            "Second South Asian country represented in the hub (Bangladesh)",
            "Demonstrates blank, ruled, boxed, dotted, and short answer areas",
            "Tiny 5.8 KB footprint with LOGO and mwe figure placeholders",
            "Clean pdfLaTeX build (rc=0, 2 pages, 102.3 KB, 1.8s)"
        ],
        "options_table": [
            ("\\courseCode / \\examMarks", "卷头宏", "-", "集中管理课程号、学期、时长与总分"),
            ("\\printanswers", "答案开关", "可选", "可快速切换学生卷与参考答案卷")
        ],
        "ai_tips_zh": [
            "将 \\documentclass[12pt]{exam} 改为 [12pt,answers] 即可一键导出含标准答案的教师阅卷版。"
        ],
        "troubleshooting_zh": [
            "已将原示例中的 5 处校徽图替换为卷头 LOGO 占位框与 mwe example-image-a/b/c。"
        ],
    },
    {
        "id": "notes/chitshit",
        "category": "notes", "slug": "chitshit",
        "name_zh": "Chitshit 7 栏横版彩色语义高密度考前速查卡（2025）",
        "name_en": "Chitshit 7-Column Landscape Semantic Exam Cheatsheet (MIT, 2025)",
        "tagline_zh": "MIT 2025 超高密度 A4 横版 7 栏 5pt 速查表，黄底荧光横幅 + 4 色语义标记",
        "tagline_en": "MIT 2025 ultra-dense A4-landscape 7-column 5pt reference sheet w/ semantic colors",
        "description_zh": "由 Puyan 于 2025 年发布的超高信息密度考前速查卡模板（Purestone/chitshit，MIT 协议，零图片纯文本）。采用 A4 横版 7 栏、5pt 紧凑排版与极窄页边距，通过荧光黄主题横幅（\\hlhighlight）及蓝/青/紫/绿四色语义命令（\\sectitle、\\concept、\\procname、\\category）实现极速视觉检索。附带自述用法卡与两份计算机课程示例。已为未安装的 Verdana 字体添加 \\IfFontExistsTF -> texgyreheros 开源回退。",
        "description_en": "Ultra-dense A4-landscape 7-column 5pt reference sheet template (MIT, 2025, zero assets). Uses yellow section banners and 4 semantic accent commands (title, concept, process, category) for rapid exam lookup. Bundles a self-documenting meta sheet plus two CS course examples. Added portable \\IfFontExistsTF Verdana -> texgyreheros fallback.",
        "lang": "en", "engine": "XeLaTeX", "license": "MIT", "origin": "github",
        "author": "Puyan", "upstream_url": "https://github.com/Purestone/chitshit", "stars": 0,
        "entry": "meta_cheatsheet.tex", "cls_file": "article + multicol (7 cols)", "work_dir": ".",
        "compile_cmd": "latexmk -norc -no-shell-escape -xelatex meta_cheatsheet.tex", "manual_cmd": "xelatex meta_cheatsheet.tex && xelatex meta_cheatsheet.tex",
        "compile_status": "verified",
        "tags": ["速查卡", "复习", "A4横版", "7栏", "MIT"],
        "highlights_zh": [
            "与库内 3 栏数学速查卡明显区分：主打 7 栏 5pt 极高密度知识索引",
            "内置荧光黄主题条 + 四色语义标签宏，考场翻阅定位效率极高",
            "零位图纯文本，已添加 Verdana -> TeX Gyre Heros 自动开源字体回退",
            "XeLaTeX 干净编译（rc=0，1 页满版 7 栏，51.6 KB，4.0s）"
        ],
        "highlights_en": [
            "Distinct from existing 3-column cheatsheets: ultra-dense 7-column 5pt grid",
            "Yellow section highlights + 4-color semantic markup for instant lookup",
            "Zero-asset pure text with portable Verdana -> TeX Gyre Heros fallback",
            "Clean XeLaTeX build (rc=0, 1 dense landscape page, 51.6 KB, 4.0s)"
        ],
        "options_table": [
            ("multicols{7}", "栏数配置", "7 栏", "可自由调整为 6/8/9 栏"),
            ("\\fontsize{5pt}{5pt}", "字号密度", "5pt", "可调至 4.5pt 以容纳更多条目")
        ],
        "ai_tips_zh": [
            "另有 COMP5310_cheatsheet.tex 与 INFO6007_cheatsheet.tex 两份完整实战范例可参考。"
        ],
        "troubleshooting_zh": [
            "已将 meta_cheatsheet.tex 与 INFO6007_cheatsheet.tex 中的 Verdana 包裹 \\IfFontExistsTF 安全回退。"
        ],
    },
]

def assert_no_emoji(text, ctx):
    # Check common emoji unicode ranges
    emoji_re = re.compile(
        "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F1E6-\U0001F1FF]"
    )
    m = emoji_re.search(text)
    if m:
        raise ValueError(f"Emoji detected in {ctx}: {repr(m.group(0))}")

def build_template_readme(t, prev_info, commit_info):
    cat = next(c for c in CATEGORIES if c["id"] == t["category"])
    sha_short = commit_info.get("commit", "")[:8] if commit_info else ""
    if t["origin"] == "original":
        upstream_line = "本仓库原创模板（Original Local Template）"
    else:
        slug_disp = t["upstream_url"].replace("https://github.com/", "")
        upstream_line = f"[{slug_disp}]({t['upstream_url']})" + (f" (`{sha_short}`)" if sha_short else "")

    status_txt = (
        "已通过本地编译验证 (`rc=0`)"
        if t["compile_status"] == "verified"
        else "上游依赖 `fontawesome6`（详见排查说明，仓库附上游预编译 PDF）"
    )
    opts_rows = "\n".join(f"| `{a}` | {b} | `{c}` | {d} |" for a, b, c, d in t["options_table"])
    ai_bullets = "\n".join(f"- {tip}" for tip in t["ai_tips_zh"])
    faq_bullets = "\n".join(f"- {f}" for f in t["troubleshooting_zh"])
    pages = prev_info["total_pages"]
    work_suffix = f"/{t['work_dir']}" if t["work_dir"] != "." else ""

    md = f"""# {t['name_zh']} — 使用与编译指南

> **English Title**: {t['name_en']}  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览]({PAGES_URL})

{t['description_zh']}

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | {cat['name_zh']} / {cat['name_en']} |
| **语言支持** | `{t['lang']}` |
| **推荐编译引擎** | **{t['engine']}** |
| **主入口文件** | `{t['entry']}` |
| **核心类/样式** | `{t['cls_file']}` |
| **示例页数** | {pages} 页 |
| **开源协议** | `{t['license']}` |
| **作者 / 原始地址** | {t['author']} · {upstream_line} |
| **本地编译状态** | {status_txt} |

---

## 编译方式

### 一键编译（推荐）

```bash
cd {t['id']}{work_suffix}
{t['compile_cmd']}
```

### 手动分步编译

```bash
cd {t['id']}{work_suffix}
{t['manual_cmd']}
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`{t['engine'].lower()}`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
{opts_rows}

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

{ai_bullets}
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `{t['license']}`，原始来源为 {upstream_line}，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

{faq_bullets}

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：{PAGES_URL}
"""
    assert_no_emoji(md, f"{t['id']}/README.md")
    return md

def build_showcase_readme(t, prev_info, commit_info):
    cat = next(c for c in CATEGORIES if c["id"] == t["category"])
    source_line = (
        "Original local template"
        if t["origin"] == "original"
        else f"[{t['upstream_url']}]({t['upstream_url']})"
    )
    hl_zh = "\n".join(f"- {h}" for h in t["highlights_zh"])
    hl_en = "\n".join(f"- {h}" for h in t["highlights_en"])
    mods = []
    for i, p in enumerate(prev_info["previews"], start=1):
        kind = "局部模块特写" if p.get("is_crop") else f"第 {p['page']} 页"
        mods.append(
            f"### {i}. {p['label_zh']} ({p['label_en']})\n\n"
            f"> 来源：{kind} · 尺寸：{p['width']}x{p['height']} px\n\n"
            f"![{p['label_zh']}](./previews/{p['stem']}.png)\n"
        )
    mods_md = "\n---\n\n".join(mods)

    md = f"""# {t['name_zh']} — 模块截图与特点展示

> **English Title**: {t['name_en']}  
> **Navigation**: [使用与 AI 编译指南 (`README.md`)](./README.md) · [返回总目录](../../README.md) · [GitHub Pages 在线浏览]({PAGES_URL})

![封面预览](./previews/{prev_info['previews'][0]['stem']}.png)

---

## 核心特点

### 中文说明
{hl_zh}

### English Highlights
{hl_en}

- **分类**：{cat['name_zh']} ({cat['name_en']})
- **引擎 / 协议**：`{t['engine']}` / `{t['license']}`
- **原始地址**：{source_line}
- **标签**：`{', '.join(t['tags'])}`

---

## 模块截图

以下截图均由真实编译 PDF（`{prev_info['pdf']}`，共 {prev_info['total_pages']} 页）通过 PyMuPDF 渲染生成：

{mods_md}

---

## 下一步

- 前往 [`README.md`](./README.md) 查看完整编译步骤、选项说明与 AI 改写规范。
- 前往 [GitHub Pages 模板库]({PAGES_URL}) 可视化对比同类模板并参与投票。
"""
    assert_no_emoji(md, f"{t['id']}/README_SHOWCASE.md")
    return md

def build_root_readme(catalog, collections):
    total_tpl = len(catalog)
    total_cats = len(CATEGORIES)
    total_shots = sum(len(t["previews"]) for t in catalog)
    cat_counts = {c["id"]: sum(1 for t in catalog if t["category"] == c["id"]) for c in CATEGORIES}
    total_slides = cat_counts.get("slides", 0)
    total_thesis = cat_counts.get("thesis", 0)

    mega_rows = "\n".join(
        f"| **{c['name']}** | `{c['license']}` | `{c['stars']}` | `{c['size_mb']} MB` | {c['desc_zh']} | [{c['repo']}]({c['url']}) |"
        for c in collections.get("mega_collections", [])
    )
    uni_rows = "\n".join(
        f"| `{u['region']}` | **{u['university']}** | `{u['license']}` | `{u['stars']}` | {u['note']} | [{u['repo']}]({u['url']}) |"
        for u in collections.get("university_directory", [])
    )

    zh_sections, en_sections = [], []
    for cat in CATEGORIES:
        items = [t for t in catalog if t["category"] == cat["id"]]
        if not items:
            continue
        r_zh, r_en = [], []
        for t in items:
            cover = t["previews"][0]["png"]
            status = "Verified" if t["compile_status"] == "verified" else "Extra Pkg"
            src_zh = "本仓库原创" if t["origin"] == "original" else f"[上游仓库]({t['upstream_url']})"
            src_en = "Original" if t["origin"] == "original" else f"[Upstream]({t['upstream_url']})"
            r_zh.append(
                f"| <img src=\"{cover}\" width=\"104\" alt=\"{t['name_zh']}\"/> "
                f"| **{t['name_zh']}**<br/><sub>{t['tagline_zh']}</sub> "
                f"| `{t['engine']}` | `{t['license']}` | `{status}` | {src_zh} "
                f"| [使用/AI指南](./{t['id']}/README.md)<br/>[模块截图](./{t['id']}/README_SHOWCASE.md) |"
            )
            r_en.append(
                f"| <img src=\"{cover}\" width=\"104\" alt=\"{t['name_en']}\"/> "
                f"| **{t['name_en']}**<br/><sub>{t['tagline_en']}</sub> "
                f"| `{t['engine']}` | `{t['license']}` | `{status}` | {src_en} "
                f"| [Guide](./{t['id']}/README.md)<br/>[Showcase](./{t['id']}/README_SHOWCASE.md) |"
            )
        zh_sections.append(
            f"### {cat['name_zh']} ({len(items)})\n\n"
            "| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |\n"
            "| :---: | --- | :---: | :---: | :---: | :---: | :---: |\n"
            + "\n".join(r_zh)
        )
        en_sections.append(
            f"### {cat['name_en']} ({len(items)})\n\n"
            "| Preview | Template | Engine | License | Status | Source | Docs |\n"
            "| :---: | --- | :---: | :---: | :---: | :---: | :---: |\n"
            + "\n".join(r_en)
        )

    zh_dir_md = "\n\n".join(zh_sections)
    en_dir_md = "\n\n".join(en_sections)

    md = f"""# Awesome LaTeX Templates Hub

<div align="center">

**{total_tpl} 套精选开源 LaTeX 模板 · {total_cats} 大分类 · {total_shots} 张真实编译截图 · 含 {total_slides} 套 Beamer 主题与国内外高校汇总**

[![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-Live_Gallery_%26_Voting-111827?style=flat-square&logo=githubpages&logoColor=white)]({PAGES_URL})
[![License: MIT](https://img.shields.io/badge/License-MIT-2563eb?style=flat-square)](./LICENSE)
[![Templates](https://img.shields.io/badge/Templates-{total_tpl}-334155?style=flat-square)](#模板总目录)
[![Beamer](https://img.shields.io/badge/Beamer_Themes-{total_slides}-475569?style=flat-square)](#模板总目录)
[![Previews](https://img.shields.io/badge/Screenshots-{total_shots}-64748b?style=flat-square)](#模板总目录)

**[中文文档](#中文文档)** · **[English Documentation](#english-documentation)** · **[在线可视化站点]({PAGES_URL})** · **[第三方协议清单](./THIRD_PARTY_LICENSES.md)**

</div>

---

<a id="中文文档"></a>
## 中文文档

这是一个面向人类研究者、学生与 **AI Agent** 的精选开源 LaTeX 模板库。全部模板已按类别归档、完成本地编译与模块截图渲染，所有非原创模板均明确标注原始仓库地址与开源协议。

每个模板目录均配备两份独立 README：

1. **`README.md`**：编译引擎、一键与手动命令、参数选项、AI 改写防踩坑规范与 FAQ。
2. **`README_SHOWCASE.md`**：核心特点汇总与所有主要模块的真实渲染截图。

同时提供 **[GitHub Pages 可视化模板库]({PAGES_URL})**，支持分类检索、引擎/协议/语言筛选、模块截图轮播预览、一键复制编译命令，并基于 GitHub Issues Reaction 提供真实共享的模板投票排行榜。

### 目录结构

```text
latex-templates-hub/
|-- slides/              # 演示文稿 Beamer（{total_slides} 套）
|-- thesis/              # 学位论文（{total_thesis} 套）
|-- books/               # 书籍与教材（{cat_counts.get('books', 0)} 套）
|-- papers/              # 学术论文与预印本（{cat_counts.get('papers', 0)} 套）
|-- resumes/             # 简历与 CV（{cat_counts.get('resumes', 0)} 套）
|-- posters/             # 学术海报（{cat_counts.get('posters', 0)} 套）
|-- notes/               # 笔记与速查表（{cat_counts.get('notes', 0)} 套）
|-- homework-exams/      # 作业、实验报告、试卷与基金申请（{cat_counts.get('homework-exams', 0)} 套）
|-- diagrams/            # 科研绘图与 TikZ（{cat_counts.get('diagrams', 0)} 套）
|-- catalog/             # 结构化 JSON 数据清单
|-- docs/                # GitHub Pages 静态站点
|-- scripts/             # 截图渲染、文档生成与投票同步脚本
|-- LICENSE              # 仓库主体 MIT 协议
`-- THIRD_PARTY_LICENSES.md  # 所有非原创模板的原始地址与协议清单
```

<a id="模板总目录"></a>
### 模板总目录

> 状态说明：`Verified` 表示本地 TeX Live 2025 编译通过；`Extra Pkg` 表示上游需要额外安装 `fontawesome6`（已保留上游编译 PDF 供预览）。

{zh_dir_md}

### 超大 LaTeX 集合仓库导航（Mega Collections）

> 为保持本仓库轻快可直接克隆，以下百兆级合集或总索引仓库通过外部链接统一归档（完整数据见 [`catalog/collections.json`](./catalog/collections.json)）：

| 集合名称 | 协议 | 星标 | 约体积 | 说明 | 原始地址 |
| --- | :---: | :---: | :---: | --- | --- |
{mega_rows}

### 国内外更多高校论文模板索引（外部参考）

| 地区 | 高校 / 机构 | 协议 | 星标 | 备注 | 原始地址 |
| :---: | --- | :---: | :---: | --- | --- |
{uni_rows}

### 快速开始

```bash
git clone {REPO_URL}.git
cd {REPO_NAME}

# 进入任意模板目录编译（示例：高显经典力学教材模板）
cd books/gaoxian-classical-mechanics
latexmk
```

### 协议说明

本仓库的编排结构、脚本、双语文档、GitHub Pages 站点与原创模板 `books/gaoxian-classical-mechanics` 采用 **[MIT 协议](./LICENSE)**。所有非原创模板均标注原始仓库地址并保留其原始开源协议（MIT / LPPL-1.3c / Apache-2.0 / Unlicense / CC-BY-SA-4.0），详见 **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)**。

---

<a id="english-documentation"></a>
## English Documentation

**Awesome LaTeX Templates Hub** is a curated collection of **{total_tpl} open-source LaTeX templates** across **{total_cats} categories** (including **{total_slides} Beamer presentation themes** and **{total_thesis} university thesis classes**), verified locally with **{total_shots} rendered module screenshots**.

Every non-original template explicitly credits its upstream repository URL and original license. Each template folder includes:

1. **`README.md`** — Human- and AI-agent-friendly build guide, class options, editing conventions, and troubleshooting.
2. **`README_SHOWCASE.md`** — Key highlights and high-resolution rendered screenshots for every core module.

Visit the **[Interactive GitHub Pages Gallery]({PAGES_URL})** to filter by category, engine, language, or license, inspect module screenshots, copy compile commands, and vote via live GitHub Issues reactions.

### Template Directory

{en_dir_md}

### Quick Start

```bash
git clone {REPO_URL}.git
cd {REPO_NAME}

cd slides/arguelles-beamer
latexmk -lualatex demo-arguelles.tex
```

### License & Attribution

Curation, scripts, documentation, the GitHub Pages site, and the original template `books/gaoxian-classical-mechanics` are released under the **[MIT License](./LICENSE)**. Third-party templates remain under their respective upstream licenses, listed in **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)**.
"""
    assert_no_emoji(md, "README.md")
    return md

def build_third_party_licenses(catalog, commits):
    rows = []
    for t in catalog:
        c = commits.get(t["id"], {})
        sha = c.get("commit", "-")[:10] if (c and t["origin"] != "original") else "original"
        src = "Original local template" if t["origin"] == "original" else f"[{t['upstream_url']}]({t['upstream_url']})"
        rows.append(f"| `{t['id']}` | {t['author']} | `{t['license']}` | `{sha}` | {src} |")
    md = """# Third-Party Licenses & Attribution

The curation, directory organization, build/preview scripts, bilingual documentation, GitHub Pages site, and the original template `books/gaoxian-classical-mechanics` are licensed under the **[MIT License](./LICENSE)**.

All non-original templates remain licensed under their respective upstream open-source licenses below. When redistributing modified versions, please comply with upstream license requirements (including LPPL-1.3c file-renaming rules and CC-BY-SA-4.0 attribution/share-alike for `slides/moloch`).

| Template Path | Author | License | Commit | Upstream URL |
| --- | --- | :---: | :---: | --- |
""" + "\n".join(rows) + "\n"
    assert_no_emoji(md, "THIRD_PARTY_LICENSES.md")
    return md

def main():
    commits = json.load(open(os.path.join(BASE, "catalog", "upstream_commits.json"), encoding="utf-8"))
    previews = json.load(open(os.path.join(BASE, "catalog", "previews_manifest.json"), encoding="utf-8"))
    compile_rep = json.load(open(os.path.join(BASE, "catalog", "compile_report.json"), encoding="utf-8"))

    # Preserve existing vote issue numbers if already assigned
    existing_issues = {}
    existing_comments = {}
    old_cat_path = os.path.join(BASE, "catalog", "templates.json")
    if os.path.exists(old_cat_path):
        old_cat = json.load(open(old_cat_path, encoding="utf-8"))
        for ot in old_cat.get("templates", []):
            if ot.get("vote_comment_id"):
                existing_comments[ot["id"]] = ot["vote_comment_id"]
            elif ot.get("vote_issue_number"):
                existing_issues[ot["id"]] = ot["vote_issue_number"]

    catalog = []
    for t in TEMPLATES:
        tid = t["id"]
        prev_info = previews[tid]
        commit_info = commits.get(tid)
        build_info = compile_rep.get(tid, {})

        t_dir = os.path.join(BASE, tid)
        with open(os.path.join(t_dir, "README.md"), "w", encoding="utf-8") as f:
            f.write(build_template_readme(t, prev_info, commit_info))
        with open(os.path.join(t_dir, "README_SHOWCASE.md"), "w", encoding="utf-8") as f:
            f.write(build_showcase_readme(t, prev_info, commit_info))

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
        entry["vote_issue_number"] = existing_issues.get(tid)
        if tid in existing_comments:
            entry["vote_comment_id"] = existing_comments[tid]
        catalog.append(entry)

    payload = {
        "repo_owner": REPO_OWNER,
        "repo_name": REPO_NAME,
        "repo_url": REPO_URL,
        "pages_url": PAGES_URL,
        "categories": CATEGORIES,
        "templates": catalog,
    }
    with open(old_cat_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)
    os.makedirs(os.path.join(BASE, "docs", "data"), exist_ok=True)
    with open(os.path.join(BASE, "docs", "data", "templates.json"), "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    cols_path = os.path.join(BASE, "catalog", "collections.json")
    collections = json.load(open(cols_path, encoding="utf-8")) if os.path.exists(cols_path) else {}
    with open(os.path.join(BASE, "README.md"), "w", encoding="utf-8") as f:
        f.write(build_root_readme(catalog, collections))
    with open(os.path.join(BASE, "THIRD_PARTY_LICENSES.md"), "w", encoding="utf-8") as f:
        f.write(build_third_party_licenses(catalog, commits))

    print(f"OK: generated zero-emoji docs for {len(catalog)} templates across {len(CATEGORIES)} categories.")

if __name__ == "__main__":
    main()
