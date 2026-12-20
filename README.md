# Awesome LaTeX Templates Hub

<div align="center">

**81 套精选开源 LaTeX 模板 · 9 大分类 · 358 张真实编译截图 · 含 16 套 Beamer 主题与国内外高校汇总**

[![GitHub Pages](https://img.shields.io/badge/GitHub_Pages-Live_Gallery_%26_Voting-111827?style=flat-square&logo=githubpages&logoColor=white)](https://suiyuemenghen.github.io/latex-templates-hub/)
[![License: MIT](https://img.shields.io/badge/License-MIT-2563eb?style=flat-square)](./LICENSE)
[![Templates](https://img.shields.io/badge/Templates-81-334155?style=flat-square)](#模板总目录)
[![Beamer](https://img.shields.io/badge/Beamer_Themes-16-475569?style=flat-square)](#模板总目录)
[![Previews](https://img.shields.io/badge/Screenshots-358-64748b?style=flat-square)](#模板总目录)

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
|-- slides/              # 演示文稿 Beamer（16 套）
|-- thesis/              # 学位论文（16 套）
|-- books/               # 书籍与教材（6 套）
|-- papers/              # 学术论文与预印本（5 套）
|-- resumes/             # 简历与 CV（11 套）
|-- posters/             # 学术海报（7 套）
|-- notes/               # 笔记与速查表（6 套）
|-- homework-exams/      # 作业、实验报告、试卷与基金申请（7 套）
|-- diagrams/            # 科研绘图与 TikZ（7 套）
|-- catalog/             # 结构化 JSON 数据清单
|-- docs/                # GitHub Pages 静态站点
|-- scripts/             # 截图渲染、文档生成与投票同步脚本
|-- LICENSE              # 仓库主体 MIT 协议
`-- THIRD_PARTY_LICENSES.md  # 所有非原创模板的原始地址与协议清单
```

<a id="模板总目录"></a>
### 模板总目录

> 状态说明：`Verified` 表示本地 TeX Live 2025 编译通过；`Extra Pkg` 表示上游需要额外安装 `fontawesome6`（已保留上游编译 PDF 供预览）。

### 演示文稿 (Beamer) (16)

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
| <img src="slides/sunyancn-beamer/previews/01-toc.png" width="104" alt="SunYanCN 中文学术 Beamer 模板"/> | **SunYanCN 中文学术 Beamer 模板**<br/><sub>MIT 协议高星中文学术汇报 Beamer 幻灯片模板</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/SunYanCN/Latex-Beamer-Template) | [使用/AI指南](./slides/sunyancn-beamer/README.md)<br/>[模块截图](./slides/sunyancn-beamer/README_SHOWCASE.md) |
| <img src="slides/pku-beamer-2026/previews/01-title.png" width="104" alt="minimalist-pku-beamer-2026 极简北大红 Beamer"/> | **minimalist-pku-beamer-2026 极简北大红 Beamer**<br/><sub>2026 新锐极简北京大学风 16:9 Beamer，原生支持中文宋体</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/rexera/minimalist-pku-beamer-2026) | [使用/AI指南](./slides/pku-beamer-2026/README.md)<br/>[模块截图](./slides/pku-beamer-2026/README_SHOWCASE.md) |
| <img src="slides/dlut-beamer-v2/previews/01-title.png" width="104" alt="DLUT-Beamer-Slide-V2 大连理工简约现代 Beamer"/> | **DLUT-Beamer-Slide-V2 大连理工简约现代 Beamer**<br/><sub>清爽蓝色系、适合开题与答辩的现代高校 Beamer 主题</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/iamjarryfeng/DLUT-Beamer-Slide-V2) | [使用/AI指南](./slides/dlut-beamer-v2/README.md)<br/>[模块截图](./slides/dlut-beamer-v2/README_SHOWCASE.md) |
| <img src="slides/ruc-beamer/previews/01-title.png" width="104" alt="RUC-Beamer-Theme 中国人民大学 Beamer 主题"/> | **RUC-Beamer-Theme 中国人民大学 Beamer 主题**<br/><sub>人大红风格、结构清晰的毕业开题与课程汇报 Beamer</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/GohUnTsuan/RUC-Beamer-Theme) | [使用/AI指南](./slides/ruc-beamer/README.md)<br/>[模块截图](./slides/ruc-beamer/README_SHOWCASE.md) |
| <img src="slides/urinx-latex-ppt/previews/01-blood-red.png" width="104" alt="Urinx/LaTeX-PPT-Template 七色学术 PPT 合集"/> | **Urinx/LaTeX-PPT-Template 七色学术 PPT 合集**<br/><sub>一套仓库打包血红/暮投蓝/帝王金/紫晶等 7 套大气学术 PPT 主题</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [上游仓库](https://github.com/Urinx/LaTeX-PPT-Template) | [使用/AI指南](./slides/urinx-latex-ppt/README.md)<br/>[模块截图](./slides/urinx-latex-ppt/README_SHOWCASE.md) |
| <img src="slides/unipi-beamer/previews/01-cover.png" width="104" alt="UniPi Beamer 学术演示主题（非官方）"/> | **UniPi Beamer 学术演示主题（非官方）**<br/><sub>受比萨大学视觉风格启发的深蓝+暖金 16:9 学术幻灯片主题，含 61 页完整示例文档</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/Angelido/beamer-template) | [使用/AI指南](./slides/unipi-beamer/README.md)<br/>[模块截图](./slides/unipi-beamer/README_SHOWCASE.md) |

### 学位论文 (16)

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
| <img src="thesis/tongjithesis/previews/01-cover.png" width="104" alt="TongjiThesis 同济大学学位论文模板"/> | **TongjiThesis 同济大学学位论文模板**<br/><sub>功能全面的同济本/硕/博学位论文与开题/中期模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/TJ-CSCCG/TongjiThesis) | [使用/AI指南](./thesis/tongjithesis/README.md)<br/>[模块截图](./thesis/tongjithesis/README_SHOWCASE.md) |
| <img src="thesis/hfuttug-thesis/previews/01-cover.png" width="104" alt="HFUT_Thesis 合肥工业大学学位论文模板"/> | **HFUT_Thesis 合肥工业大学学位论文模板**<br/><sub>轻量规范、开箱即编译的合工大学位论文模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/HFUTTUG/HFUT_Thesis) | [使用/AI指南](./thesis/hfuttug-thesis/README.md)<br/>[模块截图](./thesis/hfuttug-thesis/README_SHOWCASE.md) |
| <img src="thesis/bupt-bachelor-thesis/previews/01-cover.png" width="104" alt="BUPTBachelorThesis 北京邮电大学本科论文模板"/> | **BUPTBachelorThesis 北京邮电大学本科论文模板**<br/><sub>MIT 协议 550+ 星北邮本科毕业设计模板，含任务书与成绩评定表</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/sheng-qiang/BUPTBachelorThesis) | [使用/AI指南](./thesis/bupt-bachelor-thesis/README.md)<br/>[模块截图](./thesis/bupt-bachelor-thesis/README_SHOWCASE.md) |
| <img src="thesis/hnuthesis/previews/01-cover.png" width="104" alt="hnuthesis 湖南大学硕士学位论文模板"/> | **hnuthesis 湖南大学硕士学位论文模板**<br/><sub>MIT 协议湖南大学硕博学位论文模板，已替换为开源/系统字体回退</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/hnuthesis/hnuthesis) | [使用/AI指南](./thesis/hnuthesis/README.md)<br/>[模块截图](./thesis/hnuthesis/README_SHOWCASE.md) |
| <img src="thesis/oxford-engsci-thesis/previews/01-cover.png" width="104" alt="Oxford EngSci 牛津大学工程科学系论文模板"/> | **Oxford EngSci 牛津大学工程科学系论文模板**<br/><sub>MIT 协议牛津大学工程科学系学位论文与报告模板（DPhil / Transfer / Confirmation）</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/Tinyblack/Oxford-EngSci-Thesis-Template) | [使用/AI指南](./thesis/oxford-engsci-thesis/README.md)<br/>[模块截图](./thesis/oxford-engsci-thesis/README_SHOWCASE.md) |
| <img src="thesis/fau-book/previews/01-cover.png" width="104" alt="FAU-Book 德国埃尔朗根大学数学学位论文/讲义类"/> | **FAU-Book 德国埃尔朗根大学数学学位论文/讲义类**<br/><sub>MIT 协议德国 FAU 数学系学位论文与课程讲义文档类（含参考文献与主题索引）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/FAU-AMMN/fau-book) | [使用/AI指南](./thesis/fau-book/README.md)<br/>[模块截图](./thesis/fau-book/README_SHOWCASE.md) |
| <img src="thesis/snu-ece-thesis/previews/01-cover.png" width="104" alt="SNU ECE 韩国首尔大学学士学位论文模板（非官方）"/> | **SNU ECE 韩国首尔大学学士学位论文模板（非官方）**<br/><sub>Unlicense 协议韩国首尔大学电气信息工程学士论文模板（韩英双语图注与目录）</sub> | `XeLaTeX` | `Unlicense` | `Verified` | [上游仓库](https://github.com/ylemkimon/SNU-ECE-BSc-thesis-LaTeX-template) | [使用/AI指南](./thesis/snu-ece-thesis/README.md)<br/>[模块截图](./thesis/snu-ece-thesis/README_SHOWCASE.md) |
| <img src="thesis/itam-thesis/previews/01-cover.png" width="104" alt="ITAM 墨西哥自治理工学院西语学位论文模板（非官方）"/> | **ITAM 墨西哥自治理工学院西语学位论文模板（非官方）**<br/><sub>本库首套拉美/西班牙语学位论文模板（MIT 仓库 / 含封面、声明、西英摘要与目录）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/vrmpx/templateTesisITAM) | [使用/AI指南](./thesis/itam-thesis/README.md)<br/>[模块截图](./thesis/itam-thesis/README_SHOWCASE.md) |

