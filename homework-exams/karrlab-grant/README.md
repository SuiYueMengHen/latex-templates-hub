# 美国联邦科研基金申请书文档类套件（NSF/NIH/DARPA/DOE/ARO） — 使用与编译指南

> **English Title**: US Federal Research Grant Classes Suite (NSF/NIH/DARPA/DOE/ARO, MIT)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

由 Jonathan Karr（CTAN grant 宏包）维护的美国联邦科研基金申请书文档类套件（KarrLab/latex-grant，MIT 协议）。一次解包即包含 grant-nsf、grant-nih、grant-darpa、grant-doe、grant-aro、grant-afosr、grant-nrl、grant-onr 与基类 grant.cls 共 9 个文档类。与库内中国国自然（nsfc-application）及欧盟（erc-grant）共同构成中美欧三大旗舰基金模板矩阵。本仓库已为 uarial.sty 添加开源 helvet 回退并完成全部 9 个 .cls 解包。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 作业与试卷 / Homework & Exams |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `examples/aro.tex` |
| **核心类/样式** | `grant-*.cls (9 classes)` |
| **示例页数** | 3 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Jonathan Karr · [KarrLab/latex-grant](https://github.com/KarrLab/latex-grant) (`f87bba7b`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd homework-exams/karrlab-grant/examples
TEXINPUTS=../grant:.: latexmk -norc -no-shell-escape -pdf aro.tex
```

### 手动分步编译

```bash
cd homework-exams/karrlab-grant/examples
TEXINPUTS=../grant:.: pdflatex aro.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `grant/grant-*.cls` | 机构文档类 | `9 个` | 支持 NSF / NIH / DARPA / DOE / ARO / AFOSR / NRL / ONR |
| `examples/aro.tex` | ARO 示例 | `-` | 含白皮书封面、技术方案、文献与简介 |
| `examples/nsf.tex` | NSF 示例 | `-` | 标准摘要、项目描述与参考文献骨架 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 编译 examples/ 下各示例时设置 TEXINPUTS=../grant:.:，并按最新资助指南核对页数与字号。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [KarrLab/latex-grant](https://github.com/KarrLab/latex-grant) (`f87bba7b`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 已在 grant.dtx 及解包后的 grant.cls 中为 uarial.sty 添加 helvet 回退，避免缺字或中断。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
