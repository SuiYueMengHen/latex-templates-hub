# CircuiTikZ 经典电子电路矢量图集 — 使用与编译指南

> **English Title**: CircuiTikZ Standalone Circuit Schematics  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

基于 CircuiTikZ 的 8 套简洁、可独立编译的模拟电子与信号处理电路原理图（kroux/circuitikz-examples，MIT 协议）：包含 RC 相移振荡器、运算放大器、带通滤波器、低通滤波器、比较器、包络检波、锁存器与基础回路。已剔除上游无对应源码的孤立预编译 PDF。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 科研绘图与 TikZ / Diagrams & TikZ |
| **语言支持** | `en` |
| **推荐编译引擎** | **pdfLaTeX** |
| **主入口文件** | `phaseshiftosc.tex` |
| **核心类/样式** | `phaseshiftosc.tex` |
| **示例页数** | 1 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | kroux · [kroux/circuitikz-examples](https://github.com/kroux/circuitikz-examples) (`a519adca`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd diagrams/circuitikz-examples
latexmk -norc -no-shell-escape -pdf phaseshiftosc.tex
```

### 手动分步编译

```bash
cd diagrams/circuitikz-examples
pdflatex phaseshiftosc.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`pdflatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `phaseshiftosc.tex` | RC 相移振荡器 | `-` | 三节 RC 移相 + 反相运放振荡电路（主入口） |
| `amplifier.tex` | 运放放大器 | `-` | 经典运算放大器电路 |
| `bandpass.tex / lpf.tex` | 滤波器 | `-` | 带通与低通有源滤波器原理图 |
| `comparator.tex / envelope.tex / latch.tex` | 信号调理 | `-` | 比较器、包络检波与锁存电路 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 每张原理图均为根目录下的独立 .tex 文件，直接用 pdflatex <name>.tex 即可生成紧致裁切 PDF。
- 上游 phaseshiftosc.tex 输出端标签写为 V_oss，正式投稿时可按需改为 V_osc 或 V_out。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [kroux/circuitikz-examples](https://github.com/kroux/circuitikz-examples) (`a519adca`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 若提示 circuitikz 版本参数兼容警告，可在 TeX Live 2024/2025 下正常编译，不影响输出。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
