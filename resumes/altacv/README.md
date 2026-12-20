# AltaCV 双栏现代学术与求职简历类 — 使用与编译指南

> **English Title**: AltaCV Modern Two-Column CV/Resume Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由马来西亚学者 LianTze Lim 长期维护的 LaTeX 生态旗舰双栏简历文档类（liantze/AltaCV，LPPL-1.3+ 协议）。支持自定义主题强调色、FontAwesome 图标联系栏、经验与项目卡片、技能标签云、语言熟练度圆点、TikZ 时间分配饼图及分类型论文清单。本仓库已移除上游名人头像与 Nice Things 第三方图标 PNG，并将示例邮箱脱敏为占位符。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 简历与 CV / Resumes & CVs |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `sample.tex` |
| **核心类/样式** | `altacv.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `LPPL-1.3+` |
| **作者 / 原始地址** | LianTze Lim · [liantze/AltaCV](https://github.com/liantze/AltaCV) (`91373530`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd resumes/altacv
latexmk -norc -no-shell-escape -pdf sample.tex
```

### 手动分步编译

```bash
cd resumes/altacv
pdflatex sample.tex && biber sample && pdflatex sample.tex && pdflatex sample.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `altacv.cls` | 核心文档类 | `-` | 集中管理双栏间距、图标、配色与字体 |
| `normalphoto / ragged2e` | 类选项 | `-` | 控制圆形/方形头像与文字对齐 |
| `pubs-num.cfg / authoryear` | 文献配置 | `-` | 配合 biber 自动分类输出期刊/会议论文 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 遵守 LPPL-1.3+ 协议，请原样保留 altacv.cls 文件名与版权说明。
- 如需添加个人证件照，自行准备授权照片后取消 \photoR 注释即可。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3+`，原始来源为 [liantze/AltaCV](https://github.com/liantze/AltaCV) (`91373530`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在只读 TEXMFVAR 沙箱中若触发字体缓存提示，请指定可写 TEXMFVAR 与 VARTEXFONTS。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
