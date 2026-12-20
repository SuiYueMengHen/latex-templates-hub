# 奥尔登堡大学物理实验报告文档类（德语/英语示例） — 使用与编译指南

> **English Title**: University of Oldenburg Physics Lab Report Class (DE/EN Sample)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 CTAN 文档类 uol-physics-report（captainsuchard/uol-physics-report，LPPL-1.3c 协议）构建的完整实验报告示例。由官方 .dtx/.ins 安全解包生成文档类，并附带原创 RC 低通滤波实验报告 main.tex，完整展示导师/助教/实验组员封面、自动目录、tcolorbox 公式框、circuitikz 电路图及 siunitx 德语逗号不确定度表格。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `de` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `uol-physics-report.cls` |
| **示例页数** | 4 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Jan Eike Suchard · [captainsuchard/uol-physics-report](https://github.com/captainsuchard/uol-physics-report) (`7f13ae04`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/uol-physics-report
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd notes/uol-physics-report
pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\partner` | 实验组员 | `-` | 四个参数：名、姓、邮箱与学号 |
| `\module` | 课程编号 | `-` | 自动填充封面与页眉课程名称 |
| `\group` | 组号 | `04` | 文档类自动添加前缀 Gruppe  |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- \maketitle 已自动生成目录，无需在正文中重复调用 \tableofcontents。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [captainsuchard/uol-physics-report](https://github.com/captainsuchard/uol-physics-report) (`7f13ae04`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如使用英语撰写，可将文档类选项由 ngerman 改为 english 并调整 siunitx locale。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
