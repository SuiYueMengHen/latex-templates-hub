# Journal of Philosophy 人文哲学期刊论文类 — 使用与编译指南

> **English Title**: Journal of Philosophy Article Class (CTAN / VTeX)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 VTeX 维护并收录于 CTAN 的哲学与人文学科期刊文档类（vtex-soft/texsupport.jphilart，LPPL-1.3c 协议）。使用优雅的 NewBaskerville/Baskerville 衬线字体、经典首字下沉（lettrine）、精致脚注与罗马数字节标题，零外部图片零徽标，pdfLaTeX 极速编译。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sample.tex` |
| **核心类/样式** | `jphilart.cls` |
| **示例页数** | 4 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | VTeX Lithuania · [vtex-soft/texsupport.jphilart](https://github.com/vtex-soft/texsupport.jphilart) (`899de02e`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/jphilart
latexmk -norc -no-shell-escape -pdf sample.tex
```

### 手动分步编译

```bash
cd papers/jphilart
pdflatex sample.tex && bibtex sample && pdflatex sample.tex && pdflatex sample.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `jphilart.cls` | 核心期刊类 | `-` | 内置 amsmath、lettrine、baskerville 等配置 |
| `jphil.bst` | 哲学文献样式 | `-` | 配合 bibtex 生成人文规范引用 |
| `template.tex` | 精简起步文件 | `-` | 快速创建新论文草稿 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c 协议，请原样保留 jphilart.cls 与 jphil.bst 文件名。
- 示例仅产生 2 条无害 Overfull hbox，不影响正文印刷与阅读。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [vtex-soft/texsupport.jphilart](https://github.com/vtex-soft/texsupport.jphilart) (`899de02e`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 无需额外安装商业字体，TeX Live 2025 自带回退字体可自动完成排印。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
