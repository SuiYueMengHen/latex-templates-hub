# 新加坡南洋理工大学 NTU 学位论文模板（无校徽版） — 使用与编译指南

> **English Title**: Nanyang Technological University (NTU Singapore) Thesis Template (Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向新加坡南洋理工大学（NTU）研究生论文规范的 LaTeX 模板（wang-chen/thesis_template_ntu，MIT 协议）。涵盖封面、原创声明、导师声明、署名归属页、中/英文摘要、符号缩略语表、分章附录与参考文献。本仓库已移除校徽、水印、签名与预览图，并将水印节点替换为空 TikZ 节点以保持干净编译。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `mythesis.tex` |
| **核心类/样式** | `Thesis.cls` |
| **示例页数** | 41 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Chen Wang · [wang-chen/thesis_template_ntu](https://github.com/wang-chen/thesis_template_ntu) (`e653c18b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/ntu-sg-thesis
latexmk -norc -no-shell-escape -pdf mythesis.tex
```

### 手动分步编译

```bash
cd thesis/ntu-sg-thesis
pdflatex mythesis.tex && bibtex mythesis && pdflatex mythesis && pdflatex mythesis
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `Thesis.cls` | 论文文档类 | `-` | 定义页眉、封面占位、声明页与章节样式 |
| `Hardbound-cover.tex` | 精装封面 | `-` | 独立的精装外封面示例源文件 |
| `Styles/mydefs.sty` | 常用宏 | `-` | 集中管理数学符号与自定义环境 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 正式提交前可在 Thesis.cls 中恢复经授权的 NTU 校徽图片与背景水印。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [wang-chen/thesis_template_ntu](https://github.com/wang-chen/thesis_template_ntu) (`e653c18b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字；已将原水印 \includegraphics 替换为空 TikZ 节点避免语法报错。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
