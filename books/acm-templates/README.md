# ACM/ICPC 算法竞赛代码模板书（中文 214 页） — 使用与编译指南

> **English Title**: ACM/ICPC Competitive Programming Algorithm Book (214 pp, Chinese)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向算法竞赛与数据结构课程的中文书籍型 LaTeX 模板（gyshgx868/acm-templates，MIT 协议）。全书共 12 章、214 页，涵盖 STL、搜索、数据结构、图论、动态规划、字符串、数学与计算几何等模块，通过 listings 自动引入独立 .cpp 源文件。本仓库已移除来源不明的 cover.jpg，改绘纯 TikZ 有向图封面。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `book + ctexcap` |
| **示例页数** | 214 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | gyshgx868 · [gyshgx868/acm-templates](https://github.com/gyshgx868/acm-templates) (`5d910fe5`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/acm-templates
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd books/acm-templates
xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `main.tex` | 主控文件 | `-` | 组织 12 个算法章节与目录 |
| `format.tex` | 格式与代码高亮 | `-` | 自定义 listings C++ 配色与页眉页脚 |
| `cover.tex` | 矢量封面 | `-` | 纯 TikZ 有向图封面与版权信息 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 新增算法模块时只需添加 .cpp 与对应 .tex，并在主控文件 \input 引入即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [gyshgx868/acm-templates](https://github.com/gyshgx868/acm-templates) (`5d910fe5`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- ctexcap 在新版 TeX Live 中会产生弃用警告但不影响输出；game_theory 中存在 1 个 lmroman 缺失字符提示。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
