# Modernposter Metropolis 风格双栏 A0 海报类 — 使用与编译指南

> **English Title**: Modernposter 2-Column A0 Poster Class (CTAN)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

收录于 CTAN 的轻量极简 A0 竖版学术海报文档类（derlerd/modernposter v1.03.1，CC-BY-SA-4.0 协议）。灵感来自经典 Metropolis Beamer 主题，采用深岩灰顶栏与琥珀橙强调色，提供 \posterbox 与 \doubleposterbox 卡片布局，源码仅约 22 KB 且零图片零校徽依赖。再分发修改版需遵守 CC-BY-SA-4.0 署名与相同方式共享条款。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `demo.tex` |
| **核心类/样式** | `modernposter.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `CC-BY-SA-4.0` |
| **作者 / 原始地址** | David Derler · [derlerd/modernposter](https://github.com/derlerd/modernposter) (`ed15e511`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/modernposter
latexmk -norc -no-shell-escape -pdf demo.tex
```

### 手动分步编译

```bash
cd posters/modernposter
pdflatex demo.tex && pdflatex demo.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\posterbox{title}{body}` | 单栏卡片 | `-` | 在当前列生成带深色标题栏的卡片 |
| `\doubleposterbox{title}{body}` | 跨栏卡片 | `-` | 生成横跨双栏的宽幅内容框 |
| `\highlight{text}` | 强调色 | `-` | 使用琥珀橙强调关键词 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 本模板采用 CC-BY-SA-4.0 协议，衍生修改并公开再分发时请保留署名并继续以 CC-BY-SA-4.0 开源。
- 如需修改联系邮箱，请直接编辑 demo.tex 中的占位符 firstname.lastname@domain.com。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `CC-BY-SA-4.0`，原始来源为 [derlerd/modernposter](https://github.com/derlerd/modernposter) (`ed15e511`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 生成页面尺寸略宽于标准 ISO A0（约 2466x3373 pt），送印前可在打印对话框选择“适应纸张尺寸”或微调 geometry。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
