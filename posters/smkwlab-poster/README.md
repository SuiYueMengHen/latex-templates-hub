# 东京电机大学日文 A0 极简 TikZposter 模板 — 使用与编译指南

> **English Title**: Japanese A0 Minimalist TikZposter Template (LuaLaTeX)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

日本东京电机大学 SMKW 研究室开源的极简单文件日文 A0 学术海报模板（smkwlab/poster-template，MIT 协议）。基于 tikzposter 与 LuaLaTeX，采用清爽天蓝色顶部标题横幅与双栏虚线节分隔排版，零外部图片、零校徽、秒级编译，适合日本学会发表与极简中文/日文海报改造。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学术海报 / Academic Posters |
| **语言支持** | `ja` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `a0poster.tex` |
| **核心类/样式** | `tikzposter (single-file)` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | smkwlab (Tokyo Denki Univ.) · [smkwlab/poster-template](https://github.com/smkwlab/poster-template) (`b4b0caed`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd posters/smkwlab-poster
latexmk -norc -no-shell-escape -lualatex a0poster.tex
```

### 手动分步编译

```bash
cd posters/smkwlab-poster
lualatex a0poster.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `a0poster.tex` | 单文件入口 | `默认` | 配置标题、作者、机构与双栏内容块 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 在只读缓存沙箱运行 LuaLaTeX 时，请指定可写 TEXMFVAR / TEXMFCACHE / XDG_CACHE_HOME。
- 将示例文本替换为中文并配合 luatexja 即可直接作为中文极简海报使用。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [smkwlab/poster-template](https://github.com/smkwlab/poster-template) (`b4b0caed`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已排除上游 .latexmkrc 与 CI 工作流文件，直接用 LuaLaTeX 编译即可。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
