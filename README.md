# 📚 Awesome LaTeX Templates Hub · 精选开源 LaTeX 模板库

<div align="center">

**精选 18 套高质量 LaTeX 模板 · 8 大分类 · 92 张真实编译模块截图 · 双 README（人类/AI 编译指南 + 截图展示）**

[![GitHub Pages](https://img.shields.io/badge/🌐_GitHub_Pages-可视化浏览与投票-2563eb?style=for-the-badge)](https://suiyuemenghen.github.io/latex-templates-hub/)
[![License: MIT](https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge)](./LICENSE)
[![Templates](https://img.shields.io/badge/Templates-18-f59e0b?style=for-the-badge)](#模板总目录)
[![Screenshots](https://img.shields.io/badge/Previews-92_PNGs-8b5cf6?style=for-the-badge)](#模板总目录)

**[🇨🇳 中文说明](#中文说明)** · **[🇺🇸 English Documentation](#english-documentation)** · **[🌐 在线可视化检索与排行榜](https://suiyuemenghen.github.io/latex-templates-hub/)**

</div>

---

<a id="中文说明"></a>
## 🇨🇳 中文说明

这是一个面向**人类研究者/学生与 AI Agent** 的精选开源 LaTeX 模板集合仓库。所有模板均已分类整理、本地验证编译并生成真实 PDF 模块截图；**每个模板目录都配备两份独立文档**：

1. **`README.md`**：完整的编译命令、文档类选项、目录结构、AI 改写防踩坑规范与常见问题排查。
2. **`README_SHOWCASE.md`**：高清封面与各个核心模块（目录、例题框、公式、三线表、旁注、幻灯片、简历分区等）的真实渲染截图与亮点总结。

同时提供 **[GitHub Pages 可视化模板库](https://suiyuemenghen.github.io/latex-templates-hub/)**，支持按分类/引擎/语言/协议检索、预览各模块高清轮播图、一键复制编译命令，并基于 **GitHub Issues Reactions（👍）** 提供真实共享的模板投票与热门排行榜！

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

### 📘 书籍与教材（4）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="books/gaoxian-classical-mechanics/previews/01-cover.png" width="110" alt="经典力学（高显）风格教材模板"/> | **经典力学（高显）风格教材模板**<br/><sub>严格还原科学出版社《经典力学》版面风格的物理/理工教材模板</sub> | `XeLaTeX` | `MIT` | ✅ | [📖 使用/AI指南](./books/gaoxian-classical-mechanics/README.md)<br/>[🖼️ 模块截图](./books/gaoxian-classical-mechanics/README_SHOWCASE.md) |
| <img src="books/elegantbook/previews/01-cover.png" width="110" alt="ElegantBook 优雅书籍模板"/> | **ElegantBook 优雅书籍模板**<br/><sub>中文社区极具代表性的中英双语书籍与讲义模板</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./books/elegantbook/README.md)<br/>[🖼️ 模块截图](./books/elegantbook/README_SHOWCASE.md) |
| <img src="books/kaobook/previews/01-cover.png" width="110" alt="kaobook 旁注风格学术书籍模板"/> | **kaobook 旁注风格学术书籍模板**<br/><sub>融合 Tufte 风格旁注栏与现代排版美学的多功能学术书/讲义模板</sub> | `pdfLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./books/kaobook/README.md)<br/>[🖼️ 模块截图](./books/kaobook/README_SHOWCASE.md) |
| <img src="books/latex-mimosis/previews/01-cover.png" width="110" alt="latex-mimosis 极简现代专著/论文模板"/> | **latex-mimosis 极简现代专著/论文模板**<br/><sub>受排版圣经启发、极简优雅的 LuaLaTeX 专著与学位论文模板</sub> | `LuaLaTeX` | `MIT` | ✅ | [📖 使用/AI指南](./books/latex-mimosis/README.md)<br/>[🖼️ 模块截图](./books/latex-mimosis/README_SHOWCASE.md) |

### 🎓 学位论文（2）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="thesis/thuthesis/previews/01-cover.png" width="110" alt="ThuThesis 清华大学学位论文模板"/> | **ThuThesis 清华大学学位论文模板**<br/><sub>国内最成熟、维护最活跃的高校学位论文 LaTeX 标杆模板</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./thesis/thuthesis/README.md)<br/>[🖼️ 模块截图](./thesis/thuthesis/README_SHOWCASE.md) |
| <img src="thesis/ustcthesis/previews/01-cover.png" width="110" alt="ustcthesis 中国科学技术大学学位论文模板"/> | **ustcthesis 中国科学技术大学学位论文模板**<br/><sub>现代 LaTeX3 架构编写、支持 unicode-math 的中科大学位论文模板</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./thesis/ustcthesis/README.md)<br/>[🖼️ 模块截图](./thesis/ustcthesis/README_SHOWCASE.md) |

### 📄 学术论文与预印本（2）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="papers/arxiv-style/previews/01-title-abstract.png" width="110" alt="arxiv-style 经典预印本论文模板"/> | **arxiv-style 经典预印本论文模板**<br/><sub>基于 NeurIPS 美学、极简利落的 arXiv 预印本标准模板</sub> | `pdfLaTeX` | `MIT` | ✅ | [📖 使用/AI指南](./papers/arxiv-style/README.md)<br/>[🖼️ 模块截图](./papers/arxiv-style/README_SHOWCASE.md) |
| <img src="papers/elegantpaper/previews/01-title.png" width="110" alt="ElegantPaper 工作论文模板"/> | **ElegantPaper 工作论文模板**<br/><sub>优雅的中英文学术工作论文、课程论文与技术报告模板</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./papers/elegantpaper/README.md)<br/>[🖼️ 模块截图](./papers/elegantpaper/README_SHOWCASE.md) |

### 🎞️ 演示文稿（3）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="slides/moloch/previews/01-title.png" width="110" alt="Moloch 现代极简 Beamer 主题"/> | **Moloch 现代极简 Beamer 主题**<br/><sub>经典 Metropolis Beamer 主题的现代活跃维护版，极简高级</sub> | `LuaLaTeX` | `CC-BY-SA-4.0` | ✅ | [📖 使用/AI指南](./slides/moloch/README.md)<br/>[🖼️ 模块截图](./slides/moloch/README_SHOWCASE.md) |
| <img src="slides/sjtubeamer/previews/01-cover.png" width="110" alt="SJTUBeamer 上海交通大学 Beamer 主题"/> | **SJTUBeamer 上海交通大学 Beamer 主题**<br/><sub>视觉设计极其惊艳的 16:9 高校中英文 Beamer 演示主题</sub> | `XeLaTeX` | `Apache-2.0` | ✅ | [📖 使用/AI指南](./slides/sjtubeamer/README.md)<br/>[🖼️ 模块截图](./slides/sjtubeamer/README_SHOWCASE.md) |
| <img src="slides/thu-beamer-theme/previews/01-cover.png" width="110" alt="THU-Beamer-Theme 清华大学 Beamer 主题"/> | **THU-Beamer-Theme 清华大学 Beamer 主题**<br/><sub>简洁耐看、开箱即用的经典清华紫中文答辩/开题 Beamer 模板</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./slides/thu-beamer-theme/README.md)<br/>[🖼️ 模块截图](./slides/thu-beamer-theme/README_SHOWCASE.md) |

### 📝 笔记与讲义（1）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="notes/elegantnote/previews/01-cover.png" width="110" alt="ElegantNote 优雅笔记与讲义模板"/> | **ElegantNote 优雅笔记与讲义模板**<br/><sub>专为 Pad/Kindle 阅读与日常课程笔记优化的护眼双语模板</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./notes/elegantnote/README.md)<br/>[🖼️ 模块截图](./notes/elegantnote/README_SHOWCASE.md) |

### 👤 简历（3）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="resumes/awesome-cv/previews/01-page1.png" width="110" alt="Awesome-CV 现代高颜值简历模板"/> | **Awesome-CV 现代高颜值简历模板**<br/><sub>GitHub 近 3 万星现象级简历、学术 CV 与求职信套装</sub> | `LuaLaTeX` | `LPPL-1.3c` | ⚠️ | [📖 使用/AI指南](./resumes/awesome-cv/README.md)<br/>[🖼️ 模块截图](./resumes/awesome-cv/README_SHOWCASE.md) |
| <img src="resumes/billryan-resume/previews/01-full.png" width="110" alt="billryan/resume 中英文优雅 XeLaTeX 简历"/> | **billryan/resume 中英文优雅 XeLaTeX 简历**<br/><sub>超 1.1 万星的经典中英文双语简历模板，支持照片位与技能条</sub> | `XeLaTeX` | `MIT` | ✅ | [📖 使用/AI指南](./resumes/billryan-resume/README.md)<br/>[🖼️ 模块截图](./resumes/billryan-resume/README_SHOWCASE.md) |
| <img src="resumes/sb2nov-resume/previews/01-full.png" width="110" alt="sb2nov/resume 极简工程师单页简历"/> | **sb2nov/resume 极简工程师单页简历**<br/><sub>硅谷程序员与 ATS 机筛最爱用的单文件极简一页简历</sub> | `pdfLaTeX` | `MIT` | ✅ | [📖 使用/AI指南](./resumes/sb2nov-resume/README.md)<br/>[🖼️ 模块截图](./resumes/sb2nov-resume/README_SHOWCASE.md) |

### 🖼️ 学术海报（1）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="posters/gemini-poster/previews/01-full.png" width="110" alt="gemini 现代极简学术海报模板"/> | **gemini 现代极简学术海报模板**<br/><sub>基于 beamerposter 的现代大气 A0 学术会议海报，内置 16+ 高校配色</sub> | `LuaLaTeX` | `MIT` | ✅ | [📖 使用/AI指南](./posters/gemini-poster/README.md)<br/>[🖼️ 模块截图](./posters/gemini-poster/README_SHOWCASE.md) |

### 📐 作业与试卷（2）

| 预览 | 模板名称与简介 | 引擎 | 协议 | 本地编译 | 文档链接 |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="homework-exams/latex-homework/previews/01-cover.png" width="110" alt="latex-homework 经典课程作业模板"/> | **latex-homework 经典课程作业模板**<br/><sub>清晰规范的理工科课程作业、证明题与解答单文件模板</sub> | `pdfLaTeX` | `MIT` | ✅ | [📖 使用/AI指南](./homework-exams/latex-homework/README.md)<br/>[🖼️ 模块截图](./homework-exams/latex-homework/README_SHOWCASE.md) |
| <img src="homework-exams/exam-zh/previews/01-page1.png" width="110" alt="exam-zh 中文标准试卷模板"/> | **exam-zh 中文标准试卷模板**<br/><sub>高度还原国内高考/期末标准排版的中文试卷与答题排版宏包</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 使用/AI指南](./homework-exams/exam-zh/README.md)<br/>[🖼️ 模块截图](./homework-exams/exam-zh/README_SHOWCASE.md) |

### 快速开始

```bash
# 克隆仓库
git clone https://github.com/SuiYueMengHen/latex-templates-hub.git
cd latex-templates-hub

# 进入任意模板目录查看使用指南并编译（示例：高显经典力学教材模板）
cd books/gaoxian-classical-mechanics
latexmk
```

### 协议说明

本仓库的编排结构、脚本、双语文档、GitHub Pages 站点及原创模板 `books/gaoxian-classical-mechanics` 采用 **[MIT 协议](./LICENSE)**。各第三方开源模板保留其各自原始开源协议（LPPL-1.3c / MIT / Apache-2.0 / CC-BY-SA-4.0），详见 **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)** 与各模板目录下的 `LICENSE` 文件。

---

<a id="english-documentation"></a>
## 🇺🇸 English Documentation

**Awesome LaTeX Templates Hub** is a curated, categorized collection of **18 high-quality open-source LaTeX templates** across **8 categories**, locally built and verified with **92 rendered module screenshots**.

Every single template directory ships with **two dedicated README files**:

1. **`README.md`** — Complete human- and **AI-agent-friendly** build guide (engine, one-line & manual compile commands, class options, editing conventions, and troubleshooting).
2. **`README_SHOWCASE.md`** — Visual showcase featuring highlights and high-resolution rendered screenshots of every core module (cover, TOC, equations, tables, margin notes, slides, resume blocks, poster columns, etc.).

Explore, filter, preview, and **vote for your favorite templates** on the **[Interactive GitHub Pages Site](https://suiyuemenghen.github.io/latex-templates-hub/)** (powered by live GitHub Issues 👍 reactions with zero external backend).

### Template Directory

> Status legend: `✅` verified local build (`rc=0` on TeX Live 2025); `⚠️` requires an extra package (`fontawesome6`, upstream compiled PDFs included for preview).

### 📘 Books & Textbooks (4)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="books/gaoxian-classical-mechanics/previews/01-cover.png" width="110" alt="Gaoxian Classical Mechanics Textbook"/> | **Gaoxian Classical Mechanics Textbook**<br/><sub>Science Press style Chinese physics textbook class based on ctexbook</sub> | `XeLaTeX` | `MIT` | ✅ | [📖 Guide](./books/gaoxian-classical-mechanics/README.md)<br/>[🖼️ Showcase](./books/gaoxian-classical-mechanics/README_SHOWCASE.md) |
| <img src="books/elegantbook/previews/01-cover.png" width="110" alt="ElegantBook"/> | **ElegantBook**<br/><sub>A refined bilingual LaTeX book template for textbooks and notes</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./books/elegantbook/README.md)<br/>[🖼️ Showcase](./books/elegantbook/README_SHOWCASE.md) |
| <img src="books/kaobook/previews/01-cover.png" width="110" alt="kaobook"/> | **kaobook**<br/><sub>A modern Tufte-inspired LaTeX book & report class with rich margin notes</sub> | `pdfLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./books/kaobook/README.md)<br/>[🖼️ Showcase](./books/kaobook/README_SHOWCASE.md) |
| <img src="books/latex-mimosis/previews/01-cover.png" width="110" alt="latex-mimosis"/> | **latex-mimosis**<br/><sub>A minimal, modern LuaLaTeX package for books and theses</sub> | `LuaLaTeX` | `MIT` | ✅ | [📖 Guide](./books/latex-mimosis/README.md)<br/>[🖼️ Showcase](./books/latex-mimosis/README_SHOWCASE.md) |

### 🎓 Theses & Dissertations (2)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="thesis/thuthesis/previews/01-cover.png" width="110" alt="ThuThesis (Tsinghua University)"/> | **ThuThesis (Tsinghua University)**<br/><sub>The flagship LaTeX thesis template for Tsinghua University</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./thesis/thuthesis/README.md)<br/>[🖼️ Showcase](./thesis/thuthesis/README_SHOWCASE.md) |
| <img src="thesis/ustcthesis/previews/01-cover.png" width="110" alt="ustcthesis (USTC)"/> | **ustcthesis (USTC)**<br/><sub>Modern LaTeX3 thesis template for USTC with unicode-math support</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./thesis/ustcthesis/README.md)<br/>[🖼️ Showcase](./thesis/ustcthesis/README_SHOWCASE.md) |

### 📄 Papers & Preprints (2)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="papers/arxiv-style/previews/01-title-abstract.png" width="110" alt="arXiv Style Preprint"/> | **arXiv Style Preprint**<br/><sub>A clean NeurIPS-inspired LaTeX preprint template for arXiv</sub> | `pdfLaTeX` | `MIT` | ✅ | [📖 Guide](./papers/arxiv-style/README.md)<br/>[🖼️ Showcase](./papers/arxiv-style/README_SHOWCASE.md) |
| <img src="papers/elegantpaper/previews/01-title.png" width="110" alt="ElegantPaper"/> | **ElegantPaper**<br/><sub>A refined bilingual working paper and technical report template</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./papers/elegantpaper/README.md)<br/>[🖼️ Showcase](./papers/elegantpaper/README_SHOWCASE.md) |

### 🎞️ Beamer Slides (3)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="slides/moloch/previews/01-title.png" width="110" alt="Moloch Beamer Theme"/> | **Moloch Beamer Theme**<br/><sub>A modern, actively maintained fork of the Metropolis Beamer theme</sub> | `LuaLaTeX` | `CC-BY-SA-4.0` | ✅ | [📖 Guide](./slides/moloch/README.md)<br/>[🖼️ Showcase](./slides/moloch/README_SHOWCASE.md) |
| <img src="slides/sjtubeamer/previews/01-cover.png" width="110" alt="SJTUBeamer (SJTU)"/> | **SJTUBeamer (SJTU)**<br/><sub>A visually stunning 16:9 bilingual Beamer theme from SJTUG</sub> | `XeLaTeX` | `Apache-2.0` | ✅ | [📖 Guide](./slides/sjtubeamer/README.md)<br/>[🖼️ Showcase](./slides/sjtubeamer/README_SHOWCASE.md) |
| <img src="slides/thu-beamer-theme/previews/01-cover.png" width="110" alt="THU Beamer Theme (Tsinghua)"/> | **THU Beamer Theme (Tsinghua)**<br/><sub>Classic Tsinghua-purple Chinese Beamer theme for defenses and talks</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./slides/thu-beamer-theme/README.md)<br/>[🖼️ Showcase](./slides/thu-beamer-theme/README_SHOWCASE.md) |

### 📝 Notes & Handouts (1)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="notes/elegantnote/previews/01-cover.png" width="110" alt="ElegantNote"/> | **ElegantNote**<br/><sub>Bilingual note-taking template optimized for iPad, Kindle, and eye comfort</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./notes/elegantnote/README.md)<br/>[🖼️ Showcase](./notes/elegantnote/README_SHOWCASE.md) |

### 👤 Resumes & CVs (3)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="resumes/awesome-cv/previews/01-page1.png" width="110" alt="Awesome-CV"/> | **Awesome-CV**<br/><sub>The ~29k-star flagship modern resume, CV, and cover letter template</sub> | `LuaLaTeX` | `LPPL-1.3c` | ⚠️ | [📖 Guide](./resumes/awesome-cv/README.md)<br/>[🖼️ Showcase](./resumes/awesome-cv/README_SHOWCASE.md) |
| <img src="resumes/billryan-resume/previews/01-full.png" width="110" alt="Bill Ryan Resume (CN/EN)"/> | **Bill Ryan Resume (CN/EN)**<br/><sub>Classic 11k+ star bilingual XeLaTeX resume with photo and skill bars</sub> | `XeLaTeX` | `MIT` | ✅ | [📖 Guide](./resumes/billryan-resume/README.md)<br/>[🖼️ Showcase](./resumes/billryan-resume/README_SHOWCASE.md) |
| <img src="resumes/sb2nov-resume/previews/01-full.png" width="110" alt="sb2nov Software Engineer Resume"/> | **sb2nov Software Engineer Resume**<br/><sub>Minimalist, ATS-friendly single-file resume favored by software engineers</sub> | `pdfLaTeX` | `MIT` | ✅ | [📖 Guide](./resumes/sb2nov-resume/README.md)<br/>[🖼️ Showcase](./resumes/sb2nov-resume/README_SHOWCASE.md) |

### 🖼️ Academic Posters (1)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="posters/gemini-poster/previews/01-full.png" width="110" alt="Gemini Academic Poster"/> | **Gemini Academic Poster**<br/><sub>Modern A0 landscape conference poster theme with 16+ university palettes</sub> | `LuaLaTeX` | `MIT` | ✅ | [📖 Guide](./posters/gemini-poster/README.md)<br/>[🖼️ Showcase](./posters/gemini-poster/README_SHOWCASE.md) |

### 📐 Homework & Exams (2)

| Preview | Template | Engine | License | Build | Docs |
| :---: | --- | :---: | :---: | :---: | :---: |
| <img src="homework-exams/latex-homework/previews/01-cover.png" width="110" alt="LaTeX Homework Template"/> | **LaTeX Homework Template**<br/><sub>Clean single-file LaTeX template for STEM homework and problem sets</sub> | `pdfLaTeX` | `MIT` | ✅ | [📖 Guide](./homework-exams/latex-homework/README.md)<br/>[🖼️ Showcase](./homework-exams/latex-homework/README_SHOWCASE.md) |
| <img src="homework-exams/exam-zh/previews/01-page1.png" width="110" alt="exam-zh (Chinese Exam Class)"/> | **exam-zh (Chinese Exam Class)**<br/><sub>Standardized Chinese exam paper LaTeX class modeled on Gaokao layouts</sub> | `XeLaTeX` | `LPPL-1.3c` | ✅ | [📖 Guide](./homework-exams/exam-zh/README.md)<br/>[🖼️ Showcase](./homework-exams/exam-zh/README_SHOWCASE.md) |

### Quick Start

```bash
git clone https://github.com/SuiYueMengHen/latex-templates-hub.git
cd latex-templates-hub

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
