# Open CV 模块化英荷双语简历与求职信套装（SourceSansPro） — 使用与编译指南

> **English Title**: Open CV Modular EN/NL XeLaTeX Resume & Cover Letter Suite (LPPL-1.3c)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 tobethieren 维护的现代化模块化简历与求职信套装（tobethieren/open-cv-template，LPPL-1.3c 协议）。完整涵盖英语（src/en/）与荷兰语（src/nl/）两套 CV 及配套求职信模板，采用深蓝垂直时间轴、精致图标与浅灰圆角技能标签胶囊，并内置完整 SIL-OFL 许可的 SourceSansPro 七字重字体。本仓库已移除占位头像照片及构建脚本并注释 \photo/\foto 调用，默认无头像干净开箱即用。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `cv.tex` |
| **核心类/样式** | `src/shared/opencv.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | tobethieren · [tobethieren/open-cv-template](https://github.com/tobethieren/open-cv-template) (`035bcc17`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/open-cv/src/en
latexmk -norc -no-shell-escape -xelatex cv.tex
```

### 手动分步编译

```bash
cd resumes/open-cv/src/en
xelatex cv.tex && xelatex cv.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `src/en/cv.tex / letter.tex` | 英文套装 | `默认` | 英文简历与配套求职信 |
| `src/nl/cv.tex / brief.tex` | 荷兰语套装 | `-` | 荷兰语本地化简历与求职信 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 请在 src/en 或 src/nl 工作目录下使用 XeLaTeX 编译，以便相对路径加载 ../../assets/fonts/ 字体。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [tobethieren/open-cv-template](https://github.com/tobethieren/open-cv-template) (`035bcc17`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已注释 profile.tex / profiel.tex 中的可选头像引用，如需头像可自行填入图片后取消注释。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
