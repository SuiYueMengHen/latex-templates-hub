# Deedy-Resume 经典双栏单页简历 — 使用与编译指南

> **English Title**: Deedy Resume  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

硅谷与高校极为流行的双栏单页简历模板（Apache-2.0），左栏放教育、课程、链接与技能，右栏放实习、项目与获奖，自带 OpenFonts 开源字体包。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `OpenFonts/deedy_resume-openfont.xtx` |
| **核心类/样式** | `OpenFonts/deedy-resume-openfont.cls` |
| **示例页数** | 1 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | Debarghya Das (deedy) · [deedy/Deedy-Resume](https://github.com/deedy/Deedy-Resume) (`6d06ba7d`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/deedy-resume/OpenFonts
xelatex deedy_resume-openfont.xtx
```

### 手动分步编译

```bash
cd resumes/deedy-resume/OpenFonts
xelatex deedy_resume-openfont.xtx
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `OpenFonts / MacFonts` | 目录变体 | `OpenFonts` | 跨平台推荐 OpenFonts |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 注意主文件扩展名为 .xtx，在 OpenFonts/ 目录下使用 xelatex 编译。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [deedy/Deedy-Resume](https://github.com/deedy/Deedy-Resume) (`6d06ba7d`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- latexmk 默认可能不识别 .xtx，请直接调用 xelatex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
