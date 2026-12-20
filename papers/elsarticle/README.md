# Elsevier 爱思唯尔期刊投稿官方文档类（elsarticle） — 使用与编译指南

> **English Title**: Elsevier Official Journal Submission Class (elsarticle, LPPL-1.3c)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 STM Document Engineering 为爱思唯尔（Elsevier）官方维护的期刊投稿文档类（STM-Document-Engineering/elsarticle，LPPL-1.3c 协议）。完整保留官方 elsarticle.cls、elsarticle.dtx/ins 及 num/harv/num-names 三套参考文献样式与全部官方模板文件未作修改；另增独立示例 elsarticle-demo.tex 直观展示 5p 双栏期刊排版（摘要、关键词、公式、booktabs 三线表、mwe 占位图、附录与脚注）。与 Springer Nature 模板共同补齐国际两大出版集团官方投稿矩阵。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `elsarticle-demo.tex` |
| **核心类/样式** | `elsarticle.cls + 3 .bst styles` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Elsevier / STM Document Engineering · [STM-Document-Engineering/elsarticle](https://github.com/STM-Document-Engineering/elsarticle) (`04aee43a`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/elsarticle
latexmk -norc -no-shell-escape -pdf elsarticle-demo.tex
```

### 手动分步编译

```bash
cd papers/elsarticle
pdflatex elsarticle-demo.tex && pdflatex elsarticle-demo.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `preprint,12pt` | 审稿模式 | `默认` | 单栏宽行距审稿排版 |
| `final,3p,twocolumn` | 3p 双栏 | `-` | 紧凑双栏期刊排版 |
| `final,5p,times,twocolumn` | 5p 双栏 | `示例` | 大版心 Times 字体期刊终稿样式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正式投稿时可从 elsarticle-template-num.tex 或 harv.tex 起步，并按目标期刊指南开启 graphicalabstract 与 highlights。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [STM-Document-Engineering/elsarticle](https://github.com/STM-Document-Engineering/elsarticle) (`04aee43a`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 为遵循 LPPL-1.3c，官方模板均原样保留；展示预览使用独立的 elsarticle-demo.tex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
