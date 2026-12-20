# tikz-physics 高能物理费曼图与喷注示意图 — 使用与编译指南

> **English Title**: tikz-physics High-Energy Physics Feynman & Jet Diagrams  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

高能物理粒子对撞研究使用的极简矢量费曼图集合（matthewfeickert/tikz-physics，MIT 协议，仅 5.1 KB）。结合 tikz-feynman 自动布局与半透明喷注锥（jet cone），清晰刻画初态辐射（ISR）、重粒子衰变 X->bb 及反冲方向标注。需使用 LuaLaTeX 编译。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `Xbb_2prong_ISR_recoil/Xbb_2prong_ISR_recoil.tex` |
| **核心类/样式** | `standalone + tikz-feynman` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Matthew Feickert · [matthewfeickert/tikz-physics](https://github.com/matthewfeickert/tikz-physics) (`f5013990`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/tikz-physics/Xbb_2prong_ISR_recoil
latexmk -norc -no-shell-escape -lualatex Xbb_2prong_ISR_recoil.tex
```

### 手动分步编译

```bash
cd diagrams/tikz-physics/Xbb_2prong_ISR_recoil
lualatex Xbb_2prong_ISR_recoil.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `Xbb_2prong_ISR_recoil/` | 双叉喷注 | `-` | 含反冲箭头与 ISR/X->bb 标注 |
| `Xbb_ISR/` | ISR 辐射 | `-` | 初态胶子辐射完整过程 |
| `Xbb_ISR_recoil/` | 反冲示意 | `-` | 简化版双喷注平衡结构 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- tikz-feynman 的自动图布局算法必须使用 LuaLaTeX 引擎。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [matthewfeickert/tikz-physics](https://github.com/matthewfeickert/tikz-physics) (`f5013990`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 如在 pdfLaTeX 下运行会出现布局警告，请切换为 -lualatex。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
