# 香港科技大学 HKUST 简洁 Beamer 配色模板（无校徽版） — 使用与编译指南

> **English Title**: HKUST Navy & Gold Minimalist Beamer Starter (Hong Kong, Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向香港科技大学（HKUST）的轻量 Beamer 起步模板（ArthurHowardMorris/HKUST_Beamer_Template，MIT 协议）。仅需单个 basicUSTBeamer.tex 文件（3.7 KB），定义经典的科大深海蓝（HKUSTblue）、鎏金（HKUSTgold）与浅灰阴影标题卡。本仓库已移除校徽目录 ustlogos/ 并替换为占位框。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `basicUSTBeamer.tex` |
| **核心类/样式** | `beamer (Madrid)` |
| **示例页数** | 2 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Arthur Morris · [ArthurHowardMorris/HKUST_Beamer_Template](https://github.com/ArthurHowardMorris/HKUST_Beamer_Template) (`ae651b2b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/hkust-beamer
latexmk -norc -no-shell-escape -pdf basicUSTBeamer.tex
```

### 手动分步编译

```bash
cd slides/hkust-beamer
pdflatex basicUSTBeamer.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `basicUSTBeamer.tex` | 单文件入口 | `-` | 集中配置配色、标题、作者与帧内容 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 可按需将底栏中间金底黑字微调为白字或深灰底以进一步增强投影对比度。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [ArthurHowardMorris/HKUST_Beamer_Template](https://github.com/ArthurHowardMorris/HKUST_Beamer_Template) (`ae651b2b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
