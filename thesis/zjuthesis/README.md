# zjuthesis 浙江大学学位论文模板 — 使用与编译指南

> **English Title**: zjuthesis (Zhejiang Univ.)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 TheNetAdmin 维护的高星浙大毕业论文模板，支持本科设计、硕士、博士以及文献综述与开题考核表，MIT 协议方便二次定制。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `bilingual` |
| **推荐编译引擎** | **XeLaTeX** |
| **主入口文件** | `zjuthesis.tex` |
| **核心类/样式** | `zjuthesis.cls` |
| **示例页数** | 47 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | TheNetAdmin · [TheNetAdmin/zjuthesis](https://github.com/TheNetAdmin/zjuthesis) (`a2c82cbc`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/zjuthesis
latexmk -xelatex zjuthesis.tex
```

### 手动分步编译

```bash
cd thesis/zjuthesis
xelatex -output-directory=out zjuthesis.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`xelatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `Degree` | undergraduate / graduate | `undergraduate` | 学位级别 |
| `Major` | cs / ee / 等 | `默认` | 学院专业配置 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 主入口为 zjuthesis.tex，默认输出 PDF 位于 out/zjuthesis.pdf。
- 使用 XeLaTeX 编译，个人信息在 config/ 或导言区修改。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [TheNetAdmin/zjuthesis](https://github.com/TheNetAdmin/zjuthesis) (`a2c82cbc`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 在根目录找不到 PDF：请查看 out/zjuthesis.pdf。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
