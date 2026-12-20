# 现代化模块食谱书籍模板（recipebook.cls） — 使用与编译指南

> **English Title**: Modern Modular Recipe Book Class (recipebook.cls, MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 itakurah 维护的现代化食谱书籍文档类（itakurah/latex-cookbook，MIT 协议，2025 年更新）。提供全出血顶部菜品图、柔和米色左侧配料栏、编号步骤区、自定义极简目录页与多语言配置文件 recipebook.cfg（支持切换英语/德语/法语/西班牙语等）。仓库内嵌 SIL-OFL 许可的 PublicSans 四字重字体，已将示例菜品照片替换为 mwe 占位图、脱敏示例作者名，并为未捆绑的商业标题字体 TheSeasons 添加开源 TeX Gyre Pagella 优雅回退。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `recipebook.cls` |
| **示例页数** | 9 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | itakurah · [itakurah/latex-cookbook](https://github.com/itakurah/latex-cookbook) (`312afc87`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/recipebook
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd books/recipebook
xelatex main.tex && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `recipebook.cfg` | 全局配置 | `english` | 一键切换语言、书名、作者与 PDF 元数据 |
| `recipes/*.tex` | 模块食谱 | `7 篇` | 每道菜独立文件，通过 \setRecipeMeta 管理 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需使用商业字体 TheSeasons，只需将对应 TTF 文件放入 fonts/ 目录，类文件会自动优先加载。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [itakurah/latex-cookbook](https://github.com/itakurah/latex-cookbook) (`312afc87`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已移除 recipes/*.tex 中 mwe 占位图前的 ./ 前缀，并为缺失的 TheSeasons 添加 \IfFileExists 安全回退。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
