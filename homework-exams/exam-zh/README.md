# exam-zh 中文标准试卷模板 — 使用与编译指南

> **English Title**: exam-zh (Chinese Exam Class)  
> **快速跳转**：[🖼️ 查看各模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [📚 返回仓库总目录](../../README.md) · [🌐 GitHub Pages 在线浏览与投票](https://suiyuemenghen.github.io/latex-templates-hub/)

采用现代 LaTeX3 开发的中文试卷模板（`exam-zh.cls`），自带“绝密★启用前”卷头、注意事项、自动对齐选择题选项、填空横线、解答题分值标注、带圈数字与试卷密封线支持。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 📐 作业与试卷（Homework & Exams） |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `example-single.tex` |
| **核心类/样式** | `exam-zh.cls` |
| **示例页数** | 4 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 来源** | xkwxdyy · [xkwxdyy/exam-zh](https://github.com/xkwxdyy/exam-zh) (`afffaeac`) |
| **本地编译状态** | ✅ 本地编译通过（`rc=0`） |

---

## 编译方式

### 方式一：一键自动编译（推荐）

```bash
cd homework-exams/exam-zh
latexmk -xelatex example-single.tex
```

### 方式二：手动分步编译

```bash
cd homework-exams/exam-zh
xelatex example-single.tex && xelatex example-single.tex
```

### 环境依赖检查

- **TeX 发行版**：TeX Live 2024/2025（推荐安装完整版 `MacTeX` 或 `TeX Live Full`）
- **核心引擎**：`xelatex` + `latexmk`
- **预览图重新生成**（可选）：根目录运行 `python3 scripts/render_previews.py`

---

## 常用文档类选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `solution` | `show-stay` / `hide` | 默认 | 控制是否输出参考答案与解析 |
| `font` | `mac` / `windows` / `fandol` | 自动 | 中文字体方案 |

---

## 🤖 AI Agent 使用与改写规范

当人类或 AI Agent（如 Claude / Gemini / Cursor / Copilot）基于本模板生成或修改文档时，请遵循以下规则：

- 必须使用 **XeLaTeX** 编译。
- 选择题统一用 `\begin{choices} \item ... \end{choices}`，勿手工敲空格对齐选项。
- 生成试卷时建议同步保留 `\begin{solution}...\end{solution}` 方便一键导出教师答案卷与学生空白卷。
- **编译验证**：修改 `.tex` 后务必在正确的工作目录运行上方编译命令，检查 `.log` 中无 `! LaTeX Error` 且输出 PDF 页数符合预期。
- **保留协议声明**：本模板原始协议为 `LPPL-1.3c`，分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- **总页数或题号显示异常**：运行两遍 `xelatex` 以刷新交叉引用与题号计数器。

---

## 下一步

- 想直观查看封面、目录、公式、表格等各个模块的排版效果？👉 **[点击打开模块截图展示 `README_SHOWCASE.md`](./README_SHOWCASE.md)**
- 想对比其他同类模板或为本模板点赞投票？👉 **[返回总目录](../../README.md)** · **[在线可视化浏览](https://suiyuemenghen.github.io/latex-templates-hub/)**
