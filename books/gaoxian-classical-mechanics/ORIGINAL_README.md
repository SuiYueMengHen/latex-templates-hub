# 经典力学（高显）风格 LaTeX 书籍模板

本模板（`gaoxian-cm.cls`）基于 `ctexbook` 制作，严格模仿 **高显《经典力学》（科学出版社，2023）** 的版面几何、字体体系、页眉页码、章节层次、目录格式、浅灰徽章例题框、三线表、框选核心公式、按页编号带圈脚注以及章末习题排版风格。

## 文件说明

- `gaoxian-cm.cls`：核心文档类，包含全部版面、字体、环境与物理公式宏定义。
- `main.tex`：完整示例文档，涵盖扉页、内容简介与 CIP 版权页、前言、目录、绪论、正文章节、图表、三线表、跨页例题框、框选公式、脚注、章末习题与附录。
- `latexmkrc`：已配置为默认使用 `XeLaTeX` 自动多轮编译。

## 编译方式

本模板需使用 **XeLaTeX** 编译（推荐使用 `latexmk`）：

```bash
latexmk
```

或手动运行：

```bash
xelatex main.tex
xelatex main.tex
```

## 文档类选项

在 `\documentclass[...]{gaoxian-cm}` 中可传入以下选项：

| 选项 | 可选值 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `fontset` | `auto` / `mac` / `fandol` | `auto` | 优先使用 macOS 原生 `Songti SC` + `Heiti SC`（含 Light 细黑与 Medium 中黑），其他系统自动回退 TeX Live 内置 `Fandol` 字体 |
| `period` | `dot` / `circle` | `dot` | `dot` 按科学出版社科技书规范将中文句号 `。` 自动排为实心圆点 `.`；`circle` 保留空心句号 `。` |
| `openany` / `openright` | — | `openany` | 默认与原书一致采用 `openany`（章可起于奇/偶页）；如需章仅起于奇数页可指定 `openright` |
| `colorlinks` | `false` / `true` | `false` | 默认纯黑印刷风格（带可点击超链接与书签）；设为 `true` 可显示彩色链接 |

## 常用环境与命令

### 1. 前置页与附录
- 扉页信息：`\bookseries{...}`、`\title{...}`、`\author{...}`、`\authorrole{编著}`、`\bookpublisher{科学出版社}{北\hspace{1em}京}`，调用 `\maketitlepage` 生成。
- 内容简介与版权页：`\begin{bookinfopage} ... \cipblock{CIP内容}{出版信息} \end{bookinfopage}`。
- 前言：`\begin{preface} ... \prefacesignature{作者}{日期} \end{preface}`（罗马页码、首页空白、目录中仅列“前言”无页码）。
- 绪论：`\introchapter[绪论]`（阿拉伯页码从 1 开始，无编号章）。
- 附录：`\startappendix` 后使用 `\chapter{数学附录}`，自动切换为 `附录 A`、`A.1`、`(A.1)`、`图 A.1`、`表 A.1`。

### 2. 例题框（支持自然跨页）
```latex
\begin{example}[一阶泛函导数]
例题正文与推导……
\end{example}
```

### 3. 章末习题
```latex
\begin{exercises}
\exitem 题目描述……
\begin{subex}
  \item 第一小问；
  \item 第二小问。
\end{subex}
\end{exercises}
```

### 4. 三线表与物理数学宏
- 图表标题、图内文字及三线表内容统一采用与正文一致的宋体（`10pt`），表头使用 `\gxth{列名}`（粗宋体），表身启用 `\gxtablefont`（`10pt` 宋体，兼顾中文与公式清晰度）。
- 常用符合 GB/T 3102 规范的物理公式宏：
  - `\dd`（直立 $\mathrm{d}$）、`\ee`（直立 $\mathrm{e}$）、`\ii`（直立 $\mathrm{i}$）、`\TT`（转置 $\mathrm{T}$）、`\var`（直立变分 $\updelta$）、`\upi`（直立 $\uppi$）
  - `\vv{F}`（粗斜体矢量 $\boldsymbol{F}$）、`\dv{f}{t}`、`\pdv{L}{q}`、`\fdv{S}{f}`（泛函导数）
  - `\keyeq{...}`（单行核心公式加细黑框）、`\begin{keyalign}...\end{keyalign}`（多行对齐公式整体加框）
