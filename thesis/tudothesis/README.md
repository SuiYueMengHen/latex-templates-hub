# 德国多特蒙德工大 TU Dortmund 学位论文类（无校徽版） — 使用与编译指南

> **English Title**: TU Dortmund University Thesis Class (Germany, LuaLaTeX)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

德国多特蒙德工业大学（TU Dortmund）物理系 Pep et al. 广受欢迎的学位论文模板（maxnoe/tudothesis，MIT 协议）。推荐 LuaLaTeX 编译，支持一键开启学校主题绿 tucolor，内含 17 页德语排版/图表/文献规范指引。本仓库已移除校徽与手写签名 PDF，并将示例图片目录 Plots/ 迁至 figures/ 以适配 Git 追踪。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `de/en` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `thesis.tex` |
| **核心类/样式** | `tudothesis.cls` |
| **示例页数** | 17 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Maximilian Noethe (PeP et al.) · [maxnoe/tudothesis](https://github.com/maxnoe/tudothesis) (`210a400b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/tudothesis
latexmk -norc -no-shell-escape -lualatex thesis.tex
```

### 手动分步编译

```bash
cd thesis/tudothesis
lualatex thesis.tex && biber thesis && lualatex thesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `tudothesis.cls` | 核心论文类 | `-` | 基于 scrbook，定制封面、标题与页边距 |
| `tucolor` | 主题色开关 | `可选` | 开启多特蒙德经典绿色视觉强调 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 示例图表已迁移至 figures/ 目录，新图请统一放置于此。
- 只读缓存沙箱运行 LuaLaTeX 时请指定可写 TEXMFVAR / TEXMFCACHE / XDG_CACHE_HOME。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [maxnoe/tudothesis](https://github.com/maxnoe/tudothesis) (`210a400b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 编译日志含 1 条无害字体回退提示，不影响正文、公式与目录输出。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
