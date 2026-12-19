# Review Response 期刊审稿逐点回复模板 — 使用与编译指南

> **English Title**: Review Response to Reviewers Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Karl-Ludwig Besser 维护的高星期刊审稿回复模板（reviewresponse.cls，基于 scrartcl 与 tcolorbox）。自带致编辑信、编辑与多位审稿人分节、自动编号评论框（revcomment）、修订高亮框（changes）、总结回复框（concludingresponse）以及 biblatex 分条参考文献（\printpartbibliography）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `review_response.tex` |
| **核心类/样式** | `reviewresponse.cls` |
| **示例页数** | 8 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Karl-Ludwig Besser (klb2) · [klb2/review-response-template](https://github.com/klb2/review-response-template) (`c445eedf`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/review-response
latexmk -norc -no-shell-escape -pdf review_response.tex
```

### 手动分步编译

```bash
cd papers/review-response
pdflatex review_response.tex && biber review_response && pdflatex review_response.tex && pdflatex review_response.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `revnumtocomment` | 审稿人编号前缀 | `true` | 控制评论编号显示为 Comment 2.3 等分级格式 |
| `revnumtoheader` | 页眉审稿人提示 | `true` | 长回复文档中在页眉显示当前审稿人 |
| `\journal{...} / \manuscript{...}` | 稿件元数据 | `-` | 设置目标期刊名与稿件编号 |
| `\begin{revcomment} / \begin{revresponse}` | 意见与回复 | `-` | 自动编号审稿意见与作者回复 |
| `\begin{changes}` | 修订对照框 | `-` | 绿色左边框高亮展示论文修改段落 |
| `\printpartbibliography{keys}` | 分条文献 | `-` | 在当前回复后仅打印指定 bibkey |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 保持 reviewresponse.cls 原样不变（遵循 LPPL-1.3c）；所有稿件信息、颜色覆盖与回复内容均写在 review_response.tex 与 cover_letter.tex 中。
- 使用 pdfLaTeX + biber 编译，确保 \printpartbibliography 正常输出。
- 若审稿意见较长，请使用 \begin{revcomment}[breakable] 避免框体溢出页面底部。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [klb2/review-response-template](https://github.com/klb2/review-response-template) (`c445eedf`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若参考文献显示为未解析引用，请先运行 biber review_response 再重跑两次 pdflatex。
- 如需中文回复，可将引擎切换为 LuaLaTeX 或 XeLaTeX 并加载 ctex/fontspec（勿删 reviewresponse.cls 原版权头）。
- cover_letter.tex 由主文件直接引用，请从项目根目录编译 review_response.tex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
