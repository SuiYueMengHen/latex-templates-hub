# ElegantNote 优雅笔记与讲义模板 — 使用与编译指南

> **English Title**: ElegantNote  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

ElegantLaTeX 专为笔记和讲义打造的模板，支持 pad/kindle/screen 比例以及护眼绿豆沙（geye）与朦胧淡蓝（hazy）纸张底色。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `elegantnote-cn.tex` |
| **核心类/样式** | `elegantnote.cls` |
| **示例页数** | 12 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | ElegantLaTeX · [ElegantLaTeX/ElegantNote](https://github.com/ElegantLaTeX/ElegantNote) (`e45cde75`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/elegantnote
latexmk -xelatex elegantnote-cn.tex
```

### 手动分步编译

```bash
cd notes/elegantnote
xelatex elegantnote-cn.tex && xelatex elegantnote-cn.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `device` | pad / kindle / normal | `pad` | 输出设备比例 |
| `mode` | normal / geye / hazy | `normal` | 纸张底色 |
| `lang` | cn / en | `en` | 语言模式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 中文使用 XeLaTeX 编译 elegantnote-cn.tex；打印请改为 device=normal。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [ElegantLaTeX/ElegantNote](https://github.com/ElegantLaTeX/ElegantNote) (`e45cde75`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 字号视觉偏大：系 device=pad 默认缩放所致，切换 normal 即为 A4。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
