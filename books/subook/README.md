# SuBook 牛津风格宽边注教材与专著文档类 — 使用与编译指南

> **English Title**: SuBook Oxford-Style Margin-Note Textbook & Book Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Changxing Su 开发的精致教材、讲义与专著文档类（ChangxingSu/subook，LPPL-1.3c 协议）。特色包括牛津大学出版社风格圆角章徽（随 Part 自动切换绯红/紫红等主色）、右侧本章导读、宽边注/旁注（sidenote/marginnote/marginfigure）、跨栏 fullpage 环境以及成套彩色定理/定义/备注框。本仓库已移除未引用的 README 截图目录，将双缝干涉矢量图迁至 images/ 并用 mwe 占位图替代其余示例位图，同时为 DejaVu Sans Mono 增加可移植回退。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `subook.tex` |
| **核心类/样式** | `subook.cls` |
| **示例页数** | 29 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Changxing Su · [ChangxingSu/subook](https://github.com/ChangxingSu/subook) (`1b5f5025`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/subook
latexmk -norc -no-shell-escape -xelatex subook.tex
```

### 手动分步编译

```bash
cd books/subook
xelatex subook.tex && biber subook && xelatex subook.tex && xelatex subook.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `Partcolor` | 分部主色 | `按 Part 切换` | 在 subook.tex 中自定义各部主题色（红/蓝/紫/黄/棕） |
| `subook.cls` | 主文档类 | `-` | 已为 DejaVu Sans Mono 添加 \IfFontExistsTF 回退 |
| `fullpage` | 通栏环境 | `-` | 将公式或大图横跨正文栏与边注栏排版 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 启用中文正文时取消 subook.tex 中 \usepackage{ctex} 注释并配置可用 CJK 字体。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [ChangxingSu/subook](https://github.com/ChangxingSu/subook) (`1b5f5025`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 按 LPPL-1.3c 要求记录本地修改：subook.cls 第 76 行增加 DejaVu Sans Mono 缺失回退，章节内示例 PNG 替换为 mwe example-image-a/b/c，f08Young.pdf 迁至 images/。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
