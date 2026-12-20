# 哈根大学 AI 组学术海报模板（A1/A0 无徽标版） — 使用与编译指南

> **English Title**: FernUni Hagen AIG Academic Poster Template (A1/A0, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

源自德国哈根函授大学人工智能研究组开源模板集（aig-hagen/aig-templates 中 AIG_poster 子目录，CC-BY-4.0 协议）。基于 tikzposter 与 FiraSans，内置 argumentation / logic / learning 等多套矢量页眉底纹、Font Awesome 图标标题块、TikZ 论辩框架图及底部二维码。本仓库已移除校徽图片并隐藏空徽标白底标签。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `aigposter.tex` |
| **核心类/样式** | `tikzposter + aigpostersettings.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `CC-BY-4.0` |
| **作者 / 原始地址** | Artificial Intelligence Group, FernUni Hagen · [aig-hagen/aig-templates](https://github.com/aig-hagen/aig-templates) (`ddf19066`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/aig-poster
latexmk -norc -no-shell-escape -pdf aigposter.tex
```

### 手动分步编译

```bash
cd posters/aig-poster
pdflatex aigposter.tex && pdflatex aigposter.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\postermotif` | 页眉底纹 | `argumentation` | 可选 argumentation / logic / beliefchange / learning / inconsistency / none |
| `\posterlogos` | 徽标插槽 | `空` | 默认留空不绘制白底框；可按需传入合作机构徽标 |
| `\posterqr` | 底部二维码 | `URL + 文本` | 自动生成论文或代码仓库二维码 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 可将左侧空白区域扩展为实验结果柱状图或方法流程图，保持 1-2 米可读字号。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `CC-BY-4.0`，原始来源为 [aig-hagen/aig-templates](https://github.com/aig-hagen/aig-templates) (`ddf19066`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 日志中会出现 3 行无害的 TikZ nullfont 提示，不影响海报矢量渲染与导出。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
