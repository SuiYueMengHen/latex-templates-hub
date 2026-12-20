# 巴西圣保罗大学 CCSL-IME 多栏学术海报模板 — 使用与编译指南

> **English Title**: USP IME/CCSL Multi-Column Academic Poster (Brazil)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

来自巴西圣保罗大学数学与统计研究所自由软件能力中心（CCSL-IME/USP）的多栏海报模板（ccsl-usp/modelo-latex，代码 MIT / 示例文本 CC-BY-4.0 / 辅助样式 LPPL-1.3c）。采用醒目的深青绿+暖金色标题与等高四栏网格（\posterbox），支持葡语与英语双语及非对称参考文献/三线表布局。本仓库已排除 logos/ 校徽目录并提取全部最小编译依赖（含 beamer-ime.*）。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en/pt` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `poster.tex` |
| **核心类/样式** | `imelooks.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | CCSL-IME/USP · [ccsl-usp/modelo-latex](https://github.com/ccsl-usp/modelo-latex) (`cb57593d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/usp-poster
latexmk -norc -no-shell-escape -xelatex poster.tex
```

### 手动分步编译

```bash
cd posters/usp-poster
xelatex poster.tex && biber poster && xelatex poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `poster.tex` | 内容入口 | `-` | 直接配置栏数、跨列 span 与配色主题 |
| `imelooks.sty / imegoodies.sty` | 视觉样式 | `-` | 管理卡片配色、边距与字体风格 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守混合协议：代码部分为 MIT，示例文本为 CC-BY-4.0，evenragged/lstpseudocode 为 LPPL-1.3c。
- 如需插入机构徽标，自行放入 figures/ 后取消相关占位框注释。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [ccsl-usp/modelo-latex](https://github.com/ccsl-usp/modelo-latex) (`cb57593d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，使用 biber 处理参考文献。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
