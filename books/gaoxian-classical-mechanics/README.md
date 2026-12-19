# 经典力学（高显）风格教材模板 — 使用与编译指南

> **English Title**: Gaoxian Classical Mechanics Textbook  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 ctexbook 原创制作的中文科技教材模板（gaoxian-cm.cls），还原科学出版社《经典力学》的版面几何、字体体系、页眉页码、章节层次、浅灰徽章跨页例题框、框选核心公式、按页带圈脚注与章末习题排版。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 书籍与教材 / Books & Textbooks |
| **语言支持** | `zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `gaoxian-cm.cls` |
| **示例页数** | 18 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | SuiYueMengHen · 本仓库原创模板（Original Local Template） |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd books/gaoxian-classical-mechanics
latexmk
```

### 手动分步编译

```bash
cd books/gaoxian-classical-mechanics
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
| `fontset` | auto / mac / fandol | `auto` | macOS 宋黑体或 Fandol 字体 |
| `period` | dot / circle | `dot` | 科技书实心圆点或标准空心句号 |
| `openany / openright` | - | `openany` | 章起始页奇偶规则 |
| `colorlinks` | false / true | `false` | 纯黑印刷风或彩色超链接 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 必须使用 XeLaTeX 编译，切勿切换到 pdfLaTeX。
- 保留 gaoxian-cm.cls 物理宏：微分用 \dd、自然底数用 \ee、虚数单位用 \ii、矢量用 \vv{F}。
- 非 macOS 环境请传入 \documentclass[fontset=fandol]{gaoxian-cm}。
- 三线表表头统一用 \gxth{列名}，表身启用 \gxtablefont。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 本仓库原创模板（Original Local Template），再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 非 macOS 字体缺失：指定 fontset=fandol。
- 目录或公式编号未更新：连续运行两遍 xelatex 或使用 latexmk。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
