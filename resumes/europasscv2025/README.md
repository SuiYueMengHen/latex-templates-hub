# 欧盟 Europass 2025 规范多语言简历（无徽标版） — 使用与编译指南

> **English Title**: Europass 2025 Multilingual EU CV Template (Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向欧洲高校与机构申请的 2025 新版 Europass 风格 LaTeX 简历文档类（Supercaly/europasscv2025，LPPL-1.3c 协议）。内置标准 CEFR 语言能力对照表（听/读/说/写）、7 套配色方案（colors/ecv_*.def）与英/德/匈/意/罗 5 套多语言本地化定义（locale/ecv_*.def）。本仓库启用内置 nologo 选项并移除官方徽标与头像 SVG。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `europasscv2025_en.tex` |
| **核心类/样式** | `europasscv2025.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Supercaly · [Supercaly/europasscv2025](https://github.com/Supercaly/europasscv2025) (`8b21ddf0`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/europasscv2025
latexmk -norc -no-shell-escape -xelatex europasscv2025_en.tex
```

### 手动分步编译

```bash
cd resumes/europasscv2025
xelatex europasscv2025_en.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `nologo` | 文档类选项 | `启用` | 隐藏页脚官方徽标以避免商标依赖 |
| `colors/ecv_*.def` | 配色主题 | `default` | 支持蓝/深蓝/绿/深绿/紫/深紫等 7 套配色 |
| `locale/ecv_*.def` | 界面语言 | `english` | 内置英/德/匈/意/罗 5 种欧洲语言包 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需生成带参考文献的学术版 Europass 简历，改用同目录 europasscv2025_bib_en.tex 作为入口。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [Supercaly/europasscv2025](https://github.com/Supercaly/europasscv2025) (`8b21ddf0`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零缺字；已移除 europass_logo.svg 与 photo.svg。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
