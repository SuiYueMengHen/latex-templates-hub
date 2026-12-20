# LaTeXReviewReplyTemplate 审稿逐点回复信模板（极简） — 使用与编译指南

> **English Title**: LaTeXReviewReplyTemplate Point-by-Point Reviewer Response Letter  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由荷兰学者 G.J.J. van den Burg 维护的轻量审稿意见逐点回复信模板（GjjvdBurg/LaTeXReviewReplyTemplate，MIT 协议）。与库内 papers/review-response 风格显著不同：以单文件 reply_letter.tex 实现简洁紧凑的 E.1 / 1.1 编号、浅灰底回复条（\reply）与醒目红色待办条（\todo），方便合著者在提交前一眼定位尚未回复的意见。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `reply_letter.tex` |
| **核心类/样式** | `article` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | G.J.J. van den Burg · [GjjvdBurg/LaTeXReviewReplyTemplate](https://github.com/GjjvdBurg/LaTeXReviewReplyTemplate) (`13a39557`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/review-reply
latexmk -norc -no-shell-escape -pdf reply_letter.tex
```

### 手动分步编译

```bash
cd papers/review-reply
pdflatex reply_letter.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\point` | 审稿意见 | `-` | 自动生成 E.1 / 1.1 层级编号与交叉引用标签 |
| `\reply` | 灰色回复条 | `-` | 排版作者正式逐点回复内容 |
| `\todo` | 红色待办条 | `-` | 高亮标记尚待补充或润色的回复项 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 将 \point 与论文修订版行号结合，便于审稿人快速核验修改。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [GjjvdBurg/LaTeXReviewReplyTemplate](https://github.com/GjjvdBurg/LaTeXReviewReplyTemplate) (`13a39557`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
