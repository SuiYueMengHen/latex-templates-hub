# tudoposter 多特蒙德工大 A0 竖版学术海报 — 使用与编译指南

> **English Title**: TU Dortmund A0 Portrait Poster  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

MIT 协议竖版学术海报模板，排版干净大气、留白考究，与横版 gemini 形成互补。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `poster.tex` |
| **核心类/样式** | `beamerthemetudoposter.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Maximilian Noethe · [maxnoe/tudoposter](https://github.com/maxnoe/tudoposter) (`11e9b19a`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/tudoposter
latexmk -lualatex poster.tex
```

### 手动分步编译

```bash
cd posters/tudoposter
lualatex poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `size` | a0 | `a0` | 物理尺寸 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 LuaLaTeX 编译 poster.tex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [maxnoe/tudoposter](https://github.com/maxnoe/tudoposter) (`11e9b19a`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如更换单位配色，直接修改 beamerthemetudoposter.sty 颜色定义。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
