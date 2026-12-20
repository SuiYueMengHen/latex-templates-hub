# NIH R01 医学基金申报书模板 — 使用与编译指南

> **English Title**: NIH R01 Research Grant Proposal Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向生命科学与生物医学研究者的 NIH R01 基金申报书模板（Noble-Lab/nih-latex，MIT 协议）。严格对齐 PA-20-185 格式规范（0.5 英寸页边距、Helvetica 无衬线字体、紧凑标题），内置从封面截止日期、PHS Assignment Request、Project Summary/Narrative、Specific Aims 到 Research Strategy（Significance/Innovation/Approach）与预算说明的完整章节骨架及可一键关闭的官方填报提示宏 \instructions。已排除上游 makefile 与预编译 PDF。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `nih-r01.tex` |
| **核心类/样式** | `article (single-file)` |
| **示例页数** | 12 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | William Stafford Noble Lab · [Noble-Lab/nih-latex](https://github.com/Noble-Lab/nih-latex) (`590bf5f1`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/nih-r01-grant
latexmk -norc -no-shell-escape -pdf nih-r01.tex
```

### 手动分步编译

```bash
cd homework-exams/nih-r01-grant
pdflatex nih-r01.tex && pdflatex nih-r01.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\instructions{text}` | 官方填报提示 | `开启` | 终稿提交前取消注释空定义即可一键隐藏 |
| `\fixme{text}` | 红字待修标记 | `开启` | 草稿审校阶段用于高亮未完段落 |
| `\myparagraph{title}` | 紧凑段首标题 | `-` | 在不浪费页数的前提下突出关键卖点 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 提交前务必对照最新年度 NIH 申报指南核对页数上限与字体要求（PA-20-185 为历史参考号）。
- 提交终稿前取消导言区 \renewcommand{\instructions}[1]{} 的注释以隐藏全部提示文字。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Noble-Lab/nih-latex](https://github.com/Noble-Lab/nih-latex) (`590bf5f1`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如需添加参考文献，请在文末取消 natbib \bibliography 相关行注释并配合 bibtex 编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
