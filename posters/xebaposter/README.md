# XeBaposter 多语言学术海报类（支持波斯/RTL/XeLaTeX） — 使用与编译指南

> **English Title**: XeBaposter Multilingual Poster Class (XeLaTeX / RTL)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

伊朗学者 Javad Razavian 维护的经典 baposter 海报类 XeLaTeX 移植版（javadr/xebaposter，LPPL-1.3c 协议）。原生支持 XeLaTeX、阿拉伯语/波斯语等从右到左（RTL）排版及中文扩展，三栏高密度布局包含方法流程图、公式、散点曲线、ROC 曲线与参考文献。本仓库已移除校徽图片并脱敏示例邮箱，保留全部科研示例矢量图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en/fa` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `poster.tex` |
| **核心类/样式** | `xebaposter.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Javad Razavian (derived from baposter) · [javadr/xebaposter](https://github.com/javadr/xebaposter) (`dad28a87`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/xebaposter
latexmk -norc -no-shell-escape -xelatex poster.tex
```

### 手动分步编译

```bash
cd posters/xebaposter
xelatex poster.tex && xelatex poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `xebaposter.cls` | 核心海报类 | `-` | 管理栏数、阴影边框、卡片圆角与配色 |
| `columns=3` | 栏数选项 | `3` | 支持灵活跨栏 headerbox 排版 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c 协议，请原样保留 xebaposter.cls 文件名与版权说明。
- 如需中文海报，可引入 xeCJK / ctex 并使用开源 CJK 字体。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [javadr/xebaposter](https://github.com/javadr/xebaposter) (`dad28a87`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 日志含少量无害 nullfont 缺字符提示，实际渲染 PDF 清晰完整。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
