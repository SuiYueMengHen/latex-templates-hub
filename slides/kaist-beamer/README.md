# 韩国 KAIST 大田风格 Beamer 学术汇报主题（韩英双语，无徽标版） — 使用与编译指南

> **English Title**: KAIST Daejeon Beamer Presentation Theme (Korea, Hangul/EN, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

源自韩国科学技术院（KAIST）开源幻灯片模板（kaist-comet/KAIST-Beamer-Template 中 Daejeon 子主题，MIT 协议）。主题默认 kaistlogo=none，采用利落深海军蓝标题条与浅蓝页眉带，结合 xetexko 完整支持韩文、英文与衬线数学公式混排。本仓库已注释非预装的 Fira/Noto 字体指定以兼容 TeX Live 默认字体。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `ko` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `Daejeon-example.tex` |
| **核心类/样式** | `beamer + beamerthemeDaejeon.sty` |
| **示例页数** | 15 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Changhyun Kwon · [kaist-comet/KAIST-Beamer-Template](https://github.com/kaist-comet/KAIST-Beamer-Template) (`05d33c0c`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/kaist-beamer
latexmk -norc -no-shell-escape -xelatex Daejeon-example.tex
```

### 手动分步编译

```bash
cd slides/kaist-beamer
xelatex Daejeon-example.tex && xelatex Daejeon-example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `kaistlogo` | 徽标选项 | `none` | 默认关闭，不加载任何外部校徽 |
| `\department` | 院系栏 | `-` | 显示在顶栏左侧的院系/课题组名称 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 若本机已安装 Fira Sans 与 Noto Sans KR，可取消导言区字体注释恢复原版无衬线观感。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kaist-comet/KAIST-Beamer-Template](https://github.com/kaist-comet/KAIST-Beamer-Template) (`05d33c0c`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 使用 XeLaTeX + xetexko 编译；无需任何外部脚本或图片目录。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
