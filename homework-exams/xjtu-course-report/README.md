# 简约扁平风中文课程报告模板（西交风格） — 使用与编译指南

> **English Title**: Minimalist Flat Chinese Course Report Template (XJTU-Style)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向中国高校本科与研究生课程作业/实验报告的扁平简约单文件模板（lnscq/XJTU-Course-Report-LaTeX-Template，MIT 协议）。采用灰底胶囊副标题、整齐元数据对齐表与现代无装饰正文排版。本仓库已排除校徽图片与截图文件，并将校徽位置替换为简洁占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `article (single-file)` |
| **示例页数** | 4 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | lnscq · [lnscq/XJTU-Course-Report-LaTeX-Template](https://github.com/lnscq/XJTU-Course-Report-LaTeX-Template) (`4a9381fe`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/xjtu-course-report
latexmk -norc -no-shell-escape -xelatex main.tex
```

### 手动分步编译

```bash
cd homework-exams/xjtu-course-report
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
| `main.tex` | 单文件入口 | `默认` | 直接编辑封面元数据与正文章节 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需插入学校徽标，请确认授权后替换封面占位框 \fbox{}。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [lnscq/XJTU-Course-Report-LaTeX-Template](https://github.com/lnscq/XJTU-Course-Report-LaTeX-Template) (`4a9381fe`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如遇到未安装的 SVG 转换告警可忽略，本仓库未包含 shell-escape 脚本。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
