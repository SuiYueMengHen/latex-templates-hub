# 日本法政大学理工学研究科双语修士论文模板 — 使用与编译指南

> **English Title**: Hosei University Bilingual Thesis Template (LuaLaTeX)  
> **Navigation**: [模块截图与特点 (`README_SHOWCASE.md`)](./README_SHOWCASE.md) · [返回仓库总目录](../../README.md) · [GitHub Pages 在线浏览](https://suiyuemenghen.github.io/latex-templates-hub/)

日本法政大学理工学研究科硕士论文开源模板（zi-ang-liu/hosei-thesis-template 英文版，MIT 协议）。使用 LuaLaTeX + upBibTeX 规范处理日英混排与文献，封面支持姓名振假名（Furigana）与日英双标题，每章内置淡蓝色 Writing guidance 写作提示框与矢量实验结果曲线，零真实校徽、零警告零溢出。

---

## 基本信息

| 项目 | 详情 |
| --- | --- |
| **分类** | 学位论文 / Theses & Dissertations |
| **语言支持** | `en/ja` |
| **推荐编译引擎** | **LuaLaTeX** |
| **主入口文件** | `main.tex` |
| **核心类/样式** | `hosei-thesis.cls` |
| **示例页数** | 23 页 |
| **开源协议** | `MIT` |
| **作者 / 原始地址** | Zi-Ang Liu · [zi-ang-liu/hosei-thesis-template](https://github.com/zi-ang-liu/hosei-thesis-template) (`129396ed`) |
| **本地编译状态** | 已通过本地编译验证 (`rc=0`) |

---

## 编译方式

### 一键编译（推荐）

```bash
cd thesis/hosei-thesis
lualatex -no-shell-escape main.tex && upbibtex main && lualatex -no-shell-escape main.tex && lualatex -no-shell-escape main.tex
```

### 手动分步编译

```bash
cd thesis/hosei-thesis
lualatex main.tex && upbibtex main && lualatex main.tex && lualatex main.tex
```

### 环境要求

- **TeX 发行版**：TeX Live 2024/2025（建议安装 MacTeX 或 TeX Live Full）
- **核心工具**：`lualatex`、`latexmk`
- **重新生成截图**：仓库根目录执行 `python3 scripts/render_previews.py`

---

## 常用选项与参数

| 选项 / 命令 | 可选值 / 参数 | 默认值 | 说明 |
| --- | --- | --- | --- |
| `hosei-thesis.cls` | 核心论文类 | `-` | 管理双语封面、振假名与写作提示框 |
| `upbibtex` | 文献引擎 | `必选` | 确保日英混排参考文献 junsrt 正确排序 |

---

## AI Agent 使用与改写规范

当人类或 AI Agent 基于本模板生成、修改或检查文档时，请遵守以下要点：

- 不要用默认 bibtex 替代 upbibtex，否则会出现文献未解析问题。
- 提交终稿前按指引关闭各章节中的 Writing guidance 蓝色提示框。
- **编译校验**：修改 `.tex` 后务必在正确工作目录重新编译，确认 `.log` 中无致命错误且 PDF 页数合理。
- **保留署名与原始协议**：本模板原始协议为 `MIT`，原始来源为 [zi-ang-liu/hosei-thesis-template](https://github.com/zi-ang-liu/hosei-thesis-template) (`129396ed`)，再分发修改版时请保留原作者署名与协议说明。

---

## 常见问题排查（FAQ）

- 只读缓存沙箱运行 LuaLaTeX 时，请将 TEXMFVAR、TEXMFCACHE 与 XDG_CACHE_HOME 指向可写目录。

---

## 相关链接

- 查看各模块渲染截图与设计特点：[`README_SHOWCASE.md`](./README_SHOWCASE.md)
- 返回全部模板总目录：[`README.md`](../../README.md)
- 在线检索、预览与投票：https://suiyuemenghen.github.io/latex-templates-hub/
