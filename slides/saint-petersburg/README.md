# 圣彼得堡大学极简深红 Beamer 主题（非官方） — 使用与编译指南

> **English Title**: Saint Petersburg Minimalist Crimson Beamer Theme  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

圣彼得堡国立大学风格极简学术 Beamer 主题（igankevich/SaintPetersburg，LPPL-1.3c+ 协议）。采用暖白底色与深红主色克制搭配，原生支持 16:9 宽屏、poster 海报模式与 nologo 无徽标选项，兼容英语与俄语（polyglossia/babel），演示三维 ARMA 海洋波模型与 8 张纯矢量 EPS QQ 验证图。本仓库已由 .dtx/.ins 安全解包生成 .sty 且未捆绑任何校徽文件。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en/ru` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `beamerthemeSaintPetersburg.sty` |
| **示例页数** | 16 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | Ivan Gankevich · [igankevich/SaintPetersburg](https://github.com/igankevich/SaintPetersburg) (`262780e9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/saint-petersburg
latexmk -norc -no-shell-escape -xelatex example.tex
```

### 手动分步编译

```bash
cd slides/saint-petersburg
xelatex example.tex && xelatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `nologo` | 隐藏背景徽标 | `默认无图` | 无校徽文件时保持干净纯色背景 |
| `poster` | 海报排版模式 | `false` | 配合 beamerposter 输出宽幅学术海报 |
| `aspectratio=169` | 宽屏比例 | `16:9` | 标准会议投影与屏幕演示比例 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 XeLaTeX 可无 shell-escape 直接渲染 figures/*.eps 矢量插图。
- 如需切换为俄语演讲稿，在导言区将 polyglossia 语言设置为 russian 并确保已安装西里尔字体。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [igankevich/SaintPetersburg](https://github.com/igankevich/SaintPetersburg) (`262780e9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 三个 .sty 文件由上游 .dtx/.ins 通过 pdftex -no-shell-escape 解包生成，保留全部 LPPL-1.3c+ 版权头。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