### 书籍与教材 (6)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="books/gaoxian-classical-mechanics/previews/01-cover.png" width="104" alt="经典力学（高显）风格教材模板"/> | **经典力学（高显）风格教材模板**<br/><sub>复刻科学出版社《经典力学》版面风格的物理教材模板</sub> | `XeLaTeX` | `MIT` | `Verified` | 本仓库原创 | [使用/AI指南](./books/gaoxian-classical-mechanics/README.md)<br/>[模块截图](./books/gaoxian-classical-mechanics/README_SHOWCASE.md) |
| <img src="books/cntextbook/previews/01-cover.png" width="104" alt="cntextbook 中文理工教材模板"/> | **cntextbook 中文理工教材模板**<br/><sub>基于 ctexbook 的现代中文教材模板，支持 B5/A4 与 TikZ 封面</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/SuiYueMengHen/cntextbook) | [使用/AI指南](./books/cntextbook/README.md)<br/>[模块截图](./books/cntextbook/README_SHOWCASE.md) |
| <img src="books/elegantbook/previews/01-cover.png" width="104" alt="ElegantBook 优雅书籍模板"/> | **ElegantBook 优雅书籍模板**<br/><sub>中文社区极具代表性的中英双语书籍与讲义模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ElegantLaTeX/ElegantBook) | [使用/AI指南](./books/elegantbook/README.md)<br/>[模块截图](./books/elegantbook/README_SHOWCASE.md) |
| <img src="books/kaobook/previews/01-cover.png" width="104" alt="kaobook 旁注风格学术书籍模板"/> | **kaobook 旁注风格学术书籍模板**<br/><sub>融合 Tufte 风格宽边栏旁注的学术书与讲义模板</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/fmarotta/kaobook) | [使用/AI指南](./books/kaobook/README.md)<br/>[模块截图](./books/kaobook/README_SHOWCASE.md) |
| <img src="books/latex-mimosis/previews/01-cover.png" width="104" alt="latex-mimosis 极简现代专著模板"/> | **latex-mimosis 极简现代专著模板**<br/><sub>受排版圣经启发、极简优雅的 LuaLaTeX 专著与博士论文模板</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/Pseudomanifold/latex-mimosis) | [使用/AI指南](./books/latex-mimosis/README.md)<br/>[模块截图](./books/latex-mimosis/README_SHOWCASE.md) |
| <img src="books/ctexbook-template/previews/01-cover.png" width="104" alt="ctexbook-template 极简中文书籍模板"/> | **ctexbook-template 极简中文书籍模板**<br/><sub>MIT 协议单文件中文书籍入门范本（含前言、代码、定理框与索引）</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/shenxiangzhuang/ctexbook-template) | [使用/AI指南](./books/ctexbook-template/README.md)<br/>[模块截图](./books/ctexbook-template/README_SHOWCASE.md) |

### 学术论文与预印本 (5)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="papers/arxiv-style/previews/01-title-abstract.png" width="104" alt="arxiv-style 经典预印本论文模板"/> | **arxiv-style 经典预印本论文模板**<br/><sub>基于 NeurIPS 美学、极简利落的 arXiv 预印本模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/kourgeorge/arxiv-style) | [使用/AI指南](./papers/arxiv-style/README.md)<br/>[模块截图](./papers/arxiv-style/README_SHOWCASE.md) |
| <img src="papers/arxiv-template-pro/previews/01-title.png" width="104" alt="arXiv-Template 现代资源栏论文模板"/> | **arXiv-Template 现代资源栏论文模板**<br/><sub>带 GitHub/HuggingFace/主页资源徽标与 Teaser 图的现代 AI 论文模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/choucisan/arXiv-Template) | [使用/AI指南](./papers/arxiv-template-pro/README.md)<br/>[模块截图](./papers/arxiv-template-pro/README_SHOWCASE.md) |
| <img src="papers/elegantpaper/previews/01-title.png" width="104" alt="ElegantPaper 工作论文模板"/> | **ElegantPaper 工作论文模板**<br/><sub>优雅的中英文学术工作论文、课程论文与技术报告模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ElegantLaTeX/ElegantPaper) | [使用/AI指南](./papers/elegantpaper/README.md)<br/>[模块截图](./papers/elegantpaper/README_SHOWCASE.md) |
| <img src="papers/scientific-article/previews/01-page1.png" width="104" alt="scientific-article 极简科学文章模板"/> | **scientific-article 极简科学文章模板**<br/><sub>轻量干净的英文期刊/实验文章双页即用模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/davidkowalk/latex_paper_template) | [使用/AI指南](./papers/scientific-article/README.md)<br/>[模块截图](./papers/scientific-article/README_SHOWCASE.md) |
| <img src="papers/review-response/previews/01-title.png" width="104" alt="Review Response 期刊审稿逐点回复模板"/> | **Review Response 期刊审稿逐点回复模板**<br/><sub>LPPL-1.3c 开源审稿意见逐点回复与修改高亮文档类（含 Cover Letter 与分条引用）</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/klb2/review-response-template) | [使用/AI指南](./papers/review-response/README.md)<br/>[模块截图](./papers/review-response/README_SHOWCASE.md) |

### 简历与 CV (11)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="resumes/awesome-cv/previews/01-page1.png" width="104" alt="Awesome-CV 现代高颜值简历套装"/> | **Awesome-CV 现代高颜值简历套装**<br/><sub>GitHub 近 3 万星现象级简历、学术 CV 与求职信套装</sub> | `LuaLaTeX` | `LPPL-1.3c` | `Extra Pkg` | [上游仓库](https://github.com/posquit0/Awesome-CV) | [使用/AI指南](./resumes/awesome-cv/README.md)<br/>[模块截图](./resumes/awesome-cv/README_SHOWCASE.md) |
| <img src="resumes/billryan-resume/previews/01-full.png" width="104" alt="billryan/resume 中英文优雅 XeLaTeX 简历"/> | **billryan/resume 中英文优雅 XeLaTeX 简历**<br/><sub>1.1 万星经典中英双语简历，支持照片位与技能条</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/billryan/resume) | [使用/AI指南](./resumes/billryan-resume/README.md)<br/>[模块截图](./resumes/billryan-resume/README_SHOWCASE.md) |
| <img src="resumes/sb2nov-resume/previews/01-full.png" width="104" alt="sb2nov/resume 极简工程师单页简历"/> | **sb2nov/resume 极简工程师单页简历**<br/><sub>程序员与 ATS 机筛最爱用的单文件极简一页简历</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/sb2nov/resume) | [使用/AI指南](./resumes/sb2nov-resume/README.md)<br/>[模块截图](./resumes/sb2nov-resume/README_SHOWCASE.md) |
| <img src="resumes/deedy-resume/previews/01-full.png" width="104" alt="Deedy-Resume 经典双栏单页简历"/> | **Deedy-Resume 经典双栏单页简历**<br/><sub>5000+ 星高信息密度双栏设计，CS/理工求职经典</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [上游仓库](https://github.com/deedy/Deedy-Resume) | [使用/AI指南](./resumes/deedy-resume/README.md)<br/>[模块截图](./resumes/deedy-resume/README_SHOWCASE.md) |
| <img src="resumes/twenty-seconds-cv/previews/01-full.png" width="104" alt="TwentySecondsCV 侧边栏现代简历"/> | **TwentySecondsCV 侧边栏现代简历**<br/><sub>浅灰侧边栏 + 圆形头像 + 技能条的 20 秒速读设计简历</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex) | [使用/AI指南](./resumes/twenty-seconds-cv/README.md)<br/>[模块截图](./resumes/twenty-seconds-cv/README_SHOWCASE.md) |
| <img src="resumes/simple-resume-cv/previews/01-page1.png" width="104" alt="simple-resume-cv 公有领域极简简历/CV"/> | **simple-resume-cv 公有领域极简简历/CV**<br/><sub>Unlicense 公有领域、结构严谨清爽的多页学术/求职 CV</sub> | `XeLaTeX` | `Unlicense` | `Verified` | [上游仓库](https://github.com/zachscrivena/simple-resume-cv) | [使用/AI指南](./resumes/simple-resume-cv/README.md)<br/>[模块截图](./resumes/simple-resume-cv/README_SHOWCASE.md) |
| <img src="resumes/cleancv/previews/01-page1.png" width="104" alt="CleanCV 极简模块化现代学术 CV"/> | **CleanCV 极简模块化现代学术 CV**<br/><sub>优雅克制、适合学者与研究生的英文多页 CV 模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/giladturok/CleanCV) | [使用/AI指南](./resumes/cleancv/README.md)<br/>[模块截图](./resumes/cleancv/README_SHOWCASE.md) |
| <img src="resumes/chinese-resume-work/previews/01-full.png" width="104" alt="中文求职简历 LaTeX 模板"/> | **中文求职简历 LaTeX 模板**<br/><sub>专为国内互联网/校招/社招定制的高颜值单页中文简历</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/kody1126/Chinese-resume-template-work) | [使用/AI指南](./resumes/chinese-resume-work/README.md)<br/>[模块截图](./resumes/chinese-resume-work/README_SHOWCASE.md) |
| <img src="resumes/mcdowell-cv/previews/01-full.png" width="104" alt="McDowell-CV 经典程序员简历模板"/> | **McDowell-CV 经典程序员简历模板**<br/><sub>2700+ 星、《Cracking the Coding Interview》作者推荐版式</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/dnl-blkv/mcdowell-cv) | [使用/AI指南](./resumes/mcdowell-cv/README.md)<br/>[模块截图](./resumes/mcdowell-cv/README_SHOWCASE.md) |
| <img src="resumes/chinese-resume-postgraduate/previews/01-full.png" width="104" alt="中文考研复试简历 LaTeX 模板"/> | **中文考研复试简历 LaTeX 模板**<br/><sub>专为考研复试、保研夏令营设计的单页中文学术简历</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/kody1126/Chinese-resume-template-postgraduate) | [使用/AI指南](./resumes/chinese-resume-postgraduate/README.md)<br/>[模块截图](./resumes/chinese-resume-postgraduate/README_SHOWCASE.md) |
| <img src="resumes/latexcv/previews/01-modern.png" width="104" alt="latexcv 五合一高星简历集合"/> | **latexcv 五合一高星简历集合**<br/><sub>3300+ 星、内含 Modern / Classic / Minimalistic / Infographics 等 5 套风格</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/jankapunkt/latexcv) | [使用/AI指南](./resumes/latexcv/README.md)<br/>[模块截图](./resumes/latexcv/README_SHOWCASE.md) |

