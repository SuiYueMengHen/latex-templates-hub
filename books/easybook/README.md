# easybook 中文书籍与学位论文现代文档类（v2025ae） — 使用与编译指南

> **English Title**: easybook Modern Chinese Book & Thesis Class (v2025ae, LPPL-1.3c+)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由瞿毅维护的现代中文书籍、教材与学位论文文档类（texno3/easybook，v2025ae，LPPL-1.3c+ 协议）。基于 ctexbook 构建，通过统一 \ctexset 键值接口按需配置字体、超链接、页眉页脚、定理（thmt/keytheorems）、参考文献（biblatex-gb7714）、边注与附录；另附兼容 elegantbook 样式的 eb-elegantbook.sty。本仓库已从 .ins/.dtx 解包生成 easybook.cls 并省略非 ASCII 旧版兼容目录。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `easybook.tex` |
| **核心类/样式** | `easybook.cls (from .dtx)` |
| **示例页数** | 42 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | Qu Yi · [texno3/easybook](https://github.com/texno3/easybook) (`3783d0ca`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/easybook
latexmk -norc -no-shell-escape -xelatex easybook.tex
```

### 手动分步编译

```bash
cd books/easybook
xelatex easybook.tex && biber easybook && xelatex easybook.tex && xelatex easybook.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `easybook.cls` | 主文档类 | `v2025ae` | 已从 easybook.dtx 解包就位 |
| `eb-elegantbook/` | 扩展样式 | `-` | 可选兼容 elegantbook 视觉风格的宏包 |
| `cnltx-doc/` | 手册依赖 | `-` | 编译 easybook.tex 42 页手册时需加入 TEXINPUTS |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编写新书时直接使用 \documentclass[fontset=fandol]{easybook}，无需加载 cnltx-doc 目录。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [texno3/easybook](https://github.com/texno3/easybook) (`3783d0ca`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 编译 42 页手册时请设置 TEXINPUTS=.:./cnltx-doc: 与 BIBINPUTS=./cnltx-doc:。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
