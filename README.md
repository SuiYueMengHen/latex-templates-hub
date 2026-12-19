# Awesome LaTeX Templates Hub

<div align="center">

**39 套精选开源 LaTeX 模板 · 8 大分类 · 184 张真实编译截图 · 含 10 套 Beamer 主题**

[![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-Live_Gallery_%26_Voting-111827?style=flat-square&logo=githubpages&logoColor=white)](https://suiyuemenghen.github.io/latex-templates-hub/)
[![License: MIT](https://img.shields.io/badge/License-MIT-2563eb?style=flat-square)](./LICENSE)
[![Templates](https://img.shields.io/badge/Templates-39-334155?style=flat-square)](#模板总目录)
[![Beamer](https://img.shields.io/badge/Beamer_Themes-10-475569?style=flat-square)](#模板总目录)
[![Previews](https://img.shields.io/badge/Screenshots-184-64748b?style=flat-square)](#模板总目录)

**[中文文档](#中文文档)** · **[English Documentation](#english-documentation)** · **[在线可视化站点](https://suiyuemenghen.github.io/latex-templates-hub/)** · **[第三方协议清单](./THIRD_PARTY_LICENSES.md)**

</div>

---

<a id="中文文档"></a>
## 中文文档

这是一个面向人类研究者、学生与 **AI Agent** 的精选开源 LaTeX 模板库。全部模板已按类别归档、完成本地编译与模块截图渲染，所有非原创模板均明确标注原始仓库地址与开源协议。

每个模板目录均配备两份独立 README：

1. **`README.md`**：编译引擎、一键与手动命令、参数选项、AI 改写防踩坑规范与 FAQ。
2. **`README_SHOWCASE.md`**：核心特点汇总与所有主要模块的真实渲染截图。

同时提供 **[GitHub Pages 可视化模板库](https://suiyuemenghen.github.io/latex-templates-hub/)**，支持分类检索、引擎/协议/语言筛选、模块截图轮播预览、一键复制编译命令，并基于 GitHub Issues Reaction 提供真实共享的模板投票排行榜。

### 目录结构

```text
latex-templates-hub/
|-- slides/              # 演示文稿 Beamer（10 套）
|-- thesis/              # 学位论文（8 套：清华/上交/浙大/中科大/武大/复旦/南大/剑桥）
|-- books/               # 书籍与教材（5 套：含原创「经典力学（高显）风格教材模板」）
|-- papers/              # 学术论文与预印本（4 套）
|-- resumes/             # 简历与 CV（6 套）
|-- posters/             # 学术海报（2 套）
|-- notes/               # 笔记与讲义（1 套）
|-- homework-exams/      # 作业与试卷（3 套）
|-- catalog/             # 结构化 JSON 数据清单
|-- docs/                # GitHub Pages 静态站点
|-- scripts/             # 截图渲染、文档生成与投票同步脚本
|-- LICENSE              # 仓库主体 MIT 协议
`-- THIRD_PARTY_LICENSES.md  # 所有非原创模板的原始地址与协议清单
```

<a id="模板总目录"></a>
### 模板总目录

> 状态说明：`Verified` 表示本地 TeX Live 2025 编译通过；`Extra Pkg` 表示上游需要额外安装 `fontawesome6`（已保留上游编译 PDF 供预览）。

### 演示文稿 (Beamer) (10)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="slides/moloch/previews/01-title.png" width="104" alt="Moloch 现代极简 Beamer 主题"/> | **Moloch 现代极简 Beamer 主题**<br/><sub>经典 Metropolis Beamer 的现代活跃维护版</sub> | `LuaLaTeX` | `CC-BY-SA-4.0` | `Verified` | [上游仓库](https://github.com/jolars/moloch) | [使用/AI指南](./slides/moloch/README.md)<br/>[模块截图](./slides/moloch/README_SHOWCASE.md) |
| <img src="slides/sjtubeamer/previews/01-cover.png" width="104" alt="SJTUBeamer 上海交通大学 Beamer 主题"/> | **SJTUBeamer 上海交通大学 Beamer 主题**<br/><sub>视觉设计极其出色的 16:9 高校中英文 Beamer 主题</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [上游仓库](https://github.com/sjtug/SJTUBeamer) | [使用/AI指南](./slides/sjtubeamer/README.md)<br/>[模块截图](./slides/sjtubeamer/README_SHOWCASE.md) |
| <img src="slides/thu-beamer-theme/previews/01-cover.png" width="104" alt="THU-Beamer-Theme 清华大学 Beamer 主题"/> | **THU-Beamer-Theme 清华大学 Beamer 主题**<br/><sub>简洁耐看、开箱即用的经典清华紫中文答辩 Beamer</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/tuna/THU-Beamer-Theme) | [使用/AI指南](./slides/thu-beamer-theme/README.md)<br/>[模块截图](./slides/thu-beamer-theme/README_SHOWCASE.md) |
| <img src="slides/thubeamer-yang/previews/01-title.png" width="104" alt="thubeamer (YangLaTeX) 清华开题答辩 Beamer"/> | **thubeamer (YangLaTeX) 清华开题答辩 Beamer**<br/><sub>另一套高完成度的清华紫学术报告与开题 Beamer 模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/YangLaTeX/thubeamer) | [使用/AI指南](./slides/thubeamer-yang/README.md)<br/>[模块截图](./slides/thubeamer-yang/README_SHOWCASE.md) |
| <img src="slides/ustcbeamer/previews/01-title.png" width="104" alt="ustcbeamer 中国科学技术大学 Beamer 主题"/> | **ustcbeamer 中国科学技术大学 Beamer 主题**<br/><sub>清爽干净的 16:9 中科大蓝白学术汇报 Beamer 模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ustctug/ustcbeamer) | [使用/AI指南](./slides/ustcbeamer/README.md)<br/>[模块截图](./slides/ustcbeamer/README_SHOWCASE.md) |
| <img src="slides/scu-beamer/previews/01-toc.png" width="104" alt="SCU-Beamer-Theme 四川大学 Beamer 主题"/> | **SCU-Beamer-Theme 四川大学 Beamer 主题**<br/><sub>内容极其丰富、川大红风格的 16:9 学术汇报 Beamer 模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/FvNCCR228/SCU-Beamer-Theme) | [使用/AI指南](./slides/scu-beamer/README.md)<br/>[模块截图](./slides/scu-beamer/README_SHOWCASE.md) |
| <img src="slides/simpleplus-beamer/previews/01-title.png" width="104" alt="SimplePlus-BeamerTheme 极简清新 Beamer"/> | **SimplePlus-BeamerTheme 极简清新 Beamer**<br/><sub>Unlicense 公有领域、清爽克制的英文 16:9 汇报模板</sub> | `pdfLaTeX` | `Unlicense` | `Verified` | [上游仓库](https://github.com/pm25/SimplePlus-BeamerTheme) | [使用/AI指南](./slides/simpleplus-beamer/README.md)<br/>[模块截图](./slides/simpleplus-beamer/README_SHOWCASE.md) |
| <img src="slides/simpledarkblue-beamer/previews/01-title.png" width="104" alt="SimpleDarkBlue-BeamerTheme 深蓝商务学术 Beamer"/> | **SimpleDarkBlue-BeamerTheme 深蓝商务学术 Beamer**<br/><sub>Unlicense 深海蓝极简 Beamer，稳重大气适合答辩与汇报</sub> | `pdfLaTeX` | `Unlicense` | `Verified` | [上游仓库](https://github.com/pm25/SimpleDarkBlue-BeamerTheme) | [使用/AI指南](./slides/simpledarkblue-beamer/README.md)<br/>[模块截图](./slides/simpledarkblue-beamer/README_SHOWCASE.md) |
| <img src="slides/arguelles-beamer/previews/01-title.png" width="104" alt="Arguelles 排版美学 Beamer 主题"/> | **Arguelles 排版美学 Beamer 主题**<br/><sub>深黑封面 + 衬线/无衬线精妙混排的现代文艺学术 Beamer</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/piazzai/arguelles) | [使用/AI指南](./slides/arguelles-beamer/README.md)<br/>[模块截图](./slides/arguelles-beamer/README_SHOWCASE.md) |
| <img src="slides/execushares-beamer/previews/01-title.png" width="104" alt="Execushares 现代暗红极简 Beamer 主题"/> | **Execushares 现代暗红极简 Beamer 主题**<br/><sub>大色块撞色标题页 + 底部细进度条的经典现代 Beamer</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/hamaluik/Beamer-Theme-Execushares) | [使用/AI指南](./slides/execushares-beamer/README.md)<br/>[模块截图](./slides/execushares-beamer/README_SHOWCASE.md) |

### 学位论文 (8)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="thesis/thuthesis/previews/01-cover.png" width="104" alt="ThuThesis 清华大学学位论文模板"/> | **ThuThesis 清华大学学位论文模板**<br/><sub>国内维护最成熟的本/硕/博学位论文 LaTeX 标杆模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/tuna/thuthesis) | [使用/AI指南](./thesis/thuthesis/README.md)<br/>[模块截图](./thesis/thuthesis/README_SHOWCASE.md) |
| <img src="thesis/sjtuthesis/previews/01-cover.png" width="104" alt="SJTUThesis 上海交通大学学位论文模板"/> | **SJTUThesis 上海交通大学学位论文模板**<br/><sub>Apache-2.0 协议、开箱即用的上海交大本硕博论文模板</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [上游仓库](https://github.com/sjtug/SJTUThesis) | [使用/AI指南](./thesis/sjtuthesis/README.md)<br/>[模块截图](./thesis/sjtuthesis/README_SHOWCASE.md) |
| <img src="thesis/zjuthesis/previews/01-cover.png" width="104" alt="zjuthesis 浙江大学学位论文模板"/> | **zjuthesis 浙江大学学位论文模板**<br/><sub>MIT 协议、覆盖全学部与本科/硕博的浙大学位论文模板</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/TheNetAdmin/zjuthesis) | [使用/AI指南](./thesis/zjuthesis/README.md)<br/>[模块截图](./thesis/zjuthesis/README_SHOWCASE.md) |
| <img src="thesis/ustcthesis/previews/01-cover.png" width="104" alt="ustcthesis 中国科学技术大学学位论文模板"/> | **ustcthesis 中国科学技术大学学位论文模板**<br/><sub>现代 LaTeX3 架构、支持 unicode-math 的中科大学位论文模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ustctug/ustcthesis) | [使用/AI指南](./thesis/ustcthesis/README.md)<br/>[模块截图](./thesis/ustcthesis/README_SHOWCASE.md) |
| <img src="thesis/whu-thesis/previews/01-cover.png" width="104" alt="whu-thesis 武汉大学学位论文模板"/> | **whu-thesis 武汉大学学位论文模板**<br/><sub>符合武汉大学最新排版规范的本/硕/博学位论文模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/whutug/whu-thesis) | [使用/AI指南](./thesis/whu-thesis/README.md)<br/>[模块截图](./thesis/whu-thesis/README_SHOWCASE.md) |
| <img src="thesis/fduthesis/previews/01-cover.png" width="104" alt="fduthesis 复旦大学学位论文模板"/> | **fduthesis 复旦大学学位论文模板**<br/><sub>高规范性、设计优雅的复旦大学本硕博学位论文模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/stone-zeng/fduthesis) | [使用/AI指南](./thesis/fduthesis/README.md)<br/>[模块截图](./thesis/fduthesis/README_SHOWCASE.md) |
| <img src="thesis/njuthesis/previews/01-cover.png" width="104" alt="NJUThesis 南京大学学位论文模板"/> | **NJUThesis 南京大学学位论文模板**<br/><sub>南大 LUG 维护、带校徽矢量图与多字库选项的学位论文模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/nju-lug/NJUThesis) | [使用/AI指南](./thesis/njuthesis/README.md)<br/>[模块截图](./thesis/njuthesis/README_SHOWCASE.md) |
| <img src="thesis/cambridge-phd-thesis/previews/01-cover.png" width="104" alt="Cambridge PhD Thesis 剑桥博士论文模板"/> | **Cambridge PhD Thesis 剑桥博士论文模板**<br/><sub>经典的国际英文 PhD 博士论文排版模板（CUED）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/kks32/phd-thesis-template) | [使用/AI指南](./thesis/cambridge-phd-thesis/README.md)<br/>[模块截图](./thesis/cambridge-phd-thesis/README_SHOWCASE.md) |

### 书籍与教材 (5)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="books/gaoxian-classical-mechanics/previews/01-cover.png" width="104" alt="经典力学（高显）风格教材模板"/> | **经典力学（高显）风格教材模板**<br/><sub>复刻科学出版社《经典力学》版面风格的物理教材模板</sub> | `XeLaTeX` | `MIT` | `Verified` | 本仓库原创 | [使用/AI指南](./books/gaoxian-classical-mechanics/README.md)<br/>[模块截图](./books/gaoxian-classical-mechanics/README_SHOWCASE.md) |
| <img src="books/cntextbook/previews/01-cover.png" width="104" alt="cntextbook 中文理工教材模板"/> | **cntextbook 中文理工教材模板**<br/><sub>基于 ctexbook 的现代中文教材模板，支持 B5/A4 与 TikZ 封面</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/SuiYueMengHen/cntextbook) | [使用/AI指南](./books/cntextbook/README.md)<br/>[模块截图](./books/cntextbook/README_SHOWCASE.md) |
| <img src="books/elegantbook/previews/01-cover.png" width="104" alt="ElegantBook 优雅书籍模板"/> | **ElegantBook 优雅书籍模板**<br/><sub>中文社区极具代表性的中英双语书籍与讲义模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ElegantLaTeX/ElegantBook) | [使用/AI指南](./books/elegantbook/README.md)<br/>[模块截图](./books/elegantbook/README_SHOWCASE.md) |
| <img src="books/kaobook/previews/01-cover.png" width="104" alt="kaobook 旁注风格学术书籍模板"/> | **kaobook 旁注风格学术书籍模板**<br/><sub>融合 Tufte 风格宽边栏旁注的学术书与讲义模板</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/fmarotta/kaobook) | [使用/AI指南](./books/kaobook/README.md)<br/>[模块截图](./books/kaobook/README_SHOWCASE.md) |
| <img src="books/latex-mimosis/previews/01-cover.png" width="104" alt="latex-mimosis 极简现代专著模板"/> | **latex-mimosis 极简现代专著模板**<br/><sub>受排版圣经启发、极简优雅的 LuaLaTeX 专著与博士论文模板</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/Pseudomanifold/latex-mimosis) | [使用/AI指南](./books/latex-mimosis/README.md)<br/>[模块截图](./books/latex-mimosis/README_SHOWCASE.md) |

### 学术论文与预印本 (4)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="papers/arxiv-style/previews/01-title-abstract.png" width="104" alt="arxiv-style 经典预印本论文模板"/> | **arxiv-style 经典预印本论文模板**<br/><sub>基于 NeurIPS 美学、极简利落的 arXiv 预印本模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/kourgeorge/arxiv-style) | [使用/AI指南](./papers/arxiv-style/README.md)<br/>[模块截图](./papers/arxiv-style/README_SHOWCASE.md) |
| <img src="papers/arxiv-template-pro/previews/01-title.png" width="104" alt="arXiv-Template 现代资源栏论文模板"/> | **arXiv-Template 现代资源栏论文模板**<br/><sub>带 GitHub/HuggingFace/主页资源徽标与 Teaser 图的现代 AI 论文模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/choucisan/arXiv-Template) | [使用/AI指南](./papers/arxiv-template-pro/README.md)<br/>[模块截图](./papers/arxiv-template-pro/README_SHOWCASE.md) |
| <img src="papers/elegantpaper/previews/01-title.png" width="104" alt="ElegantPaper 工作论文模板"/> | **ElegantPaper 工作论文模板**<br/><sub>优雅的中英文学术工作论文、课程论文与技术报告模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ElegantLaTeX/ElegantPaper) | [使用/AI指南](./papers/elegantpaper/README.md)<br/>[模块截图](./papers/elegantpaper/README_SHOWCASE.md) |
| <img src="papers/scientific-article/previews/01-page1.png" width="104" alt="scientific-article 极简科学文章模板"/> | **scientific-article 极简科学文章模板**<br/><sub>轻量干净的英文期刊/实验文章双页即用模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/davidkowalk/latex_paper_template) | [使用/AI指南](./papers/scientific-article/README.md)<br/>[模块截图](./papers/scientific-article/README_SHOWCASE.md) |

### 简历与 CV (6)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="resumes/awesome-cv/previews/01-page1.png" width="104" alt="Awesome-CV 现代高颜值简历套装"/> | **Awesome-CV 现代高颜值简历套装**<br/><sub>GitHub 近 3 万星现象级简历、学术 CV 与求职信套装</sub> | `LuaLaTeX` | `LPPL-1.3c` | `Extra Pkg` | [上游仓库](https://github.com/posquit0/Awesome-CV) | [使用/AI指南](./resumes/awesome-cv/README.md)<br/>[模块截图](./resumes/awesome-cv/README_SHOWCASE.md) |
| <img src="resumes/billryan-resume/previews/01-full.png" width="104" alt="billryan/resume 中英文优雅 XeLaTeX 简历"/> | **billryan/resume 中英文优雅 XeLaTeX 简历**<br/><sub>1.1 万星经典中英双语简历，支持照片位与技能条</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/billryan/resume) | [使用/AI指南](./resumes/billryan-resume/README.md)<br/>[模块截图](./resumes/billryan-resume/README_SHOWCASE.md) |
| <img src="resumes/sb2nov-resume/previews/01-full.png" width="104" alt="sb2nov/resume 极简工程师单页简历"/> | **sb2nov/resume 极简工程师单页简历**<br/><sub>程序员与 ATS 机筛最爱用的单文件极简一页简历</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/sb2nov/resume) | [使用/AI指南](./resumes/sb2nov-resume/README.md)<br/>[模块截图](./resumes/sb2nov-resume/README_SHOWCASE.md) |
| <img src="resumes/deedy-resume/previews/01-full.png" width="104" alt="Deedy-Resume 经典双栏单页简历"/> | **Deedy-Resume 经典双栏单页简历**<br/><sub>5000+ 星高信息密度双栏设计，CS/理工求职经典</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [上游仓库](https://github.com/deedy/Deedy-Resume) | [使用/AI指南](./resumes/deedy-resume/README.md)<br/>[模块截图](./resumes/deedy-resume/README_SHOWCASE.md) |
| <img src="resumes/twenty-seconds-cv/previews/01-full.png" width="104" alt="TwentySecondsCV 侧边栏现代简历"/> | **TwentySecondsCV 侧边栏现代简历**<br/><sub>浅灰侧边栏 + 圆形头像 + 技能条的 20 秒速读设计简历</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex) | [使用/AI指南](./resumes/twenty-seconds-cv/README.md)<br/>[模块截图](./resumes/twenty-seconds-cv/README_SHOWCASE.md) |
| <img src="resumes/simple-resume-cv/previews/01-page1.png" width="104" alt="simple-resume-cv 公有领域极简简历/CV"/> | **simple-resume-cv 公有领域极简简历/CV**<br/><sub>Unlicense 公有领域、结构严谨清爽的多页学术/求职 CV</sub> | `XeLaTeX` | `Unlicense` | `Verified` | [上游仓库](https://github.com/zachscrivena/simple-resume-cv) | [使用/AI指南](./resumes/simple-resume-cv/README.md)<br/>[模块截图](./resumes/simple-resume-cv/README_SHOWCASE.md) |

### 学术海报 (2)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="posters/gemini-poster/previews/01-full.png" width="104" alt="gemini 现代极简学术海报模板"/> | **gemini 现代极简学术海报模板**<br/><sub>基于 beamerposter 的大气 A0 学术会议海报，内置 16+ 高校配色</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/anishathalye/gemini) | [使用/AI指南](./posters/gemini-poster/README.md)<br/>[模块截图](./posters/gemini-poster/README_SHOWCASE.md) |
| <img src="posters/china3dv-poster/previews/01-full.png" width="104" alt="china3dv-poster 计算机视觉会议海报"/> | **china3dv-poster 计算机视觉会议海报**<br/><sub>清爽宽幅横版 3D/CV 学术海报模板（MIT）</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/yxlao/china3dv-poster-template) | [使用/AI指南](./posters/china3dv-poster/README.md)<br/>[模块截图](./posters/china3dv-poster/README_SHOWCASE.md) |

### 笔记与讲义 (1)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="notes/elegantnote/previews/01-cover.png" width="104" alt="ElegantNote 优雅笔记与讲义模板"/> | **ElegantNote 优雅笔记与讲义模板**<br/><sub>专为 Pad/Kindle 阅读与日常课程笔记优化的护眼双语模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ElegantLaTeX/ElegantNote) | [使用/AI指南](./notes/elegantnote/README.md)<br/>[模块截图](./notes/elegantnote/README_SHOWCASE.md) |

### 作业与试卷 (3)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="homework-exams/latex-homework/previews/01-cover.png" width="104" alt="latex-homework 经典课程作业模板"/> | **latex-homework 经典课程作业模板**<br/><sub>清晰规范的理工科课程作业、证明题与解答单文件模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/jdavis/latex-homework-template) | [使用/AI指南](./homework-exams/latex-homework/README.md)<br/>[模块截图](./homework-exams/latex-homework/README_SHOWCASE.md) |
| <img src="homework-exams/exam-zh/previews/01-page1.png" width="104" alt="exam-zh 中文标准试卷模板"/> | **exam-zh 中文标准试卷模板**<br/><sub>高度还原国内高考/期末标准排版的中文试卷与解答宏包</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/xkwxdyy/exam-zh) | [使用/AI指南](./homework-exams/exam-zh/README.md)<br/>[模块截图](./homework-exams/exam-zh/README_SHOWCASE.md) |
| <img src="homework-exams/gaokaotex/previews/01-page1.png" width="104" alt="GaokaoTeX 模拟试卷与答题卡套装"/> | **GaokaoTeX 模拟试卷与答题卡套装**<br/><sub>支持 A3/A4 试卷、A/B 答题卡、双栏与密封线的中文试卷模板</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/SuiYueMengHen/GaokaoTeX) | [使用/AI指南](./homework-exams/gaokaotex/README.md)<br/>[模块截图](./homework-exams/gaokaotex/README_SHOWCASE.md) |

### 快速开始

```bash
git clone https://github.com/SuiYueMengHen/latex-templates-hub.git
cd latex-templates-hub

# 进入任意模板目录编译（示例：高显经典力学教材模板）
cd books/gaoxian-classical-mechanics
latexmk
```

### 协议说明

本仓库的编排结构、脚本、双语文档、GitHub Pages 站点与原创模板 `books/gaoxian-classical-mechanics` 采用 **[MIT 协议](./LICENSE)**。所有非原创模板均标注原始仓库地址并保留其原始开源协议（MIT / LPPL-1.3c / Apache-2.0 / Unlicense / CC-BY-SA-4.0），详见 **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)**。

---

<a id="english-documentation"></a>
## English Documentation

**Awesome LaTeX Templates Hub** is a curated collection of **39 open-source LaTeX templates** across **8 categories** (including **10 Beamer presentation themes** and **8 university thesis classes**), verified locally with **184 rendered module screenshots**.

Every non-original template explicitly credits its upstream repository URL and original license. Each template folder includes:

1. **`README.md`** — Human- and AI-agent-friendly build guide, class options, editing conventions, and troubleshooting.
2. **`README_SHOWCASE.md`** — Key highlights and high-resolution rendered screenshots for every core module.

Visit the **[Interactive GitHub Pages Gallery](https://suiyuemenghen.github.io/latex-templates-hub/)** to filter by category, engine, language, or license, inspect module screenshots, copy compile commands, and vote via live GitHub Issues reactions.

### Template Directory

### Beamer Slides (10)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="slides/moloch/previews/01-title.png" width="104" alt="Moloch Beamer Theme"/> | **Moloch Beamer Theme**<br/><sub>Modern, actively maintained fork of Metropolis Beamer</sub> | `LuaLaTeX` | `CC-BY-SA-4.0` | `Verified` | [Upstream](https://github.com/jolars/moloch) | [Guide](./slides/moloch/README.md)<br/>[Showcase](./slides/moloch/README_SHOWCASE.md) |
| <img src="slides/sjtubeamer/previews/01-cover.png" width="104" alt="SJTUBeamer (SJTU)"/> | **SJTUBeamer (SJTU)**<br/><sub>Polished 16:9 bilingual Beamer theme from SJTUG</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [Upstream](https://github.com/sjtug/SJTUBeamer) | [Guide](./slides/sjtubeamer/README.md)<br/>[Showcase](./slides/sjtubeamer/README_SHOWCASE.md) |
| <img src="slides/thu-beamer-theme/previews/01-cover.png" width="104" alt="THU Beamer Theme (TUNA)"/> | **THU Beamer Theme (TUNA)**<br/><sub>Classic Tsinghua-purple Chinese Beamer theme for defenses</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/tuna/THU-Beamer-Theme) | [Guide](./slides/thu-beamer-theme/README.md)<br/>[Showcase](./slides/thu-beamer-theme/README_SHOWCASE.md) |
| <img src="slides/thubeamer-yang/previews/01-title.png" width="104" alt="thubeamer (YangLaTeX)"/> | **thubeamer (YangLaTeX)**<br/><sub>Alternative Tsinghua Beamer theme for proposals and talks</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/YangLaTeX/thubeamer) | [Guide](./slides/thubeamer-yang/README.md)<br/>[Showcase](./slides/thubeamer-yang/README_SHOWCASE.md) |
| <img src="slides/ustcbeamer/previews/01-title.png" width="104" alt="ustcbeamer (USTC)"/> | **ustcbeamer (USTC)**<br/><sub>Clean 16:9 USTC blue-and-white Beamer presentation theme</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ustctug/ustcbeamer) | [Guide](./slides/ustcbeamer/README.md)<br/>[Showcase](./slides/ustcbeamer/README_SHOWCASE.md) |
| <img src="slides/scu-beamer/previews/01-toc.png" width="104" alt="SCU Beamer Theme (Sichuan Univ.)"/> | **SCU Beamer Theme (Sichuan Univ.)**<br/><sub>Feature-rich 16:9 Sichuan University red Beamer theme</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/FvNCCR228/SCU-Beamer-Theme) | [Guide](./slides/scu-beamer/README.md)<br/>[Showcase](./slides/scu-beamer/README_SHOWCASE.md) |
| <img src="slides/simpleplus-beamer/previews/01-title.png" width="104" alt="SimplePlus Beamer Theme"/> | **SimplePlus Beamer Theme**<br/><sub>Minimalist Unlicense 16:9 Beamer theme for clean talks</sub> | `pdfLaTeX` | `Unlicense` | `Verified` | [Upstream](https://github.com/pm25/SimplePlus-BeamerTheme) | [Guide](./slides/simpleplus-beamer/README.md)<br/>[Showcase](./slides/simpleplus-beamer/README_SHOWCASE.md) |
| <img src="slides/simpledarkblue-beamer/previews/01-title.png" width="104" alt="SimpleDarkBlue Beamer Theme"/> | **SimpleDarkBlue Beamer Theme**<br/><sub>Deep-blue minimalist Unlicense Beamer theme</sub> | `pdfLaTeX` | `Unlicense` | `Verified` | [Upstream](https://github.com/pm25/SimpleDarkBlue-BeamerTheme) | [Guide](./slides/simpledarkblue-beamer/README.md)<br/>[Showcase](./slides/simpledarkblue-beamer/README_SHOWCASE.md) |
| <img src="slides/arguelles-beamer/previews/01-title.png" width="104" alt="Arguelles Beamer Theme"/> | **Arguelles Beamer Theme**<br/><sub>Simple, typographic dark-cover Beamer theme</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/piazzai/arguelles) | [Guide](./slides/arguelles-beamer/README.md)<br/>[Showcase](./slides/arguelles-beamer/README_SHOWCASE.md) |
| <img src="slides/execushares-beamer/previews/01-title.png" width="104" alt="Execushares Beamer Theme"/> | **Execushares Beamer Theme**<br/><sub>Bold crimson-and-cream minimalist Beamer theme</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/hamaluik/Beamer-Theme-Execushares) | [Guide](./slides/execushares-beamer/README.md)<br/>[Showcase](./slides/execushares-beamer/README_SHOWCASE.md) |

### Theses & Dissertations (8)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="thesis/thuthesis/previews/01-cover.png" width="104" alt="ThuThesis (Tsinghua)"/> | **ThuThesis (Tsinghua)**<br/><sub>Flagship LaTeX thesis template for Tsinghua University</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/tuna/thuthesis) | [Guide](./thesis/thuthesis/README.md)<br/>[Showcase](./thesis/thuthesis/README_SHOWCASE.md) |
| <img src="thesis/sjtuthesis/previews/01-cover.png" width="104" alt="SJTUThesis (SJTU)"/> | **SJTUThesis (SJTU)**<br/><sub>Apache-2.0 licensed SJTU bachelor, master, and doctoral thesis class</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [Upstream](https://github.com/sjtug/SJTUThesis) | [Guide](./thesis/sjtuthesis/README.md)<br/>[Showcase](./thesis/sjtuthesis/README_SHOWCASE.md) |
| <img src="thesis/zjuthesis/previews/01-cover.png" width="104" alt="zjuthesis (Zhejiang Univ.)"/> | **zjuthesis (Zhejiang Univ.)**<br/><sub>MIT-licensed Zhejiang University thesis template for all degrees</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/TheNetAdmin/zjuthesis) | [Guide](./thesis/zjuthesis/README.md)<br/>[Showcase](./thesis/zjuthesis/README_SHOWCASE.md) |
| <img src="thesis/ustcthesis/previews/01-cover.png" width="104" alt="ustcthesis (USTC)"/> | **ustcthesis (USTC)**<br/><sub>Modern LaTeX3 USTC thesis template with unicode-math</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ustctug/ustcthesis) | [Guide](./thesis/ustcthesis/README.md)<br/>[Showcase](./thesis/ustcthesis/README_SHOWCASE.md) |
| <img src="thesis/whu-thesis/previews/01-cover.png" width="104" alt="whu-thesis (Wuhan Univ.)"/> | **whu-thesis (Wuhan Univ.)**<br/><sub>Official-style LaTeX thesis class for Wuhan University</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/whutug/whu-thesis) | [Guide](./thesis/whu-thesis/README.md)<br/>[Showcase](./thesis/whu-thesis/README_SHOWCASE.md) |
| <img src="thesis/fduthesis/previews/01-cover.png" width="104" alt="fduthesis (Fudan Univ.)"/> | **fduthesis (Fudan Univ.)**<br/><sub>Clean, compliant LaTeX thesis class for Fudan University</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/stone-zeng/fduthesis) | [Guide](./thesis/fduthesis/README.md)<br/>[Showcase](./thesis/fduthesis/README_SHOWCASE.md) |
| <img src="thesis/njuthesis/previews/01-cover.png" width="104" alt="NJUThesis (Nanjing Univ.)"/> | **NJUThesis (Nanjing Univ.)**<br/><sub>Nanjing University thesis class maintained by NJU-LUG</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/nju-lug/NJUThesis) | [Guide](./thesis/njuthesis/README.md)<br/>[Showcase](./thesis/njuthesis/README_SHOWCASE.md) |
| <img src="thesis/cambridge-phd-thesis/previews/01-cover.png" width="104" alt="Cambridge University PhD Thesis"/> | **Cambridge University PhD Thesis**<br/><sub>Classic Cambridge University Engineering Dept. PhD thesis class</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/kks32/phd-thesis-template) | [Guide](./thesis/cambridge-phd-thesis/README.md)<br/>[Showcase](./thesis/cambridge-phd-thesis/README_SHOWCASE.md) |

### Books & Textbooks (5)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="books/gaoxian-classical-mechanics/previews/01-cover.png" width="104" alt="Gaoxian Classical Mechanics Textbook"/> | **Gaoxian Classical Mechanics Textbook**<br/><sub>Science Press style Chinese physics textbook class on ctexbook</sub> | `XeLaTeX` | `MIT` | `Verified` | Original | [Guide](./books/gaoxian-classical-mechanics/README.md)<br/>[Showcase](./books/gaoxian-classical-mechanics/README_SHOWCASE.md) |
| <img src="books/cntextbook/previews/01-cover.png" width="104" alt="cntextbook"/> | **cntextbook**<br/><sub>Modern Chinese textbook template with B5/A4 sizing and TikZ cover</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/SuiYueMengHen/cntextbook) | [Guide](./books/cntextbook/README.md)<br/>[Showcase](./books/cntextbook/README_SHOWCASE.md) |
| <img src="books/elegantbook/previews/01-cover.png" width="104" alt="ElegantBook"/> | **ElegantBook**<br/><sub>Refined bilingual LaTeX book template with 5 color themes</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ElegantLaTeX/ElegantBook) | [Guide](./books/elegantbook/README.md)<br/>[Showcase](./books/elegantbook/README_SHOWCASE.md) |
| <img src="books/kaobook/previews/01-cover.png" width="104" alt="kaobook"/> | **kaobook**<br/><sub>Modern Tufte-inspired book and lecture-notes class with margin notes</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/fmarotta/kaobook) | [Guide](./books/kaobook/README.md)<br/>[Showcase](./books/kaobook/README_SHOWCASE.md) |
| <img src="books/latex-mimosis/previews/01-cover.png" width="104" alt="latex-mimosis"/> | **latex-mimosis**<br/><sub>Minimal, modern LuaLaTeX package for books and dissertations</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/Pseudomanifold/latex-mimosis) | [Guide](./books/latex-mimosis/README.md)<br/>[Showcase](./books/latex-mimosis/README_SHOWCASE.md) |

### Papers & Preprints (4)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="papers/arxiv-style/previews/01-title-abstract.png" width="104" alt="arXiv Style Preprint"/> | **arXiv Style Preprint**<br/><sub>Clean NeurIPS-inspired LaTeX preprint template for arXiv</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/kourgeorge/arxiv-style) | [Guide](./papers/arxiv-style/README.md)<br/>[Showcase](./papers/arxiv-style/README_SHOWCASE.md) |
| <img src="papers/arxiv-template-pro/previews/01-title.png" width="104" alt="arXiv Template (with Resource Links)"/> | **arXiv Template (with Resource Links)**<br/><sub>Modern AI/ML arXiv preprint with GitHub/HF links and teaser figure</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/choucisan/arXiv-Template) | [Guide](./papers/arxiv-template-pro/README.md)<br/>[Showcase](./papers/arxiv-template-pro/README_SHOWCASE.md) |
| <img src="papers/elegantpaper/previews/01-title.png" width="104" alt="ElegantPaper"/> | **ElegantPaper**<br/><sub>Refined bilingual working paper and term-paper template</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ElegantLaTeX/ElegantPaper) | [Guide](./papers/elegantpaper/README.md)<br/>[Showcase](./papers/elegantpaper/README_SHOWCASE.md) |
| <img src="papers/scientific-article/previews/01-page1.png" width="104" alt="Scientific Article Template"/> | **Scientific Article Template**<br/><sub>Compact, MIT-licensed scientific article template</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/davidkowalk/latex_paper_template) | [Guide](./papers/scientific-article/README.md)<br/>[Showcase](./papers/scientific-article/README_SHOWCASE.md) |

### Resumes & CVs (6)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="resumes/awesome-cv/previews/01-page1.png" width="104" alt="Awesome-CV"/> | **Awesome-CV**<br/><sub>Flagship ~29k-star modern resume, CV, and cover letter suite</sub> | `LuaLaTeX` | `LPPL-1.3c` | `Extra Pkg` | [Upstream](https://github.com/posquit0/Awesome-CV) | [Guide](./resumes/awesome-cv/README.md)<br/>[Showcase](./resumes/awesome-cv/README_SHOWCASE.md) |
| <img src="resumes/billryan-resume/previews/01-full.png" width="104" alt="Bill Ryan Resume (CN/EN)"/> | **Bill Ryan Resume (CN/EN)**<br/><sub>Classic 11k+ star bilingual XeLaTeX resume with photo and skill bars</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/billryan/resume) | [Guide](./resumes/billryan-resume/README.md)<br/>[Showcase](./resumes/billryan-resume/README_SHOWCASE.md) |
| <img src="resumes/sb2nov-resume/previews/01-full.png" width="104" alt="sb2nov Software Engineer Resume"/> | **sb2nov Software Engineer Resume**<br/><sub>Minimalist, ATS-friendly single-file software engineer resume</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/sb2nov/resume) | [Guide](./resumes/sb2nov-resume/README.md)<br/>[Showcase](./resumes/sb2nov-resume/README_SHOWCASE.md) |
| <img src="resumes/deedy-resume/previews/01-full.png" width="104" alt="Deedy Resume"/> | **Deedy Resume**<br/><sub>5k+ star high-density two-column single-page resume</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [Upstream](https://github.com/deedy/Deedy-Resume) | [Guide](./resumes/deedy-resume/README.md)<br/>[Showcase](./resumes/deedy-resume/README_SHOWCASE.md) |
| <img src="resumes/twenty-seconds-cv/previews/01-full.png" width="104" alt="Twenty Seconds Curriculum Vitae"/> | **Twenty Seconds Curriculum Vitae**<br/><sub>Modern sidebar CV designed to be scanned in 20 seconds</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex) | [Guide](./resumes/twenty-seconds-cv/README.md)<br/>[Showcase](./resumes/twenty-seconds-cv/README_SHOWCASE.md) |
| <img src="resumes/simple-resume-cv/previews/01-page1.png" width="104" alt="Simple Resume / CV"/> | **Simple Resume / CV**<br/><sub>Clean Unlicense multi-page resume and academic CV template</sub> | `XeLaTeX` | `Unlicense` | `Verified` | [Upstream](https://github.com/zachscrivena/simple-resume-cv) | [Guide](./resumes/simple-resume-cv/README.md)<br/>[Showcase](./resumes/simple-resume-cv/README_SHOWCASE.md) |

### Academic Posters (2)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="posters/gemini-poster/previews/01-full.png" width="104" alt="Gemini Academic Poster"/> | **Gemini Academic Poster**<br/><sub>Modern A0 conference poster theme with 16+ university palettes</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/anishathalye/gemini) | [Guide](./posters/gemini-poster/README.md)<br/>[Showcase](./posters/gemini-poster/README_SHOWCASE.md) |
| <img src="posters/china3dv-poster/previews/01-full.png" width="104" alt="China3DV Conference Poster"/> | **China3DV Conference Poster**<br/><sub>Clean landscape computer-vision conference poster template</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/yxlao/china3dv-poster-template) | [Guide](./posters/china3dv-poster/README.md)<br/>[Showcase](./posters/china3dv-poster/README_SHOWCASE.md) |

### Notes & Handouts (1)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="notes/elegantnote/previews/01-cover.png" width="104" alt="ElegantNote"/> | **ElegantNote**<br/><sub>Bilingual note-taking template for iPad, Kindle, and eye comfort</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ElegantLaTeX/ElegantNote) | [Guide](./notes/elegantnote/README.md)<br/>[Showcase](./notes/elegantnote/README_SHOWCASE.md) |

### Homework & Exams (3)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="homework-exams/latex-homework/previews/01-cover.png" width="104" alt="LaTeX Homework Template"/> | **LaTeX Homework Template**<br/><sub>Clean single-file LaTeX template for STEM homework sets</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/jdavis/latex-homework-template) | [Guide](./homework-exams/latex-homework/README.md)<br/>[Showcase](./homework-exams/latex-homework/README_SHOWCASE.md) |
| <img src="homework-exams/exam-zh/previews/01-page1.png" width="104" alt="exam-zh (Chinese Exam Class)"/> | **exam-zh (Chinese Exam Class)**<br/><sub>Standardized Chinese exam paper class modeled on Gaokao layouts</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/xkwxdyy/exam-zh) | [Guide](./homework-exams/exam-zh/README.md)<br/>[Showcase](./homework-exams/exam-zh/README_SHOWCASE.md) |
| <img src="homework-exams/gaokaotex/previews/01-page1.png" width="104" alt="GaokaoTeX (Exams & Answer Sheets)"/> | **GaokaoTeX (Exams & Answer Sheets)**<br/><sub>XeLaTeX suite for A3/A4 exams, A/B answer sheets, and sealing lines</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/SuiYueMengHen/GaokaoTeX) | [Guide](./homework-exams/gaokaotex/README.md)<br/>[Showcase](./homework-exams/gaokaotex/README_SHOWCASE.md) |

### Quick Start

```bash
git clone https://github.com/SuiYueMengHen/latex-templates-hub.git
cd latex-templates-hub

cd slides/arguelles-beamer
latexmk -lualatex demo-arguelles.tex
```

### License & Attribution

Curation, scripts, documentation, the GitHub Pages site, and the original template `books/gaoxian-classical-mechanics` are released under the **[MIT License](./LICENSE)**. Third-party templates remain under their respective upstream licenses, listed in **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)**.
