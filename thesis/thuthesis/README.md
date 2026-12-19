# ThuThesis 清华大学学位论文模板 — 使用与编译指南

> **English Title**: ThuThesis (Tsinghua)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

清华大学 TUNA 协会维护的学位论文模板，涵盖中英封面、答辩委员会页、授权书、摘要、图表清单、符号说明、GB/T 7714 参考文献与附录。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `thuthesis-example.tex` |
| **核心类/样式** | `thuthesis.cls (由 thuthesis.ins 生成)` |
| **示例页数** | 34 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Tsinghua TUNA · [tuna/thuthesis](https://github.com/tuna/thuthesis) (`fd3be474`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/thuthesis
xetex thuthesis.ins && latexmk -xelatex thuthesis-example.tex
```

### 手动分步编译

```bash
cd thesis/thuthesis
xetex thuthesis.ins && xelatex thuthesis-example.tex && bibtex thuthesis-example && xelatex thuthesis-example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `degree` | bachelor/master/doctor/postdoc | `master` | 学位类型 |
| `degree-type` | academic / professional | `academic` | 学术或专业学位 |
| `language` | chinese / english | `chinese` | 论文主语言 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 首次编译须先执行 xetex thuthesis.ins 生成 thuthesis.cls。
- 论文元数据统一在 thusetup.tex 修改，正文位于 data/ 目录。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [tuna/thuthesis](https://github.com/tuna/thuthesis) (`fd3be474`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 找不到 thuthesis.cls：执行 xetex thuthesis.ins。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
