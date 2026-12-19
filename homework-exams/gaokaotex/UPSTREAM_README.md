# GaokaoTeX

GaokaoTeX 是一套基于 XeLaTeX 的中文试卷与答题卡模板，面向学校统考、模拟考试和标准化制卷场景。项目同时提供 A3/A4 试卷、A3/A4 答题卡以及 A/B 卷选择题填涂方式。

## 主要特性

- 使用 XeLaTeX 编译，支持中文、数学公式和自定义字体。
- A3 横向双栏与 A4 纵向单栏版式。
- A3 内容严格先排满左栏，再流入右栏，不自动平衡栏高。
- 密封线、装订边、保密标识、页眉页码和考生信息区。
- 单项选择题、多项选择题、填空题和解答题语义化环境。
- 可自定义大题标题、题数、分值、答题说明和题后留白。
- 答题卡包含条形码区、缺考标记、定位点、选择题填涂区和主观题答题框。
- A/B 卷使用不同的选项排列方向，填涂单元采用左右中括号式矩形区域。

## 文件结构

| 文件 | 用途 |
| --- | --- |
| `gaokaoexam.cls` | 核心文档类与排版命令 |
| `exam-a3.tex` | A3 横向双栏试卷 |
| `exam-a4.tex` | A4 纵向单栏试卷 |
| `answer-a3.tex` / `answer-a3-b.tex` | A3 A/B 卷答题卡 |
| `answer-a4.tex` / `answer-a4-b.tex` | A4 A/B 卷答题卡 |
| `exam-content.tex` | A4 试卷共享示例内容 |
| `answer-a3-content.tex` | A3 答题卡共享内容 |
| `answer-a4-content.tex` | A4 答题卡共享内容 |
| `Makefile` / `latexmkrc` | 批量编译配置 |

## 环境要求

建议安装 TeX Live 2024 或更高版本，并确保可用：

- XeLaTeX
- latexmk
- Make（可选）

模板默认使用 TeX Live 附带的 Fandol 字体，无需依赖特定操作系统字体。

## 编译

编译全部示例：

```bash
make
```

生成的 PDF 位于 `build/` 目录。单独编译某个入口：

```bash
latexmk -xelatex -outdir=build exam-a3.tex
latexmk -xelatex -outdir=build answer-a3-b.tex
```

清理编译文件：

```bash
make clean
```

## 快速使用

在入口文件中设置考试信息、保密标识和卷别：

```tex
\GKsetmeta{示例中学}{2026}{高三年级统一模拟考试}{数学}{120分钟}{150分}
\GKsetpaperlabels{绝密\,$\bigstar$\,启用前}{试卷类型：A}
```

定义各类题目：

```tex
\begin{singlechoice}{8}{40}
  \question[5]{题干}
  \choices{选项A}{选项B}{选项C}{选项D}
\end{singlechoice}

\begin{multiplechoice}{3}{18}
  \question[6]{多选题题干}
  \choices{选项A}{选项B}{选项C}{选项D}
\end{multiplechoice}

\begin{fillin}{3}{15}
  \question[5]{答案：\blank[30mm]}
\end{fillin}

\begin{shortanswer}{2}{30}
  \bigquestion[15][40mm]{解答题题干}
  \bigquestion[15][55mm]{下一道解答题}
\end{shortanswer}
```

答题卡常用命令：

```tex
\GKsetanswerversion{A}              % A 卷：每题 A--D 横向排列
\GKchoicegrid{1}{20}                % 选择题 1--20
\GKanswerbox{21}{填空题}[42mm] % 第三个参数控制高度
```

A 卷的 A--D 选项横向排列，题号按 `1--4`、`5--8` 依次分列。B 卷的 A--D 选项纵向排列，每行排列三组，每组四题。

## A3 双栏规则

A3 入口应将卷首、考生信息、注意事项和全部题目置于同一个 `GKcolumns` 环境内：

```tex
\begin{GKcolumns}
  \GKtitle
  % 试卷或答题卡内容
\end{GKcolumns}
```

该环境使用非平衡双栏，内容从左栏顶部开始，排满左栏后才进入右栏。

## 打印与合规说明

本项目是面向学校考试和模拟考试的通用排版模板，不是任何教育考试机构发布的官方卡样。用于机读、扫描或正式考试前，请根据当地设备的定位点、条码、纸张、印刷和识别参数进行实际测试。

打印时请选择“实际大小”或 `100%`，不要使用“适合页面”缩放。

## License

本项目使用 [MIT License](LICENSE)。
