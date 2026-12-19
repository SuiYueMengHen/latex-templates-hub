# ElegantBook 优雅书籍模板 — 使用与编译指南

> **English Title**: ElegantBook  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 ElegantLaTeX 团队维护的经典书籍模板，内置五套配色主题（green/cyan/blue/gray/black）、fancy/simple 两种定理框模式、封面定制与中英文双模式。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `elegantbook-cn.tex` |
| **核心类/样式** | `elegantbook.cls` |
| **示例页数** | 29 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | ElegantLaTeX · [ElegantLaTeX/ElegantBook](https://github.com/ElegantLaTeX/ElegantBook) (`8b90c11e`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/elegantbook
latexmk -xelatex elegantbook-cn.tex
```

### 手动分步编译

```bash
cd books/elegantbook
xelatex elegantbook-cn.tex && biber elegantbook-cn && xelatex elegantbook-cn.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `lang` | cn / en | `en` | 语言与标点引导词 |
| `color` | green/cyan/blue/gray/black | `green` | 主题配色 |
| `mode` | fancy / simple | `fancy` | 彩框或简洁定理样式 |
| `device` | normal / pad | `normal` | 纸张或平板比例 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 中文版使用 XeLaTeX 编译 elegantbook-cn.tex。
- 定理环境语法为 \begin{theorem}{标题}{标签}，标签作为第二参数传入。
- 遵守 LPPL-1.3c，若修改 elegantbook.cls 后再分发需重命名。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [ElegantLaTeX/ElegantBook](https://github.com/ElegantLaTeX/ElegantBook) (`8b90c11e`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 引用显示问号：执行 biber elegantbook-cn 后再编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
