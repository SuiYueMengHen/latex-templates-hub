# china3dv-poster 计算机视觉会议海报 — 使用与编译指南

> **English Title**: China3DV Conference Poster  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

面向 3D 视觉与 AI 会议设计的横版学术海报模板（china3dv_poster.sty），布局直观紧凑，LuaLaTeX 约 2.6 秒极速出图。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `china3dv_poster.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | yxlao · [yxlao/china3dv-poster-template](https://github.com/yxlao/china3dv-poster-template) (`fd8d4de6`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/china3dv-poster
latexmk -lualatex main.tex
```

### 手动分步编译

```bash
cd posters/china3dv-poster
lualatex main.tex && lualatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `china3dv_poster.sty` | 样式文件 | `默认` | 海报标题栏与版面样式 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 LuaLaTeX 编译 main.tex。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [yxlao/china3dv-poster-template](https://github.com/yxlao/china3dv-poster-template) (`fd8d4de6`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 替换为自己会议尺寸时修改 beamerposter 物理宽高参数。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
