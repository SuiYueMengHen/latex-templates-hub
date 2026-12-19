# latexcv 五合一高星简历集合 — 使用与编译指南

> **English Title**: latexcv Multi-Style Collection  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

MIT 协议大型简历集合仓库，在同一项目中提供 modern、classic、minimalistic、infographics 与 infographics2 五套风格鲜明的 CV 模板。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `modern/main.tex` |
| **核心类/样式** | `5 个独立子目录` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Jan Küster (jankapunkt) · [jankapunkt/latexcv](https://github.com/jankapunkt/latexcv) (`c4284b2a`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/latexcv/modern
latexmk -pdf main.tex
```

### 手动分步编译

```bash
cd resumes/latexcv/modern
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
| `modern/ classic/ minimalistic/ infographics/` | 风格目录 | `modern` | 进入对应子目录编译 main.tex |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 根据岗位偏好进入对应子目录修改 main.tex 并用 pdfLaTeX 编译。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [jankapunkt/latexcv](https://github.com/jankapunkt/latexcv) (`c4284b2a`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 更换头像时覆盖子目录下的 myfoto.jpg 即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
