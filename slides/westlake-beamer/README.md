# 西湖大学 TUG 波纹蓝 Beamer 主题（无校徽版） — 使用与编译指南

> **English Title**: Westlake University TUG Beamer Theme (Logo-Free)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

西湖大学 TeX 用户组（Westlake-TUG）维护的开源 Beamer 主题（Westlake-TUG/beamertheme-westlake，LPPL-1.3c+ 协议）。采用标志性深浅蓝双波纹页脚与顶部百分比进度条导航，内置清晰的徽标与背景配置接口。本仓库已通过 pdftex -no-shell-escape 从 .dtx/.ins 安全解包 beamerthemewestlake.sty，去除未随库分发的校徽文件名占位并脱敏邮箱。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 演示文稿 (Beamer) / Beamer Slides |
| **语言支持** | `en/zh` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `beamertheme-westlake-demo.tex` |
| **核心类/样式** | `beamerthemewestlake.sty` |
| **示例页数** | 6 页 |
| **开源协议** | `LPPL-1.3c+` |
| **作者 / 原始地址** | Mingyu Xia (Westlake-TUG) · [Westlake-TUG/beamertheme-westlake](https://github.com/Westlake-TUG/beamertheme-westlake) (`2887b832`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd slides/westlake-beamer
latexmk -norc -no-shell-escape -xelatex beamertheme-westlake-demo.tex
```

### 手动分步编译

```bash
cd slides/westlake-beamer
xelatex beamertheme-westlake-demo.tex && xelatex beamertheme-westlake-demo.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `logobg / lbadge / rbadge` | 徽标文件路径 | `空` | 默认留空，按需填入本地授权徽标 |
| `mainbg / basebg` | 背景插图 | `空` | 可配置封面与正文淡水印背景 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 如需插入学校或课题组徽标，请确认授权后通过 \usetheme[lbadge=your-logo.pdf]{westlake} 配置。
- 示例已将演示邮箱脱敏为 speaker@university.example。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c+`，原始来源为 [Westlake-TUG/beamertheme-westlake](https://github.com/Westlake-TUG/beamertheme-westlake) (`2887b832`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 请勿直接运行上游未审查的 build.lua 或 scripts/ 脚本，直接用 XeLaTeX 编译即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
