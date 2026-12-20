# 欧盟 Horizon MSCA 博士后基金申请书模板 — 使用与编译指南

> **English Title**: EU Horizon MSCA Postdoctoral Fellowship Template  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向申请欧盟地平线计划玛丽居里博士后基金（HORIZON-MSCA-2025/2026-PF-01）的极简 LaTeX 申请书模板（dglez91/MSCA-LaTex-template，CC0-1.0 协议）。严格对齐官方 Part B-1 结构（1. Excellence、2. Impact、3. Implementation）及页眉/页码规范，与美式 NIH R01 及英国 EPSRC 共同补齐欧美主流科研基金版图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `msca-pf.cls` |
| **示例页数** | 4 页 |
| **开源协议** | `CC0-1.0` |
| **作者 / 原始地址** | dglez91 · [dglez91/MSCA-LaTex-template](https://github.com/dglez91/MSCA-LaTex-template) (`5bde6bcd`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/msca-grant
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd homework-exams/msca-grant
pdflatex example.tex && pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `msca-pf.cls` | 基金文档类 | `-` | 配置 EU 申报页眉、页码与紧凑标题 |
| `example.tex` | 正文骨架 | `-` | 含 Excellence / Impact / Implementation 全节 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 申报前请对照当年最新 EU Funding & Tenders 官方指南核对 Part B-1 页数上限（通常 10 页）。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `CC0-1.0`，原始来源为 [dglez91/MSCA-LaTex-template](https://github.com/dglez91/MSCA-LaTex-template) (`5bde6bcd`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，直接输出标准欧盟基金排版 PDF。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
