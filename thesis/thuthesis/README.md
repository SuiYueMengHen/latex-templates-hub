# ThuThesis 清华大学学位论文模板 — 使用与编译指南

> **English Title**: ThuThesis (Tsinghua University)  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

由清华大学 TUNA 协会维护的本/硕/博学位论文模板，涵盖中英文封面、答辩委员会页、授权书、摘要、图表清单、符号说明、GB/T 7714 参考文献与附录等全套高校规范。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 🎓 学位论文（Theses & Dissertations） |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `thuthesis-example.tex` |
| **核心类/样式** | `thuthesis.cls (由 thuthesis.ins 生成)` |
| **示例页数** | 34 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | Tsinghua TUNA Association · [tuna/thuthesis](https://github.com/tuna/thuthesis) (`fd3be474`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd thesis/thuthesis
xetex thuthesis.ins && latexmk -xelatex thuthesis-example.tex
```

### 方式二：手动分步编译

```bash
cd thesis/thuthesis
xetex thuthesis.ins && xelatex thuthesis-example.tex && bibtex thuthesis-example && xelatex thuthesis-example.tex && xelatex thuthesis-example.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `degree` | `bachelor`/`master`/`doctor`/`postdoc` | `master` | 学位类型 |
| `degree-type` | `academic` / `professional` | `academic` | 学术学位或专业学位 |
| `language` | `chinese` / `english` | `chinese` | 论文主语言 |
| `secret` | 布尔值 | `false` | 密级标注开关 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- **首次编译前必做**：本仓库为源码版，须先执行 `xetex thuthesis.ins` 生成 `thuthesis.cls`，再编译 `thuthesis-example.tex`。
- 个人信息与论文元数据统一在 `thusetup.tex` 中修改，正文章节放在 `data/` 目录中。
- 修改参考文献条目在 `ref/refs.bib` 中进行，默认使用 GB/T 7714 样式。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **提示找不到 `thuthesis.cls`**：运行 `xetex thuthesis.ins`（或 `make cls`）。
- **双面打印产生空白页**：属于高校印刷偶数页对齐规范，如需预览去掉空白页可查阅 `openany` 配置。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
