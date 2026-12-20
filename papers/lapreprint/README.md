# LaPreprint 现代预印本论文类（bioRxiv / eLife 风） — 使用与编译指南

> **English Title**: LaPreprint Modern Scientific Preprint Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向生命科学、认知科学与交叉学科的高颜值现代预印本模板（LaPreprint/LaPreprint，MIT 协议）。借鉴 eLife / bioRxiv 排版风格，左侧边栏集中呈现通讯作者、共一说明、数据可用性、基金资助与利益冲突声明，正文配备连续行号与跨栏图表环境。本仓库已将上游 1.35 MB 照片替换为 LaTeX 内置 example-image-a 占位图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术论文与预印本 / Papers & Preprints |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `lapreprint.cls` |
| **示例页数** | 9 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Mikkel Roald-Arboel · [LaPreprint/LaPreprint](https://github.com/LaPreprint/LaPreprint) (`4c482f52`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd papers/lapreprint
latexmk -norc -no-shell-escape -pdf main.tex
```

### 手动分步编译

```bash
cd papers/lapreprint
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
| `lapreprint.cls` | 核心预印本类 | `-` | 集中管理边栏元数据、主题色与字体 |
| `src/chapters/*.tex` | 分节正文 | `-` | 按 IMRaD 结构组织章节 |
| `src/tables/*.tex` | 三线表文件 | `-` | 独立存放实验表格 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 替换 \includegraphics{example-image-a} 为你的授权高清实验图即可。
- 在只读 TEXMFVAR 沙箱中若触发字体生成提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [LaPreprint/LaPreprint](https://github.com/LaPreprint/LaPreprint) (`4c482f52`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，适合快速产出符合开放科学规范的预印本 PDF。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
