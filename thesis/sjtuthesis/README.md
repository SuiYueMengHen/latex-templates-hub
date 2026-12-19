# SJTUThesis 上海交通大学学位论文模板 — 使用与编译指南

> **English Title**: SJTUThesis (SJTU)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 SJTUG 维护的高星学位论文模板（近 4000 星），结构清晰、支持本硕博及开题报告，配置集中于 setup.tex，编译稳定流畅。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `sjtuthesis (TeX Live 内置或源码)` |
| **示例页数** | 47 页 |
| **开源协议** | `Apache-2.0` |
| **作者 / 原始地址** | SJTUG · [sjtug/SJTUThesis](https://github.com/sjtug/SJTUThesis) (`507a8c89`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/sjtuthesis
latexmk -xelatex main.tex
```

### 手动分步编译

```bash
cd thesis/sjtuthesis
xelatex main.tex && biber main && xelatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `type` | bachelor/master/doctor | `master` | 学位类型 |
| `lang` | zh / en | `zh` | 论文语言 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 使用 XeLaTeX 编译 main.tex。
- 元数据在 setup.tex 中维护，请勿修改宏包核心命令。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `Apache-2.0`，原始来源为 [sjtug/SJTUThesis](https://github.com/sjtug/SJTUThesis) (`507a8c89`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 提示缺少 sjtuthesis.cls：执行 tlmgr install sjtuthesis。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
