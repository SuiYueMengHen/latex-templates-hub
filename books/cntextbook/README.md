# cntextbook 中文理工教材模板 — 使用与编译指南

> **English Title**: cntextbook  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

轻量级中文高校教材/讲义模板（cntextbook.cls），支持 B5/A4 版心切换、TikZ 矢量封面、按章编号的定理与证明环境、以及清晰简洁的参考文献列表。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `cntextbook.cls` |
| **示例页数** | 13 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | SuiYueMengHen · [SuiYueMengHen/cntextbook](https://github.com/SuiYueMengHen/cntextbook) (`2662b44c`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/cntextbook
latexmk -xelatex main.tex
```

### 手动分步编译

```bash
cd books/cntextbook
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
| `paper` | b5 / a4 | `b5` | 纸张规格 |
| `fontset` | auto / mac / fandol | `auto` | 中文字体方案 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 必须使用 XeLaTeX 编译。
- 章节正文保持简洁结构，数学定理优先复用类文件已定义的环境。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [SuiYueMengHen/cntextbook](https://github.com/SuiYueMengHen/cntextbook) (`2662b44c`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 封面几何元素偏移：运行两遍 xelatex 以确保 TikZ remember picture 定位完成。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
