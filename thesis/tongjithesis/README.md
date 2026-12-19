# TongjiThesis 同济大学学位论文模板 — 使用与编译指南

> **English Title**: TongjiThesis (Tongji Univ.)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 TJ-CSCCG 维护的同济学位论文模板，涵盖本科/硕士/博士论文、开题报告、中期检查、书脊与英文版。本仓库已适配 gb7714-2015 与 fontset=fandol。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `style/tongjithesis.cls` |
| **示例页数** | 54 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | TJ-CSCCG · [TJ-CSCCG/TongjiThesis](https://github.com/TJ-CSCCG/TongjiThesis) (`3ddd1b07`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/tongjithesis
TEXINPUTS="style//:" xelatex main.tex
```

### 手动分步编译

```bash
cd thesis/tongjithesis
TEXINPUTS="style//:" xelatex main.tex && biber main && TEXINPUTS="style//:" xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `degree` | bachelor/master/doctor | `bachelor` | 学位类别 |
| `fontset` | auto / fandol / mac | `fandol` | 字体选项 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 类文件位于 style/ 下，手动编译时添加 TEXINPUTS="style//:"。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [TJ-CSCCG/TongjiThesis](https://github.com/TJ-CSCCG/TongjiThesis) (`3ddd1b07`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- TeX Live 2025 无 gb7714-2025，请保持 gb7714-2015 或升级发行版。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
