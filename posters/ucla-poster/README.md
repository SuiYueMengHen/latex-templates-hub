# 加州大学洛杉矶分校 UCLA 晴空蓝白卡片学术海报（无校徽版） — 使用与编译指南

> **English Title**: UCLA Sky-Blue White-Card beamerposter Theme (Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向加州大学洛杉矶分校（UCLA）的简洁独立 beamerposter 学术海报主题（wusunlab/beamerposter-ucla，MIT 协议，非常见 I6pd2 换皮分支）。采用标志性 UCLA 蓝页眉/页脚、明黄分隔细线、淡蓝浅底与高对比纯白内容卡，层次通透清爽。本仓库已移除 logo-ucla-white.pdf 校徽并替换为轻量占位框，仅 5 个纯源码文件（9.2 KB）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `beamerposter + beamerthemeucla.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Wu Sun · [wusunlab/beamerposter-ucla](https://github.com/wusunlab/beamerposter-ucla) (`1791fd32`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/ucla-poster
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd posters/ucla-poster
pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `beamercolorthemeucla.sty` | 配色定义 | `-` | 集中管理 uclaBlue / uclaGold / uclaLightestBlue2 |
| `beamerthemeucla.sty` | 布局样式 | `-` | 配置页眉徽标占位、区块圆角与页脚 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 按会议要求调整 \usepackage[size=a0,orientation=landscape,scale=1.4]{beamerposter} 参数即可切换尺寸与字号。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [wusunlab/beamerposter-ucla](https://github.com/wusunlab/beamerposter-ucla) (`1791fd32`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
