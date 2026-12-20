# LaTeX Lecture Notes 学术课程/研讨/报告讲义类 — 使用与编译指南

> **English Title**: LaTeX Lecture Notes Class (CTAN)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 V.H. Belvadi 维护并收录于 CTAN 的经典讲义文档类（lecturenotes.cls v3，MIT 协议，112 星）。原生支持 course（课程）、seminar（研讨班）、talk（学术报告）三种版式，内置优雅的旁注讲次时间戳、三线表与多语言支持，零校徽零外部图片依赖。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `sample/lecturenotes-sample.tex` |
| **核心类/样式** | `lecturenotes.cls` |
| **示例页数** | 5 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | V.H. Belvadi · [vhbelvadi/LaTeX-lecture-notes-class](https://github.com/vhbelvadi/LaTeX-lecture-notes-class) (`790d027b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/lecture-notes-class/sample
TEXINPUTS=.:..: latexmk -norc -no-shell-escape -xelatex lecturenotes-sample.tex
```

### 手动分步编译

```bash
cd notes/lecture-notes-class/sample
TEXINPUTS=.:..: xelatex lecturenotes-sample.tex && TEXINPUTS=.:..: xelatex lecturenotes-sample.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `course / seminar / talk` | 文档模式 | `course` | 控制目录、讲次编号与单双栏布局 |
| `\spemail / \email` | 邮箱占位 | `-` | 主讲人与记录人联系邮箱（示例为占位符） |
| `lecturenotes.cls` | 核心类 | `-` | 位于仓库根目录，从 sample/ 编译时加 TEXINPUTS=.:..: |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 因 lecturenotes.cls 位于上级目录，在 sample/ 编译时请携带 TEXINPUTS=.:..:（或将 .cls 复制到同目录）。
- v3 默认依赖 unicode-math，请务必使用 XeLaTeX 或 LuaLaTeX 编译。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [vhbelvadi/LaTeX-lecture-notes-class](https://github.com/vhbelvadi/LaTeX-lecture-notes-class) (`790d027b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 日志中存在少量 mathtools/unicode-math 加载顺序提示与 2 处 1–4pt 轻微 hbox 提示，无缺字与错误。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
