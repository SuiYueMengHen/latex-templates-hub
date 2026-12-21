# Chitshit 7 栏横版彩色语义高密度考前速查卡（2025） — 使用与编译指南

> **English Title**: Chitshit 7-Column Landscape Semantic Exam Cheatsheet (MIT, 2025)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Puyan 于 2025 年发布的超高信息密度考前速查卡模板（Purestone/chitshit，MIT 协议，零图片纯文本）。采用 A4 横版 7 栏、5pt 紧凑排版与极窄页边距，通过荧光黄主题横幅（\hlhighlight）及蓝/青/紫/绿四色语义命令（\sectitle、\concept、\procname、\category）实现极速视觉检索。附带自述用法卡与两份计算机课程示例。已为未安装的 Verdana 字体添加 \IfFontExistsTF -> texgyreheros 开源回退。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `meta_cheatsheet.tex` |
| **核心类/样式** | `article + multicol (7 cols)` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Puyan · [Purestone/chitshit](https://github.com/Purestone/chitshit) (`2b6b1867`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/chitshit
latexmk -norc -no-shell-escape -xelatex meta_cheatsheet.tex
```

### 手动分步编译

```bash
cd notes/chitshit
xelatex meta_cheatsheet.tex && xelatex meta_cheatsheet.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `multicols{7}` | 栏数配置 | `7 栏` | 可自由调整为 6/8/9 栏 |
| `\fontsize{5pt}{5pt}` | 字号密度 | `5pt` | 可调至 4.5pt 以容纳更多条目 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 另有 COMP5310_cheatsheet.tex 与 INFO6007_cheatsheet.tex 两份完整实战范例可参考。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [Purestone/chitshit](https://github.com/Purestone/chitshit) (`2b6b1867`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已将 meta_cheatsheet.tex 与 INFO6007_cheatsheet.tex 中的 Verdana 包裹 \IfFontExistsTF 安全回退。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