### 学术海报 (7)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="posters/gemini-poster/previews/01-full.png" width="104" alt="gemini 现代极简学术海报模板"/> | **gemini 现代极简学术海报模板**<br/><sub>基于 beamerposter 的大气 A0 学术会议海报，内置 16+ 高校配色</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/anishathalye/gemini) | [使用/AI指南](./posters/gemini-poster/README.md)<br/>[模块截图](./posters/gemini-poster/README_SHOWCASE.md) |
| <img src="posters/china3dv-poster/previews/01-full.png" width="104" alt="china3dv-poster 计算机视觉会议海报"/> | **china3dv-poster 计算机视觉会议海报**<br/><sub>清爽宽幅横版 3D/CV 学术海报模板（MIT）</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/yxlao/china3dv-poster-template) | [使用/AI指南](./posters/china3dv-poster/README.md)<br/>[模块截图](./posters/china3dv-poster/README_SHOWCASE.md) |
| <img src="posters/lu-tikzposter/previews/01-full.png" width="104" alt="LU-tikzposter 隆德大学 TikZ 学术海报"/> | **LU-tikzposter 隆德大学 TikZ 学术海报**<br/><sub>基于 tikzposter 的 A0 横版/竖版双规格科研会议海报模板</sub> | `pdfLaTeX` | `MIT` | `Extra Pkg` | [上游仓库](https://github.com/DavidGillsjo/LU-tikzposter) | [使用/AI指南](./posters/lu-tikzposter/README.md)<br/>[模块截图](./posters/lu-tikzposter/README_SHOWCASE.md) |
| <img src="posters/tudoposter/previews/01-full.png" width="104" alt="tudoposter 多特蒙德工大 A0 竖版学术海报"/> | **tudoposter 多特蒙德工大 A0 竖版学术海报**<br/><sub>清爽现代的 A0 竖版 beamerposter 会议海报（LuaLaTeX）</sub> | `LuaLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/maxnoe/tudoposter) | [使用/AI指南](./posters/tudoposter/README.md)<br/>[模块截图](./posters/tudoposter/README_SHOWCASE.md) |
| <img src="posters/betterposterv2/previews/01-full.png" width="104" alt="Better Poster v2 现代学术海报文档类"/> | **Better Poster v2 现代学术海报文档类**<br/><sub>LPPL-1.3c 开源 #betterposter v2 学术海报类（高信息密度横幅 + 双栏结果 + 代码区）</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/M4a1x/betterposterv2) | [使用/AI指南](./posters/betterposterv2/README.md)<br/>[模块截图](./posters/betterposterv2/README_SHOWCASE.md) |
| <img src="posters/marrakech-poster/previews/01-full.png" width="104" alt="Marrakech Poster 多配色 A0 科研海报主题"/> | **Marrakech Poster 多配色 A0 科研海报主题**<br/><sub>MIT 协议 11 套城市配色 A0 三栏海报（含图文摘要、消融实验表与同步 TikZ 图）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/asadikine/marrakech-poster) | [使用/AI指南](./posters/marrakech-poster/README.md)<br/>[模块截图](./posters/marrakech-poster/README_SHOWCASE.md) |
| <img src="posters/modernposter/previews/01-full.png" width="104" alt="Modernposter Metropolis 风格双栏 A0 海报类"/> | **Modernposter Metropolis 风格双栏 A0 海报类**<br/><sub>CC-BY-SA-4.0 极简现代 Metropolis 配色双栏 a0poster 类（22 KB 零位图）</sub> | `pdfLaTeX` | `CC-BY-SA-4.0` | `Verified` | [上游仓库](https://github.com/derlerd/modernposter) | [使用/AI指南](./posters/modernposter/README.md)<br/>[模块截图](./posters/modernposter/README_SHOWCASE.md) |

### 笔记与讲义 (6)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="notes/elegantnote/previews/01-cover.png" width="104" alt="ElegantNote 优雅笔记与讲义模板"/> | **ElegantNote 优雅笔记与讲义模板**<br/><sub>专为 Pad/Kindle 阅读与日常课程笔记优化的护眼双语模板</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/ElegantLaTeX/ElegantNote) | [使用/AI指南](./notes/elegantnote/README.md)<br/>[模块截图](./notes/elegantnote/README_SHOWCASE.md) |
| <img src="notes/songti-morandi-note/previews/01-cover.png" width="104" alt="宋体莫兰迪高颜值笔记模板"/> | **宋体莫兰迪高颜值笔记模板**<br/><sub>宋体排版搭配莫兰迪低饱和度色块的中文复习笔记模板</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/hongyulyu714-prog/LaTeX-Songti-Morandi-Template) | [使用/AI指南](./notes/songti-morandi-note/README.md)<br/>[模块截图](./notes/songti-morandi-note/README_SHOWCASE.md) |
| <img src="notes/traviscj-notes/previews/01-page1.png" width="104" alt="traviscj 极简英文课程笔记模板"/> | **traviscj 极简英文课程笔记模板**<br/><sub>Unlicense 公有领域、仅 16 KB 的清爽单文件学术笔记模板</sub> | `pdfLaTeX` | `Unlicense` | `Verified` | [上游仓库](https://github.com/traviscj/latex-notes-template) | [使用/AI指南](./notes/traviscj-notes/README.md)<br/>[模块截图](./notes/traviscj-notes/README_SHOWCASE.md) |
| <img src="notes/thu-ama-cheatsheet/previews/01-page1.png" width="104" alt="清华应用近世代数考试速查表模板"/> | **清华应用近世代数考试速查表模板**<br/><sub>高密度多栏公式卡片排版，专为开卷考试 A4 小抄/知识速查设计</sub> | `XeLaTeX` | `CC-BY-4.0` | `Verified` | [上游仓库](https://github.com/duskmoon314/thu-ama-cheatsheet) | [使用/AI指南](./notes/thu-ama-cheatsheet/README.md)<br/>[模块截图](./notes/thu-ama-cheatsheet/README_SHOWCASE.md) |
| <img src="notes/loom-notes/previews/01-cover.png" width="104" alt="Loom 织纹主动回忆学习笔记模板（Overleaf Libertinus 版）"/> | **Loom 织纹主动回忆学习笔记模板（Overleaf Libertinus 版）**<br/><sub>184 星标 MIT 协议中英双语主动回忆笔记类（织纹封面 + 边注问题 + 掌握度条）</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/Polaris-Aeterna/loom-notes) | [使用/AI指南](./notes/loom-notes/README.md)<br/>[模块截图](./notes/loom-notes/README_SHOWCASE.md) |
| <img src="notes/lecture-notes-class/previews/01-cover.png" width="104" alt="LaTeX Lecture Notes 学术课程/研讨/报告讲义类"/> | **LaTeX Lecture Notes 学术课程/研讨/报告讲义类**<br/><sub>112 星标 MIT 协议 CTAN 多模式讲义文档类（支持 course/seminar/talk 与边注）</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/vhbelvadi/LaTeX-lecture-notes-class) | [使用/AI指南](./notes/lecture-notes-class/README.md)<br/>[模块截图](./notes/lecture-notes-class/README_SHOWCASE.md) |

### 作业与试卷 (7)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="homework-exams/latex-homework/previews/01-cover.png" width="104" alt="latex-homework 经典课程作业模板"/> | **latex-homework 经典课程作业模板**<br/><sub>清晰规范的理工科课程作业、证明题与解答单文件模板</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/jdavis/latex-homework-template) | [使用/AI指南](./homework-exams/latex-homework/README.md)<br/>[模块截图](./homework-exams/latex-homework/README_SHOWCASE.md) |
| <img src="homework-exams/exam-zh/previews/01-page1.png" width="104" alt="exam-zh 中文标准试卷模板"/> | **exam-zh 中文标准试卷模板**<br/><sub>高度还原国内高考/期末标准排版的中文试卷与解答宏包</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/xkwxdyy/exam-zh) | [使用/AI指南](./homework-exams/exam-zh/README.md)<br/>[模块截图](./homework-exams/exam-zh/README_SHOWCASE.md) |
| <img src="homework-exams/gaokaotex/previews/01-page1.png" width="104" alt="GaokaoTeX 模拟试卷与答题卡套装"/> | **GaokaoTeX 模拟试卷与答题卡套装**<br/><sub>支持 A3/A4 试卷、A/B 答题卡、双栏与密封线的中文试卷模板</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/SuiYueMengHen/GaokaoTeX) | [使用/AI指南](./homework-exams/gaokaotex/README.md)<br/>[模块截图](./homework-exams/gaokaotex/README_SHOWCASE.md) |
| <img src="homework-exams/nsfc-application/previews/01-page1.png" width="104" alt="NSFC 国家自然科学基金申请书正文模板（2026 版）"/> | **NSFC 国家自然科学基金申请书正文模板（2026 版）**<br/><sub>千星 MIT 协议国自然面上项目正文 LaTeX 模板（含 GB/T 7714）</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/Ruzim/NSFC-application-template-latex) | [使用/AI指南](./homework-exams/nsfc-application/README.md)<br/>[模块截图](./homework-exams/nsfc-application/README_SHOWCASE.md) |
| <img src="homework-exams/sysu-labreport/previews/01-cover.png" width="104" alt="中山大学物理与天文学院实验报告模板"/> | **中山大学物理与天文学院实验报告模板**<br/><sub>含预习报告、实验记录、分析讨论与物理势能图的高颜值实验报告</sub> | `XeLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/huanyushi/SYSU-SPA-Labreport-Template) | [使用/AI指南](./homework-exams/sysu-labreport/README.md)<br/>[模块截图](./homework-exams/sysu-labreport/README_SHOWCASE.md) |
| <img src="homework-exams/shu-labreport/previews/01-cover.png" width="104" alt="上海大学课程实验报告模板"/> | **上海大学课程实验报告模板**<br/><sub>轻量简洁的计算机/操作系统实验报告封面与正文类</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/LuminolT/SHU-Lab-Report-Template) | [使用/AI指南](./homework-exams/shu-labreport/README.md)<br/>[模块截图](./homework-exams/shu-labreport/README_SHOWCASE.md) |
| <img src="homework-exams/nju-report/previews/01-cover.png" width="104" alt="NJUReport 南京大学通用课程作业报告模板"/> | **NJUReport 南京大学通用课程作业报告模板**<br/><sub>Apache-2.0 协议、2 秒出稿的清爽中文课程报告封面模板</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [上游仓库](https://github.com/Sensente/NJU_LaTex_Template) | [使用/AI指南](./homework-exams/nju-report/README.md)<br/>[模块截图](./homework-exams/nju-report/README_SHOWCASE.md) |

### 科研绘图与 TikZ (7)

| 预览 | 模板名称与简介 | 引擎 | 协议 | 状态 | 原始地址 | 文档 |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="diagrams/awesome-latex-drawing/previews/01-bayesnet.png" width="104" alt="awesome-latex-drawing 科研绘图与 TikZ 合集"/> | **awesome-latex-drawing 科研绘图与 TikZ 合集**<br/><sub>2000+ 星 MIT 协议科研矢量绘图宝库：贝叶斯网、张量分解、架构图与 pgfplots</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/xinychen/awesome-latex-drawing) | [使用/AI指南](./diagrams/awesome-latex-drawing/README.md)<br/>[模块截图](./diagrams/awesome-latex-drawing/README_SHOWCASE.md) |
| <img src="diagrams/plotneuralnet/previews/01-unet.png" width="104" alt="PlotNeuralNet 神经网络结构矢量绘图库"/> | **PlotNeuralNet 神经网络结构矢量绘图库**<br/><sub>25k 星标 MIT 协议 LaTeX/TikZ 深度学习网络结构图工具包（含 6 套纯矢量范例）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/HarisIqbal88/PlotNeuralNet) | [使用/AI指南](./diagrams/plotneuralnet/README.md)<br/>[模块截图](./diagrams/plotneuralnet/README_SHOWCASE.md) |
| <img src="diagrams/annotate-equations/previews/01-cover.png" width="104" alt="Annotate Equations TikZ 公式高亮标注宏包"/> | **Annotate Equations TikZ 公式高亮标注宏包**<br/><sub>MIT 协议 CTAN 公式彩色高亮与箭头注释宏包（含 7 页完整文档与多组示例）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/st--/annotate-equations) | [使用/AI指南](./diagrams/annotate-equations/README.md)<br/>[模块截图](./diagrams/annotate-equations/README_SHOWCASE.md) |
| <img src="diagrams/tikz-bayesnet/previews/01-reference.png" width="104" alt="TikZ BayesNet 贝叶斯网络与概率图模型库"/> | **TikZ BayesNet 贝叶斯网络与概率图模型库**<br/><sub>864 星标 MIT 协议贝叶斯网络、有向因子图与盘记号（Plate）TikZ 宏库</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/jluttine/tikz-bayesnet) | [使用/AI指南](./diagrams/tikz-bayesnet/README.md)<br/>[模块截图](./diagrams/tikz-bayesnet/README_SHOWCASE.md) |
| <img src="diagrams/petarv-tikz/previews/01-dgi.png" width="104" alt="PetarV-/TikZ 图神经网络与算法纯矢量图集"/> | **PetarV-/TikZ 图神经网络与算法纯矢量图集**<br/><sub>1,429 星标 MIT 协议 65 套独立纯 PGF/TikZ 矢量图（GNN/GAT/CycleGAN/BiLSTM/图算法）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/PetarV-/TikZ) | [使用/AI指南](./diagrams/petarv-tikz/README.md)<br/>[模块截图](./diagrams/petarv-tikz/README_SHOWCASE.md) |
| <img src="diagrams/optikz/previews/01-cover.png" width="104" alt="optikz 光学实验光路 TikZ 绘图宏包"/> | **optikz 光学实验光路 TikZ 绘图宏包**<br/><sub>LPPL-1.3c 激光与光学实验光路绘图包（24 页完整手册 + 20 个可运行示例）</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [上游仓库](https://github.com/Tatze99/optikz) | [使用/AI指南](./diagrams/optikz/README.md)<br/>[模块截图](./diagrams/optikz/README_SHOWCASE.md) |
| <img src="diagrams/circuitikz-examples/previews/01-phaseshiftosc.png" width="104" alt="CircuiTikZ 经典电子电路矢量图集"/> | **CircuiTikZ 经典电子电路矢量图集**<br/><sub>MIT 协议 8 套独立可编译电子电路矢量原理图（运放/滤波器/振荡器/比较器）</sub> | `pdfLaTeX` | `MIT` | `Verified` | [上游仓库](https://github.com/kroux/circuitikz-examples) | [使用/AI指南](./diagrams/circuitikz-examples/README.md)<br/>[模块截图](./diagrams/circuitikz-examples/README_SHOWCASE.md) |

### 超大 LaTeX 集合仓库导航（Mega Collections）

> 为保持本仓库轻快可直接克隆，以下百兆级合集或总索引仓库通过外部链接统一归档（完整数据见 [`catalog/collections.json`](./catalog/collections.json)）：

| 集合名称 | 协议 | 星标 | 约体积 | 说明 | 原始地址 |
| --- | :---: | :---: | :---: | --- | --- |
| **ChineseResearchLaTeX** | `MIT` | `3157` | `263 MB` | 中国科研常用超大型 LaTeX 模板合集，覆盖基金申请、高校学位论文、期刊会议、实验报告与常用宏技巧。 | [huangwb8/ChineseResearchLaTeX](https://github.com/huangwb8/ChineseResearchLaTeX) |
| **pandoc-latex-template (Eisvogel)** | `BSD-3-Clause` | `7317` | `172 MB` | 最经典的 Markdown/Pandoc 转 LaTeX PDF 电子书与技术报告模板（Eisvogel）。 | [Wandmalfarbe/pandoc-latex-template](https://github.com/Wandmalfarbe/pandoc-latex-template) |
| **ultimate-beamer-theme-list** | `unspecified` | `1837` | `1 MB` | 全球社区整理的 Beamer 演示主题终极索引清单，含大量截图对比。 | [martinbjeldbak/ultimate-beamer-theme-list](https://github.com/martinbjeldbak/ultimate-beamer-theme-list) |
| **awesome-LaTeX** | `CC-BY-SA` | `1692` | `1 MB` | 权威 Awesome LaTeX 资源总索引，汇总编辑器、宏包、模板、字体与绘图工具。 | [egeerardyn/awesome-LaTeX](https://github.com/egeerardyn/awesome-LaTeX) |
| **hantang/latex-templates** | `MIT` | `855` | `5 MB` | 国内外高校学位论文与综合 LaTeX 模板大型导航仓库。 | [hantang/latex-templates](https://github.com/hantang/latex-templates) |
| **awesome-latex-thesis** | `unspecified` | `56` | `1 MB` | USTC TUG 整理的中国高校学位论文 LaTeX 模板汇总表。 | [ustctug/awesome-latex-thesis](https://github.com/ustctug/awesome-latex-thesis) |
| **BIThesis** | `LPPL-1.3c` | `1211` | `59 MB` | 北京理工大学非官方 LaTeX 模板全家桶，含本/硕/博论文、开题与实验报告。 | [BITNP/BIThesis](https://github.com/BITNP/BIThesis) |
| **HagenbergThesis** | `CC-BY-4.0` | `237` | `594 MB` | 奥地利 Hagenberg 应用科学大学大型学位论文与科研排版套装。 | [Digital-Media/HagenbergThesis](https://github.com/Digital-Media/HagenbergThesis) |

### 国内外更多高校论文模板索引（外部参考）

| 地区 | 高校 / 机构 | 协议 | 星标 | 备注 | 原始地址 |
| :---: | --- | :---: | :---: | --- | --- |
| `CN` | **中国科学院大学 (UCAS)** | `unspecified` | `3938` | 大型国科大学位论文模板 | [mohuangrui/ucasthesis](https://github.com/mohuangrui/ucasthesis) |
| `CN` | **北京航空航天大学 (BUAA)** | `custom` | `1291` | 北航本硕博学位论文模板 | [BHOSC/BUAAthesis](https://github.com/BHOSC/BUAAthesis) |
| `CN` | **北京大学 (PKU)** | `unspecified` | `635` | 北大经典硕博学位论文模板 | [CasperVector/pkuthss](https://github.com/CasperVector/pkuthss) |
| `CN` | **南方科技大学 (SUSTech)** | `LPPL-1.3c` | `350` | 因体积约 50MB 改由索引收录 | [iydon/sustechthesis](https://github.com/iydon/sustechthesis) |
| `CN` | **华中科技大学 (HUST)** | `MIT` | `333` | 华科本科毕业论文模板 | [skinaze/HUSTPaperTemp](https://github.com/skinaze/HUSTPaperTemp) |
| `CN` | **深圳大学 (SZU)** | `MIT` | `157` | 深大硕士学位论文长期支持模板 | [Cao-Wuhui/SZU_Latex_Master_Template](https://github.com/Cao-Wuhui/SZU_Latex_Master_Template) |
| `CN` | **东南大学 (SEU)** | `MIT` | `133` | 因体积约 30MB 改由索引收录 | [seucs/seuthesis](https://github.com/seucs/seuthesis) |
| `CN` | **桂林电子科技大学 (GUET)** | `LPPL-1.3c` | `139` | 桂电硕博学位论文模板 | [YanMing-lxb/GUET_Thesis_LaTeX](https://github.com/YanMing-lxb/GUET_Thesis_LaTeX) |
| `CN` | **南京航空航天大学 (NUAA)** | `Apache-2.0` | `426` | 支持中英日三语学位论文 | [nuaatug/nuaathesis](https://github.com/nuaatug/nuaathesis) |
| `CN` | **华东师范大学 (ECNU)** | `LPPL-1.3c` | `88` | 华东师大学位论文模板 | [Koyamin/ecnuthesis](https://github.com/Koyamin/ecnuthesis) |
| `Global` | **Massachusetts Institute of Technology (MIT)** | `LPPL-1.3c` | `0` | 官方支持无障碍 PDF/UA 学位论文 | [mitthesis (CTAN)](https://ctan.org/pkg/mitthesis) |
| `Global` | **University of Oxford** | `custom` | `216` | 经典牛津 DPhil 模板（工程系 MIT 版已本地收录） | [mcmanigle/OxThesis](https://github.com/mcmanigle/OxThesis) |
| `Global` | **TU Delft** | `unspecified` | `78` | 代尔夫特理工大学报告与论文模板 | [dzwaneveld/tudelft-report-thesis-template](https://github.com/dzwaneveld/tudelft-report-thesis-template) |
| `Global` | **Russia PhD / Scientific Standard** | `CC-BY-4.0` | `1561` | 高星多语学位论文标杆模板 | [AndreyAkinshin/Russian-Phd-LaTeX-Dissertation-Template](https://github.com/AndreyAkinshin/Russian-Phd-LaTeX-Dissertation-Template) |
| `Global` | **Harvard / Stanford / Princeton (Dissertate)** | `AGPL-3.0` | `758` | 因 AGPL 协议仅作外部索引链接 | [suchow/Dissertate](https://github.com/suchow/Dissertate) |
| `Global` | **ClassicThesis** | `GPL-2.0` | `56` | 经典 Bringhurst 风格（因 GPL 仅作外部索引） | [classicthesis/classicthesis](https://github.com/classicthesis/classicthesis) |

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

**Awesome LaTeX Templates Hub** is a curated collection of **81 open-source LaTeX templates** across **9 categories** (including **16 Beamer presentation themes** and **16 university thesis classes**), verified locally with **358 rendered module screenshots**.

Every non-original template explicitly credits its upstream repository URL and original license. Each template folder includes:

1. **`README.md`** — Human- and AI-agent-friendly build guide, class options, editing conventions, and troubleshooting.
2. **`README_SHOWCASE.md`** — Key highlights and high-resolution rendered screenshots for every core module.

Visit the **[Interactive GitHub Pages Gallery](https://suiyuemenghen.github.io/latex-templates-hub/)** to filter by category, engine, language, or license, inspect module screenshots, copy compile commands, and vote via live GitHub Issues reactions.

### Template Directory

### Beamer Slides (16)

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
| <img src="slides/sunyancn-beamer/previews/01-toc.png" width="104" alt="SunYanCN Chinese Academic Beamer"/> | **SunYanCN Chinese Academic Beamer**<br/><sub>Popular MIT-licensed Chinese academic Beamer theme</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/SunYanCN/Latex-Beamer-Template) | [Guide](./slides/sunyancn-beamer/README.md)<br/>[Showcase](./slides/sunyancn-beamer/README_SHOWCASE.md) |
| <img src="slides/pku-beamer-2026/previews/01-title.png" width="104" alt="Minimalist PKU Beamer 2026"/> | **Minimalist PKU Beamer 2026**<br/><sub>Modern 2026 minimalist PKU-style 16:9 Beamer theme</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/rexera/minimalist-pku-beamer-2026) | [Guide](./slides/pku-beamer-2026/README.md)<br/>[Showcase](./slides/pku-beamer-2026/README_SHOWCASE.md) |
| <img src="slides/dlut-beamer-v2/previews/01-title.png" width="104" alt="DLUT Beamer Slide V2"/> | **DLUT Beamer Slide V2**<br/><sub>Clean modern Dalian University of Technology Beamer theme</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/iamjarryfeng/DLUT-Beamer-Slide-V2) | [Guide](./slides/dlut-beamer-v2/README.md)<br/>[Showcase](./slides/dlut-beamer-v2/README_SHOWCASE.md) |
| <img src="slides/ruc-beamer/previews/01-title.png" width="104" alt="RUC Beamer Theme"/> | **RUC Beamer Theme**<br/><sub>Renmin University of China red Beamer theme</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/GohUnTsuan/RUC-Beamer-Theme) | [Guide](./slides/ruc-beamer/README.md)<br/>[Showcase](./slides/ruc-beamer/README_SHOWCASE.md) |
| <img src="slides/urinx-latex-ppt/previews/01-blood-red.png" width="104" alt="Urinx 7-Theme LaTeX PPT Collection"/> | **Urinx 7-Theme LaTeX PPT Collection**<br/><sub>Apache-2.0 collection of 7 color-coded academic Beamer PPT themes</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [Upstream](https://github.com/Urinx/LaTeX-PPT-Template) | [Guide](./slides/urinx-latex-ppt/README.md)<br/>[Showcase](./slides/urinx-latex-ppt/README_SHOWCASE.md) |
| <img src="slides/unipi-beamer/previews/01-cover.png" width="104" alt="UniPi-Inspired Academic Beamer Theme"/> | **UniPi-Inspired Academic Beamer Theme**<br/><sub>Unofficial MIT-licensed academic Beamer theme inspired by University of Pisa colors (61-page guide)</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/Angelido/beamer-template) | [Guide](./slides/unipi-beamer/README.md)<br/>[Showcase](./slides/unipi-beamer/README_SHOWCASE.md) |

### Theses & Dissertations (16)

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
| <img src="thesis/tongjithesis/previews/01-cover.png" width="104" alt="TongjiThesis (Tongji Univ.)"/> | **TongjiThesis (Tongji Univ.)**<br/><sub>Comprehensive Tongji University thesis, proposal, and midterm class</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/TJ-CSCCG/TongjiThesis) | [Guide](./thesis/tongjithesis/README.md)<br/>[Showcase](./thesis/tongjithesis/README_SHOWCASE.md) |
| <img src="thesis/hfuttug-thesis/previews/01-cover.png" width="104" alt="HFUT Thesis Template"/> | **HFUT Thesis Template**<br/><sub>Lightweight, out-of-the-box thesis template for HFUT</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/HFUTTUG/HFUT_Thesis) | [Guide](./thesis/hfuttug-thesis/README.md)<br/>[Showcase](./thesis/hfuttug-thesis/README_SHOWCASE.md) |
| <img src="thesis/bupt-bachelor-thesis/previews/01-cover.png" width="104" alt="BUPT Bachelor Thesis Template"/> | **BUPT Bachelor Thesis Template**<br/><sub>MIT-licensed 550+ star BUPT undergraduate thesis template</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/sheng-qiang/BUPTBachelorThesis) | [Guide](./thesis/bupt-bachelor-thesis/README.md)<br/>[Showcase](./thesis/bupt-bachelor-thesis/README_SHOWCASE.md) |
| <img src="thesis/hnuthesis/previews/01-cover.png" width="104" alt="hnuthesis (Hunan University)"/> | **hnuthesis (Hunan University)**<br/><sub>MIT-licensed Hunan University master's thesis template</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/hnuthesis/hnuthesis) | [Guide](./thesis/hnuthesis/README.md)<br/>[Showcase](./thesis/hnuthesis/README_SHOWCASE.md) |
| <img src="thesis/oxford-engsci-thesis/previews/01-cover.png" width="104" alt="Oxford Engineering Science Thesis"/> | **Oxford Engineering Science Thesis**<br/><sub>MIT-licensed University of Oxford Engineering Science thesis template</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/Tinyblack/Oxford-EngSci-Thesis-Template) | [Guide](./thesis/oxford-engsci-thesis/README.md)<br/>[Showcase](./thesis/oxford-engsci-thesis/README_SHOWCASE.md) |
| <img src="thesis/fau-book/previews/01-cover.png" width="104" alt="FAU-Book Mathematics Thesis & Lecture Notes Class"/> | **FAU-Book Mathematics Thesis & Lecture Notes Class**<br/><sub>MIT-licensed FAU Erlangen-Nürnberg mathematics thesis and lecture notes class</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/FAU-AMMN/fau-book) | [Guide](./thesis/fau-book/README.md)<br/>[Showcase](./thesis/fau-book/README_SHOWCASE.md) |
| <img src="thesis/snu-ece-thesis/previews/01-cover.png" width="104" alt="SNU ECE Bachelor's Thesis Template (Unofficial)"/> | **SNU ECE Bachelor's Thesis Template (Unofficial)**<br/><sub>Unlicense Korean/English Seoul National University ECE BSc thesis template</sub> | `XeLaTeX` | `Unlicense` | `Verified` | [Upstream](https://github.com/ylemkimon/SNU-ECE-BSc-thesis-LaTeX-template) | [Guide](./thesis/snu-ece-thesis/README.md)<br/>[Showcase](./thesis/snu-ece-thesis/README_SHOWCASE.md) |
| <img src="thesis/itam-thesis/previews/01-cover.png" width="104" alt="ITAM Spanish Thesis Template (Unofficial)"/> | **ITAM Spanish Thesis Template (Unofficial)**<br/><sub>First Latin American Spanish thesis template in the hub (MIT repo, unofficial)</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/vrmpx/templateTesisITAM) | [Guide](./thesis/itam-thesis/README.md)<br/>[Showcase](./thesis/itam-thesis/README_SHOWCASE.md) |

### Books & Textbooks (6)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="books/gaoxian-classical-mechanics/previews/01-cover.png" width="104" alt="Gaoxian Classical Mechanics Textbook"/> | **Gaoxian Classical Mechanics Textbook**<br/><sub>Science Press style Chinese physics textbook class on ctexbook</sub> | `XeLaTeX` | `MIT` | `Verified` | Original | [Guide](./books/gaoxian-classical-mechanics/README.md)<br/>[Showcase](./books/gaoxian-classical-mechanics/README_SHOWCASE.md) |
| <img src="books/cntextbook/previews/01-cover.png" width="104" alt="cntextbook"/> | **cntextbook**<br/><sub>Modern Chinese textbook template with B5/A4 sizing and TikZ cover</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/SuiYueMengHen/cntextbook) | [Guide](./books/cntextbook/README.md)<br/>[Showcase](./books/cntextbook/README_SHOWCASE.md) |
| <img src="books/elegantbook/previews/01-cover.png" width="104" alt="ElegantBook"/> | **ElegantBook**<br/><sub>Refined bilingual LaTeX book template with 5 color themes</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ElegantLaTeX/ElegantBook) | [Guide](./books/elegantbook/README.md)<br/>[Showcase](./books/elegantbook/README_SHOWCASE.md) |
| <img src="books/kaobook/previews/01-cover.png" width="104" alt="kaobook"/> | **kaobook**<br/><sub>Modern Tufte-inspired book and lecture-notes class with margin notes</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/fmarotta/kaobook) | [Guide](./books/kaobook/README.md)<br/>[Showcase](./books/kaobook/README_SHOWCASE.md) |
| <img src="books/latex-mimosis/previews/01-cover.png" width="104" alt="latex-mimosis"/> | **latex-mimosis**<br/><sub>Minimal, modern LuaLaTeX package for books and dissertations</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/Pseudomanifold/latex-mimosis) | [Guide](./books/latex-mimosis/README.md)<br/>[Showcase](./books/latex-mimosis/README_SHOWCASE.md) |
| <img src="books/ctexbook-template/previews/01-cover.png" width="104" alt="Minimal ctexbook Chinese Book"/> | **Minimal ctexbook Chinese Book**<br/><sub>Minimal MIT-licensed Chinese book starter built on ctexbook</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/shenxiangzhuang/ctexbook-template) | [Guide](./books/ctexbook-template/README.md)<br/>[Showcase](./books/ctexbook-template/README_SHOWCASE.md) |

### Papers & Preprints (5)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="papers/arxiv-style/previews/01-title-abstract.png" width="104" alt="arXiv Style Preprint"/> | **arXiv Style Preprint**<br/><sub>Clean NeurIPS-inspired LaTeX preprint template for arXiv</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/kourgeorge/arxiv-style) | [Guide](./papers/arxiv-style/README.md)<br/>[Showcase](./papers/arxiv-style/README_SHOWCASE.md) |
| <img src="papers/arxiv-template-pro/previews/01-title.png" width="104" alt="arXiv Template (with Resource Links)"/> | **arXiv Template (with Resource Links)**<br/><sub>Modern AI/ML arXiv preprint with GitHub/HF links and teaser figure</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/choucisan/arXiv-Template) | [Guide](./papers/arxiv-template-pro/README.md)<br/>[Showcase](./papers/arxiv-template-pro/README_SHOWCASE.md) |
| <img src="papers/elegantpaper/previews/01-title.png" width="104" alt="ElegantPaper"/> | **ElegantPaper**<br/><sub>Refined bilingual working paper and term-paper template</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ElegantLaTeX/ElegantPaper) | [Guide](./papers/elegantpaper/README.md)<br/>[Showcase](./papers/elegantpaper/README_SHOWCASE.md) |
| <img src="papers/scientific-article/previews/01-page1.png" width="104" alt="Scientific Article Template"/> | **Scientific Article Template**<br/><sub>Compact, MIT-licensed scientific article template</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/davidkowalk/latex_paper_template) | [Guide](./papers/scientific-article/README.md)<br/>[Showcase](./papers/scientific-article/README_SHOWCASE.md) |
| <img src="papers/review-response/previews/01-title.png" width="104" alt="Review Response to Reviewers Template"/> | **Review Response to Reviewers Template**<br/><sub>LPPL-1.3c KOMA-Script class for point-by-point peer-review response letters</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/klb2/review-response-template) | [Guide](./papers/review-response/README.md)<br/>[Showcase](./papers/review-response/README_SHOWCASE.md) |

### Resumes & CVs (11)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="resumes/awesome-cv/previews/01-page1.png" width="104" alt="Awesome-CV"/> | **Awesome-CV**<br/><sub>Flagship ~29k-star modern resume, CV, and cover letter suite</sub> | `LuaLaTeX` | `LPPL-1.3c` | `Extra Pkg` | [Upstream](https://github.com/posquit0/Awesome-CV) | [Guide](./resumes/awesome-cv/README.md)<br/>[Showcase](./resumes/awesome-cv/README_SHOWCASE.md) |
| <img src="resumes/billryan-resume/previews/01-full.png" width="104" alt="Bill Ryan Resume (CN/EN)"/> | **Bill Ryan Resume (CN/EN)**<br/><sub>Classic 11k+ star bilingual XeLaTeX resume with photo and skill bars</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/billryan/resume) | [Guide](./resumes/billryan-resume/README.md)<br/>[Showcase](./resumes/billryan-resume/README_SHOWCASE.md) |
| <img src="resumes/sb2nov-resume/previews/01-full.png" width="104" alt="sb2nov Software Engineer Resume"/> | **sb2nov Software Engineer Resume**<br/><sub>Minimalist, ATS-friendly single-file software engineer resume</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/sb2nov/resume) | [Guide](./resumes/sb2nov-resume/README.md)<br/>[Showcase](./resumes/sb2nov-resume/README_SHOWCASE.md) |
| <img src="resumes/deedy-resume/previews/01-full.png" width="104" alt="Deedy Resume"/> | **Deedy Resume**<br/><sub>5k+ star high-density two-column single-page resume</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [Upstream](https://github.com/deedy/Deedy-Resume) | [Guide](./resumes/deedy-resume/README.md)<br/>[Showcase](./resumes/deedy-resume/README_SHOWCASE.md) |
| <img src="resumes/twenty-seconds-cv/previews/01-full.png" width="104" alt="Twenty Seconds Curriculum Vitae"/> | **Twenty Seconds Curriculum Vitae**<br/><sub>Modern sidebar CV designed to be scanned in 20 seconds</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/spagnuolocarmine/TwentySecondsCurriculumVitae-LaTex) | [Guide](./resumes/twenty-seconds-cv/README.md)<br/>[Showcase](./resumes/twenty-seconds-cv/README_SHOWCASE.md) |
| <img src="resumes/simple-resume-cv/previews/01-page1.png" width="104" alt="Simple Resume / CV"/> | **Simple Resume / CV**<br/><sub>Clean Unlicense multi-page resume and academic CV template</sub> | `XeLaTeX` | `Unlicense` | `Verified` | [Upstream](https://github.com/zachscrivena/simple-resume-cv) | [Guide](./resumes/simple-resume-cv/README.md)<br/>[Showcase](./resumes/simple-resume-cv/README_SHOWCASE.md) |
| <img src="resumes/cleancv/previews/01-page1.png" width="104" alt="CleanCV"/> | **CleanCV**<br/><sub>Modern, minimal, and modular LaTeX academic CV template</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/giladturok/CleanCV) | [Guide](./resumes/cleancv/README.md)<br/>[Showcase](./resumes/cleancv/README_SHOWCASE.md) |
| <img src="resumes/chinese-resume-work/previews/01-full.png" width="104" alt="Chinese Work Resume Template"/> | **Chinese Work Resume Template**<br/><sub>One-page Chinese job-application resume template</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/kody1126/Chinese-resume-template-work) | [Guide](./resumes/chinese-resume-work/README.md)<br/>[Showcase](./resumes/chinese-resume-work/README_SHOWCASE.md) |
| <img src="resumes/mcdowell-cv/previews/01-full.png" width="104" alt="McDowell CV Template"/> | **McDowell CV Template**<br/><sub>2.7k+ star iconic CV template modeled after Gayle Laakmann McDowell</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/dnl-blkv/mcdowell-cv) | [Guide](./resumes/mcdowell-cv/README.md)<br/>[Showcase](./resumes/mcdowell-cv/README_SHOWCASE.md) |
| <img src="resumes/chinese-resume-postgraduate/previews/01-full.png" width="104" alt="Chinese Postgraduate Interview Resume"/> | **Chinese Postgraduate Interview Resume**<br/><sub>Single-page Chinese resume tailored for grad-school interviews</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/kody1126/Chinese-resume-template-postgraduate) | [Guide](./resumes/chinese-resume-postgraduate/README.md)<br/>[Showcase](./resumes/chinese-resume-postgraduate/README_SHOWCASE.md) |
| <img src="resumes/latexcv/previews/01-modern.png" width="104" alt="latexcv Multi-Style Collection"/> | **latexcv Multi-Style Collection**<br/><sub>3.3k+ star MIT collection bundling 5 distinct LaTeX CV styles</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/jankapunkt/latexcv) | [Guide](./resumes/latexcv/README.md)<br/>[Showcase](./resumes/latexcv/README_SHOWCASE.md) |

### Academic Posters (7)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="posters/gemini-poster/previews/01-full.png" width="104" alt="Gemini Academic Poster"/> | **Gemini Academic Poster**<br/><sub>Modern A0 conference poster theme with 16+ university palettes</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/anishathalye/gemini) | [Guide](./posters/gemini-poster/README.md)<br/>[Showcase](./posters/gemini-poster/README_SHOWCASE.md) |
| <img src="posters/china3dv-poster/previews/01-full.png" width="104" alt="China3DV Conference Poster"/> | **China3DV Conference Poster**<br/><sub>Clean landscape computer-vision conference poster template</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/yxlao/china3dv-poster-template) | [Guide](./posters/china3dv-poster/README.md)<br/>[Showcase](./posters/china3dv-poster/README_SHOWCASE.md) |
| <img src="posters/lu-tikzposter/previews/01-full.png" width="104" alt="Lund University TikZ Poster"/> | **Lund University TikZ Poster**<br/><sub>A0 landscape & portrait academic poster built on tikzposter</sub> | `pdfLaTeX` | `MIT` | `Extra Pkg` | [Upstream](https://github.com/DavidGillsjo/LU-tikzposter) | [Guide](./posters/lu-tikzposter/README.md)<br/>[Showcase](./posters/lu-tikzposter/README_SHOWCASE.md) |
| <img src="posters/tudoposter/previews/01-full.png" width="104" alt="TU Dortmund A0 Portrait Poster"/> | **TU Dortmund A0 Portrait Poster**<br/><sub>Clean A0 portrait conference poster using beamerposter</sub> | `LuaLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/maxnoe/tudoposter) | [Guide](./posters/tudoposter/README.md)<br/>[Showcase](./posters/tudoposter/README_SHOWCASE.md) |
| <img src="posters/betterposterv2/previews/01-full.png" width="104" alt="Better Poster v2 Scientific Poster Class"/> | **Better Poster v2 Scientific Poster Class**<br/><sub>LPPL-1.3c LaTeX class for Mike Morrison's Better Poster v2 scientific layout</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/M4a1x/betterposterv2) | [Guide](./posters/betterposterv2/README.md)<br/>[Showcase](./posters/betterposterv2/README_SHOWCASE.md) |
| <img src="posters/marrakech-poster/previews/01-full.png" width="104" alt="Marrakech A0 Beamerposter (11 City Palettes)"/> | **Marrakech A0 Beamerposter (11 City Palettes)**<br/><sub>MIT A0 3-column beamerposter with 11 city palettes, TikZ diagrams, and ablation tables</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/asadikine/marrakech-poster) | [Guide](./posters/marrakech-poster/README.md)<br/>[Showcase](./posters/marrakech-poster/README_SHOWCASE.md) |
| <img src="posters/modernposter/previews/01-full.png" width="104" alt="Modernposter 2-Column A0 Poster Class (CTAN)"/> | **Modernposter 2-Column A0 Poster Class (CTAN)**<br/><sub>CC-BY-SA-4.0 minimalist Metropolis-inspired 2-column a0poster class (zero assets)</sub> | `pdfLaTeX` | `CC-BY-SA-4.0` | `Verified` | [Upstream](https://github.com/derlerd/modernposter) | [Guide](./posters/modernposter/README.md)<br/>[Showcase](./posters/modernposter/README_SHOWCASE.md) |

### Notes & Handouts (6)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="notes/elegantnote/previews/01-cover.png" width="104" alt="ElegantNote"/> | **ElegantNote**<br/><sub>Bilingual note-taking template for iPad, Kindle, and eye comfort</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/ElegantLaTeX/ElegantNote) | [Guide](./notes/elegantnote/README.md)<br/>[Showcase](./notes/elegantnote/README_SHOWCASE.md) |
| <img src="notes/songti-morandi-note/previews/01-cover.png" width="104" alt="Songti Morandi Note Template"/> | **Songti Morandi Note Template**<br/><sub>Aesthetic Chinese note template with Songti serif and Morandi palette</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/hongyulyu714-prog/LaTeX-Songti-Morandi-Template) | [Guide](./notes/songti-morandi-note/README.md)<br/>[Showcase](./notes/songti-morandi-note/README_SHOWCASE.md) |
| <img src="notes/traviscj-notes/previews/01-page1.png" width="104" alt="Travis C. Johnson Notes Template"/> | **Travis C. Johnson Notes Template**<br/><sub>Minimalist Unlicense single-file LaTeX notes template</sub> | `pdfLaTeX` | `Unlicense` | `Verified` | [Upstream](https://github.com/traviscj/latex-notes-template) | [Guide](./notes/traviscj-notes/README.md)<br/>[Showcase](./notes/traviscj-notes/README_SHOWCASE.md) |
| <img src="notes/thu-ama-cheatsheet/previews/01-page1.png" width="104" alt="THU AMA Exam Cheatsheet"/> | **THU AMA Exam Cheatsheet**<br/><sub>High-density multi-column Chinese/math exam cheatsheet template</sub> | `XeLaTeX` | `CC-BY-4.0` | `Verified` | [Upstream](https://github.com/duskmoon314/thu-ama-cheatsheet) | [Guide](./notes/thu-ama-cheatsheet/README.md)<br/>[Showcase](./notes/thu-ama-cheatsheet/README_SHOWCASE.md) |
| <img src="notes/loom-notes/previews/01-cover.png" width="104" alt="Loom Woven Active-Recall Study Notes"/> | **Loom Woven Active-Recall Study Notes**<br/><sub>184-star MIT bilingual CJK/EN active-recall notebook class with woven TikZ cover</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/Polaris-Aeterna/loom-notes) | [Guide](./notes/loom-notes/README.md)<br/>[Showcase](./notes/loom-notes/README_SHOWCASE.md) |
| <img src="notes/lecture-notes-class/previews/01-cover.png" width="104" alt="LaTeX Lecture Notes Class (CTAN)"/> | **LaTeX Lecture Notes Class (CTAN)**<br/><sub>112-star MIT CTAN-listed class for course, seminar, and talk lecture notes</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/vhbelvadi/LaTeX-lecture-notes-class) | [Guide](./notes/lecture-notes-class/README.md)<br/>[Showcase](./notes/lecture-notes-class/README_SHOWCASE.md) |

### Homework & Exams (7)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="homework-exams/latex-homework/previews/01-cover.png" width="104" alt="LaTeX Homework Template"/> | **LaTeX Homework Template**<br/><sub>Clean single-file LaTeX template for STEM homework sets</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/jdavis/latex-homework-template) | [Guide](./homework-exams/latex-homework/README.md)<br/>[Showcase](./homework-exams/latex-homework/README_SHOWCASE.md) |
| <img src="homework-exams/exam-zh/previews/01-page1.png" width="104" alt="exam-zh (Chinese Exam Class)"/> | **exam-zh (Chinese Exam Class)**<br/><sub>Standardized Chinese exam paper class modeled on Gaokao layouts</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/xkwxdyy/exam-zh) | [Guide](./homework-exams/exam-zh/README.md)<br/>[Showcase](./homework-exams/exam-zh/README_SHOWCASE.md) |
| <img src="homework-exams/gaokaotex/previews/01-page1.png" width="104" alt="GaokaoTeX (Exams & Answer Sheets)"/> | **GaokaoTeX (Exams & Answer Sheets)**<br/><sub>XeLaTeX suite for A3/A4 exams, A/B answer sheets, and sealing lines</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/SuiYueMengHen/GaokaoTeX) | [Guide](./homework-exams/gaokaotex/README.md)<br/>[Showcase](./homework-exams/gaokaotex/README_SHOWCASE.md) |
| <img src="homework-exams/nsfc-application/previews/01-page1.png" width="104" alt="NSFC Grant Application Template (2026)"/> | **NSFC Grant Application Template (2026)**<br/><sub>1k+ star MIT-licensed NSFC grant proposal body template</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/Ruzim/NSFC-application-template-latex) | [Guide](./homework-exams/nsfc-application/README.md)<br/>[Showcase](./homework-exams/nsfc-application/README_SHOWCASE.md) |
| <img src="homework-exams/sysu-labreport/previews/01-cover.png" width="104" alt="SYSU Physics Lab Report Template"/> | **SYSU Physics Lab Report Template**<br/><sub>Physics lab report template with prelab, data tables, and diagrams</sub> | `XeLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/huanyushi/SYSU-SPA-Labreport-Template) | [Guide](./homework-exams/sysu-labreport/README.md)<br/>[Showcase](./homework-exams/sysu-labreport/README_SHOWCASE.md) |
| <img src="homework-exams/shu-labreport/previews/01-cover.png" width="104" alt="SHU Course Lab Report Template"/> | **SHU Course Lab Report Template**<br/><sub>Compact Chinese course lab report class</sub> | `XeLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/LuminolT/SHU-Lab-Report-Template) | [Guide](./homework-exams/shu-labreport/README.md)<br/>[Showcase](./homework-exams/shu-labreport/README_SHOWCASE.md) |
| <img src="homework-exams/nju-report/previews/01-cover.png" width="104" alt="NJU Course Report Template"/> | **NJU Course Report Template**<br/><sub>Apache-2.0 lightweight Chinese university course report template</sub> | `XeLaTeX` | `Apache-2.0` | `Verified` | [Upstream](https://github.com/Sensente/NJU_LaTex_Template) | [Guide](./homework-exams/nju-report/README.md)<br/>[Showcase](./homework-exams/nju-report/README_SHOWCASE.md) |

### Diagrams & TikZ (7)

| Preview | Template | Engine | License | Status | Source | Docs |
| :---: | --- | :---: | :---: | :---: | :---: | :---: |
| <img src="diagrams/awesome-latex-drawing/previews/01-bayesnet.png" width="104" alt="Awesome LaTeX Drawing (TikZ)"/> | **Awesome LaTeX Drawing (TikZ)**<br/><sub>2k+ star MIT library of TikZ Bayesian nets, tensors, and ML diagrams</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/xinychen/awesome-latex-drawing) | [Guide](./diagrams/awesome-latex-drawing/README.md)<br/>[Showcase](./diagrams/awesome-latex-drawing/README_SHOWCASE.md) |
| <img src="diagrams/plotneuralnet/previews/01-unet.png" width="104" alt="PlotNeuralNet TikZ Architecture Diagrams"/> | **PlotNeuralNet TikZ Architecture Diagrams**<br/><sub>MIT-licensed TikZ toolkit for drawing 3D neural network architectures (6 pure-vector examples)</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/HarisIqbal88/PlotNeuralNet) | [Guide](./diagrams/plotneuralnet/README.md)<br/>[Showcase](./diagrams/plotneuralnet/README_SHOWCASE.md) |
| <img src="diagrams/annotate-equations/previews/01-cover.png" width="104" alt="Annotate Equations TikZ Package & Examples"/> | **Annotate Equations TikZ Package & Examples**<br/><sub>MIT-licensed TikZ package for colorful annotated equations in papers and slides</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/st--/annotate-equations) | [Guide](./diagrams/annotate-equations/README.md)<br/>[Showcase](./diagrams/annotate-equations/README_SHOWCASE.md) |
| <img src="diagrams/tikz-bayesnet/previews/01-reference.png" width="104" alt="TikZ BayesNet & Graphical Models Library"/> | **TikZ BayesNet & Graphical Models Library**<br/><sub>MIT-licensed TikZ library for Bayesian networks, plate notation, and factor graphs</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/jluttine/tikz-bayesnet) | [Guide](./diagrams/tikz-bayesnet/README.md)<br/>[Showcase](./diagrams/tikz-bayesnet/README_SHOWCASE.md) |
| <img src="diagrams/petarv-tikz/previews/01-dgi.png" width="104" alt="PetarV-/TikZ ML, GNN & CS Figure Collection"/> | **PetarV-/TikZ ML, GNN & CS Figure Collection**<br/><sub>1,429-star MIT collection of 65 standalone pure PGF/TikZ figures for ML, GNNs, and CS</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/PetarV-/TikZ) | [Guide](./diagrams/petarv-tikz/README.md)<br/>[Showcase](./diagrams/petarv-tikz/README_SHOWCASE.md) |
| <img src="diagrams/optikz/previews/01-cover.png" width="104" alt="optikz Optical Setup TikZ Package"/> | **optikz Optical Setup TikZ Package**<br/><sub>LPPL-1.3c TikZ package for laser & optics setups (24p manual + 20 examples)</sub> | `pdfLaTeX` | `LPPL-1.3c` | `Verified` | [Upstream](https://github.com/Tatze99/optikz) | [Guide](./diagrams/optikz/README.md)<br/>[Showcase](./diagrams/optikz/README_SHOWCASE.md) |
| <img src="diagrams/circuitikz-examples/previews/01-phaseshiftosc.png" width="104" alt="CircuiTikZ Standalone Circuit Schematics"/> | **CircuiTikZ Standalone Circuit Schematics**<br/><sub>MIT-licensed collection of 8 clean standalone CircuiTikZ schematics</sub> | `pdfLaTeX` | `MIT` | `Verified` | [Upstream](https://github.com/kroux/circuitikz-examples) | [Guide](./diagrams/circuitikz-examples/README.md)<br/>[Showcase](./diagrams/circuitikz-examples/README_SHOWCASE.md) |

### Quick Start

```bash
git clone https://github.com/SuiYueMengHen/latex-templates-hub.git
cd latex-templates-hub

cd slides/arguelles-beamer
latexmk -lualatex demo-arguelles.tex
```

### License & Attribution

Curation, scripts, documentation, the GitHub Pages site, and the original template `books/gaoxian-classical-mechanics` are released under the **[MIT License](./LICENSE)**. Third-party templates remain under their respective upstream licenses, listed in **[`THIRD_PARTY_LICENSES.md`](./THIRD_PARTY_LICENSES.md)**.
