# 电子器件与工程数据手册类（Datasheet） — 使用与编译指南

> **English Title**: Electronics & Hardware Datasheet Class  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

芬兰开发者 Petteri Aimonen 编写的经典电子元器件数据手册文档类（PetteriAimonen/latex-datasheet-template，LPPL-1.3c 协议）。还原半导体行业标准规格书视觉结构，顶部为品牌与产品大标题，双栏排布特性、应用、引脚内部原理图与特征曲线，次页采用清晰 booktabs 电气参数规格表与极限额定值表，零外部图片、零徽标、零警告。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 笔记与讲义 / Notes & Handouts |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `datasheet.cls` |
| **示例页数** | 2 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Petteri Aimonen · [PetteriAimonen/latex-datasheet-template](https://github.com/PetteriAimonen/latex-datasheet-template) (`4cefb6b3`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd notes/latex-datasheet
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd notes/latex-datasheet
pdflatex example.tex && pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `\vendor / \title` | 厂商与器件名 | `-` | 自动生成顶部标题栏与页眉 |
| `\revision / \date` | 修订版本与日期 | `-` | 显示在双面/单面页脚便于归档 |
| `tabular + booktabs` | 电气参数表 | `-` | 呈现 Min/Typ/Max/Unit 标准规格 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 保留 datasheet.cls 的 LPPL-1.3c 头部声明，仅修改业务内容文件即可快速产出新器件规格书。
- 如需中文规格书，建议切换为 XeLaTeX 并引入 ctex 或 xeCJK 配置中文字体。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [PetteriAimonen/latex-datasheet-template](https://github.com/PetteriAimonen/latex-datasheet-template) (`4cefb6b3`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 默认编译零错误零警告，直接适用于硬件开源项目随附 PDF 规格文档。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
