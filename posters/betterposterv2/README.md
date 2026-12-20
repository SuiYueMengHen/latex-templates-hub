# Better Poster v2 现代学术海报文档类 — 使用与编译指南

> **English Title**: Better Poster v2 Scientific Poster Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 Mike Morrison #betterposter v2 理念设计的独立 LaTeX 文档类（M4a1x/betterposterv2，LPPL-1.3c 协议）。摒弃老式 GPL 模板限制，提供顶部大号核心结论横幅、灰色/白色卡片分区、双栏图表与代码展示、实验不确定度排版以及底部作者与二维码占位栏，零外部位图依赖，A0 竖版开箱即编。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `poster.tex` |
| **核心类/样式** | `betterposterv2.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | M4a1x · [M4a1x/betterposterv2](https://github.com/M4a1x/betterposterv2) (`4a6d331f`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/betterposterv2
latexmk -norc -no-shell-escape -pdf poster.tex
```

### 手动分步编译

```bash
cd posters/betterposterv2
pdflatex poster.tex && pdflatex poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `betterposterv2.cls` | 核心文档类 | `-` | 定义海报尺寸、网格、配色与横幅宏（请勿直接改名修改） |
| `poster.tex` | 示例入口 | `-` | 完整 A0 竖版学术海报范例，直接替换文字与图片即可 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c：不要修改 betterposterv2.cls，所有内容、颜色覆盖与图片路径均在 poster.tex 中调整。
- 示例中使用 example-image-a/b 与 example-image 占位图，生成正式海报时替换为高分辨率矢量 PDF 或 300dpi PNG。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [M4a1x/betterposterv2](https://github.com/M4a1x/betterposterv2) (`4a6d331f`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如切换为 A0 横版或修改主色，请查阅 betterposterv2.cls 支持的类选项。
- 如含代码块，请保留脆弱环境配置并避免引入 shell-escape 依赖。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
