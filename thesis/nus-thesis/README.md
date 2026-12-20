# 新加坡国立大学 NUS 学位论文模板（示例图占位版） — 使用与编译指南

> **English Title**: National University of Singapore (NUS) Thesis Template (Placeholder Figures)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向新加坡国立大学（NUS）博士与硕士论文规范的 LaTeX 模板（streamjoin/nusthesis，MIT 协议）。结构清晰，涵盖声明页、致谢、目录、图表清单、多章示例、algorithm2e 伪代码框、附录及攻读期间发表论文列表。本仓库已移除 signature.jpg、pic/ 与 exp/ 示例图目录（改用 TeX Live 内置 mwe 占位图）及 build.sh。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `nusthesis.cls` |
| **示例页数** | 41 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Qian Lin · [streamjoin/nusthesis](https://github.com/streamjoin/nusthesis) (`bc7bfcec`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/nus-thesis
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd thesis/nus-thesis
pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `nusthesis.cls` | 论文文档类 | `-` | 定义 NUS 封面、声明、页眉与附录版式 |
| `_global_settings.tex` | 宏包配置 | `-` | 集中管理字体、超链接与算法环境设置 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 替换 chapters/ 中的 example-image 占位符即可快速填入自有实验图。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [streamjoin/nusthesis](https://github.com/streamjoin/nusthesis) (`bc7bfcec`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字；已移除上游 build.sh，直接使用 latexmk 即可复现。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
