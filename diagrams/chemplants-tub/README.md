# chemplants-tub 化工与热力学工艺流程图包 — 使用与编译指南

> **English Title**: chemplants-tub Chemical & Thermodynamics P&ID Diagrams  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

柏林工业大学（TU Berlin）能源工程团队扩展的 chemplants-tub 纯 TikZ 工艺流程图宏包（berlin-hofmann/chemplants-tub，LPPL-1.3c+ 协议，衍生自 chemplants）。内置压缩机、膨胀机、换热器、储热罐、阀门与管网流向等大量工业组件，本仓库精选收录 4 个已验证代表流程图：卡诺电池（HP+TES+ORC）、PVC 生产、热泵火用分析与区域供热系统。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `carnot-battery-complete.tex` |
| **核心类/样式** | `chemplants-tub.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | TU Berlin / Hofmann Lab (chemplants derivative) · [berlin-hofmann/chemplants-tub](https://github.com/berlin-hofmann/chemplants-tub) (`745329d6`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/chemplants-tub
latexmk -norc -no-shell-escape -pdf carnot-battery-complete.tex
```

### 手动分步编译

```bash
cd diagrams/chemplants-tub
pdflatex carnot-battery-complete.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `carnot-battery-complete.tex` | 卡诺电池系统 | `默认示例` | HP + TES + ORC 耦合完整流程 |
| `example-01-pvc-production.tex` | PVC 化工流程 | `-` | 典型反应与分离单元操作 |
| `example-04-heat-pump-exergy-analysis.tex` | 热泵火用分析 | `-` | 制冷剂与冷热源双回路 |
| `district-heating.tex` | 区域供热管网 | `-` | 集中供热站与管网耦合 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译时需保持 extensions/ 目录与 chemplants-tub.sty 同级。
- 在论文中直接 \input 或 \includegraphics 引入生成的单页矢量 PDF 即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [berlin-hofmann/chemplants-tub](https://github.com/berlin-hofmann/chemplants-tub) (`745329d6`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 注意上游包文件已命名为 chemplants-tub.sty（遵循 LPPL 衍生命名规范）。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
