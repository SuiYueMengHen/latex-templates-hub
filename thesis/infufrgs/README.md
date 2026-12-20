# 巴西南里奥格兰德联邦大学计算机学院学位论文类 — 使用与编译指南

> **English Title**: UFRGS Institute of Informatics Thesis Class (Brazil, ABNT2)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

巴西南里奥格兰德联邦大学（UFRGS）信息学院长期维护的经典学位论文文档类（schnorr/infufrgs，LPPL-1.3c+ 协议）。遵循巴西国家技术标准 ABNT 规范，内置完整封面、图书馆在版编目页（CIP）、目录、图表清单、参考文献与附录格式，支持英语与葡萄牙语切换。本仓库仅收录学位论文核心类与示例，已排除 slides/ 目录下含校徽的幻灯片及部署脚本。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en/pt` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `infufrgs-example.tex` |
| **核心类/样式** | `infufrgs.cls` |
| **示例页数** | 16 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | Lucas Mello Schnorr et al. · [schnorr/infufrgs](https://github.com/schnorr/infufrgs) (`a508fea9`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/infufrgs
latexmk -norc -no-shell-escape -pdf infufrgs-example.tex
```

### 手动分步编译

```bash
cd thesis/infufrgs
pdflatex infufrgs-example.tex && bibtex infufrgs-example && pdflatex infufrgs-example.tex && pdflatex infufrgs-example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `english` | 语言选项 | `葡语(默认)` | 添加 english 选项切换为全英文章节标题 |
| `msc / phd / tcc` | 学位类型 | `msc` | 支持硕士、博士与本科毕业论文封面 |
| `infufrgs-example.bib` | ABNT 文献库 | `-` | 配合 abntex2cite 自动排版规范引用 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3c+ 协议，请原样保留 infufrgs.cls 文件名与版权说明。
- 示例默认开启 english 选项；撰写葡语论文时移除该选项即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [schnorr/infufrgs](https://github.com/schnorr/infufrgs) (`a508fea9`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在只读 TEXMFVAR 沙箱中若触发字体生成权限错误，请指定可写 TEXMFVAR 与 VARTEXFONTS。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
