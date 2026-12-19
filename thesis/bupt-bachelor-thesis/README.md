# BUPTBachelorThesis 北京邮电大学本科论文模板 — 使用与编译指南

> **English Title**: BUPT Bachelor Thesis Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

完整支持北京邮电大学本科毕业设计封面、任务书、成绩评定表、中英摘要、正文与致谢，XeLaTeX 3.4 秒极速编译。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `BUPTthesisbachelor.sty` |
| **示例页数** | 36 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | sheng-qiang · [sheng-qiang/BUPTBachelorThesis](https://github.com/sheng-qiang/BUPTBachelorThesis) (`1b707b92`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/bupt-bachelor-thesis
latexmk -xelatex main.tex
```

### 手动分步编译

```bash
cd thesis/bupt-bachelor-thesis
xelatex main.tex && bibtex main && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `main.cfg / abstract.cfg` | 配置文件 | `-` | 集中维护论文元数据 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 元数据改 main.cfg，使用 XeLaTeX 编译 main.tex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [sheng-qiang/BUPTBachelorThesis](https://github.com/sheng-qiang/BUPTBachelorThesis) (`1b707b92`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 核对学校最新年份的封面表格字段即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
