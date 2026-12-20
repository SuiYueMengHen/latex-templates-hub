# blochsphere 三维量子布洛赫球绘图宏包 — 使用与编译指南

> **English Title**: blochsphere 3D Quantum Bloch Sphere Package  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

用于绘制三维量子比特布洛赫球的专业宏包（matthewwardrop/latex-blochsphere，LPPL-1.3c 协议）。由官方 .dtx/.ins 安全解包生成 blochsphere.sty，并附带无需 minted 的独立 example.tex 示例，精确呈现透视遮挡球面、虚实经纬线、|0>/|1> 本征态及红色旋转演化轨道。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `example.tex` |
| **核心类/样式** | `standalone + blochsphere.sty` |
| **示例页数** | 1 页 |
| **开源协议** | `LPPL-1.3c` |
| **作者 / 原始地址** | Matthew Wardrop · [matthewwardrop/latex-blochsphere](https://github.com/matthewwardrop/latex-blochsphere) (`44b42832`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/latex-blochsphere
latexmk -norc -no-shell-escape -pdf example.tex
```

### 手动分步编译

```bash
cd diagrams/latex-blochsphere
pdflatex example.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `radius` | 球体半径 | `1.5 cm` | 控制输出布洛赫球物理尺寸 |
| `tilt` | 俯仰视角 | `15` | 绕水平轴旋转观察角度（度） |
| `rotation` | 方位视角 | `-20` | 绕垂直轴旋转观察角度（度） |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 可直接用于量子计算课程讲义与论文中的单比特门（X/Y/Z/H/R）路径演示。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `LPPL-1.3c`，原始来源为 [matthewwardrop/latex-blochsphere](https://github.com/matthewwardrop/latex-blochsphere) (`44b42832`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 仅编译 example.tex 即可；blochsphere.dtx 源码文档依赖 minted，无需直接运行。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
