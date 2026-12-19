# CleanCV 极简模块化现代学术 CV — 使用与编译指南

> **English Title**: CleanCV  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

MIT 协议模块化英文简历/CV 模板，内置出版物（等贡献/通讯标记）、报告与授课经历，示例采用爱因斯坦档案排版，极具品位。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `cleancv.sty` |
| **示例页数** | 3 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Gilad Turok · [giladturok/CleanCV](https://github.com/giladturok/CleanCV) (`35ace229`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/cleancv
latexmk -pdf main.tex
```

### 手动分步编译

```bash
cd resumes/cleancv
pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `cleancv.sty` | 样式文件 | `默认` | 配色与间距微调 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 pdfLaTeX 编译 main.tex，内容可直接分模块增删。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [giladturok/CleanCV](https://github.com/giladturok/CleanCV) (`35ace229`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 无特殊依赖，约 4 秒完成编译。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
