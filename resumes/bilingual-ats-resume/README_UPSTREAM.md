# LaTeX 中英双语简历模板

一个面向中文与英文求职场景的 LaTeX 简历模板，支持按岗位维护不同版本的项目经历、技能模块和 JD 简历补丁，并提供独立的英文简历入口。默认使用 XeLaTeX 编译，适合在本地或 Overleaf 上快速生成针对不同岗位的 PDF 简历。

仓库名：`latex-resume-template-cn-en`

它可以单独作为中英双语简历模板使用，也可以配合 CCC（Career Cognition Compass）先整理 JD 核心能力、项目事实、版本边界和保守表达，再把内容落到可维护的 LaTeX 简历里。

## 特性

- 岗位版本切换：内置 `job_1` / `job_2` 两套项目经历和技能示例。
- 模块化维护：个人信息、教育背景、工作经历、项目经历、技能分文件管理。
- 中英双语：中文版本和英文版本分开维护，避免把英文简历写成中文简历的逐句翻译。
- 中文友好：使用 `xeCJK`、中文断行设置和跨平台字体回退。
- 一键构建：提供 `latexmkrc` 和 `Makefile`，默认输出到 `build/`。
- 简历排版：左侧正文、右侧日期/地点的紧凑布局，适合一页简历。
- CCC 友好：提供 JD 定制前检查清单、JD 简历补丁和项目事实卡，帮助你先聚焦岗位核心能力、项目事实和版本边界，再修改模板。
- 英文示例：提供 `resume-en.tex`，用于英文简历、LinkedIn 或海外投递前的内容重组参考。

## 目录结构

```text
.
├── Makefile
├── latexmkrc
├── README.md
└── Template
    ├── main.tex
    ├── main-en.tex
    ├── preamble.tex
    ├── profile.tex
    ├── profile_en.tex
    ├── resume-en.tex
    ├── resume-job-1.tex
    ├── resume-job-2.tex
    ├── education.tex
    ├── education_en.tex
    ├── work_experience.tex
    ├── work_experience_en.tex
    ├── notes
    │   ├── ccc-resume-brief.md
    │   ├── jd-resume-patch.md
    │   └── project-fact-card.md
    ├── projects
    │   ├── job_1.tex
    │   ├── job_2.tex
    │   └── job_en.tex
    └── skills
        ├── job_1.tex
        ├── job_2.tex
        └── job_en.tex
```

## 快速开始

本地需要安装完整 LaTeX 环境，并确保可使用 `xelatex` 和 `latexmk`。

```bash
make
```

默认生成 `job_1` 版本。输出文件位于 `build/`。

生成指定岗位版本：

```bash
make job JOB=job_1
make job JOB=job_2
```

生成英文示例版本：

```bash
make english
```

清理构建产物：

```bash
make clean
```

## 推荐使用流程

这个模板可以直接改，但更推荐先按 CCC（Career Cognition Compass）的方式做一次轻量整理，避免每看到一个 JD 就重写整份简历。

1. 保留一份稳定的主简历信息：基本信息、教育背景、工作经历时间线不要频繁改。
2. 阅读目标 JD，找出 2-3 个最核心能力，不要把所有要求都写进简历。
3. 在项目和工作经历里找最匹配的证据，优先选择已经说得清楚的事实。
4. 每个岗位方向单独复制一个版本，例如 `job_imc`、`job_pm`、`job_ai_agent`，避免上一份定制简历的偏向污染下一份。
5. 如果项目事实不清楚，先补项目背景、个人贡献、工具方法、产出和结果边界，再写 bullet。
6. 如果做英文简历，不要把中文 bullet 逐句翻译过去，而是按英文简历习惯重新组织动作、范围、方法和结果。
7. 如果只是赶投递，可以先写保守临时版本，但不要把推测写成事实。

使用前可以先复制：

- [Template/notes/ccc-resume-brief.md](Template/notes/ccc-resume-brief.md)：整理目标岗位、核心能力、项目证据和版本边界。
- [Template/notes/jd-resume-patch.md](Template/notes/jd-resume-patch.md)：记录本次 JD 只改哪些段落，不重写整份简历。
- [Template/notes/project-fact-card.md](Template/notes/project-fact-card.md)：把项目先整理成事实卡，再决定能不能写进简历。

推荐顺序：

```text
CCC 混乱输入 / JD 分析
→ ccc-resume-brief.md
→ project-fact-card.md
→ jd-resume-patch.md
→ 修改 Template/projects/job_*.tex 和 Template/skills/job_*.tex
→ 编译 PDF
```

## 在 Overleaf 中使用

1. 上传整个项目目录。
2. 将编译器设置为 `XeLaTeX`。
3. 将主文件设为 `Template/main.tex`，或直接编译 `Template/resume-job-1.tex` / `Template/resume-job-2.tex` / `Template/resume-en.tex`。
4. 在 `Template/profile.tex` 中替换中文简历的姓名、邮箱、电话、所在地和个人链接；英文版本对应修改 `Template/profile_en.tex`。

## 切换岗位版本

推荐直接编译岗位入口文件：

- `Template/resume-job-1.tex`
- `Template/resume-job-2.tex`
- `Template/resume-en.tex`

也可以在 `Template/main.tex` 中修改默认值：

```tex
\providecommand{\jobtype}{job_1}
```

新增岗位版本时，按以下步骤操作：

1. 在 `Template/projects/` 下新增 `job_x.tex`。
2. 在 `Template/skills/` 下新增 `job_x.tex`。
3. 复制一个入口文件，例如 `Template/resume-job-2.tex`，把 `\jobtype` 改成 `job_x`。
4. 在 `Template/notes/ccc-resume-brief.md` 中记录这个版本对应的 JD 核心能力，方便之后复盘。
5. 在 `Template/notes/jd-resume-patch.md` 中记录本次修改了哪些 bullet、删掉了哪些上一版偏向，以及哪些内容暂时不写。

建议命名方式：

```text
job_pm              产品经理方向
job_project_manager 项目管理方向
job_imc             整合营销传播方向
job_ai_agent        AI Agent 相关方向
job_general         通用简历
```

做通用简历时，建议检查专业强相关技能是否需要同时保留“专业词”和“市场语言”。例如：

```text
SAS Programmer -> 临床数据编程 / 数据清洗与统计交付支持
低压断路器测试 -> 电气产品测试 / 质量验证 / 测试流程执行
```

## 编辑内容

- 个人信息：`Template/profile.tex`
- 英文个人信息：`Template/profile_en.tex`
- 教育背景：`Template/education.tex`
- 英文教育背景：`Template/education_en.tex`
- 工作经历：`Template/work_experience.tex`
- 英文工作经历：`Template/work_experience_en.tex`
- 项目经历：`Template/projects/job_*.tex`
- 技能：`Template/skills/job_*.tex`
- 简历定制前检查：`Template/notes/ccc-resume-brief.md`
- JD 简历补丁记录：`Template/notes/jd-resume-patch.md`
- 项目事实卡：`Template/notes/project-fact-card.md`
- 样式和字体：`Template/preamble.tex`

## Bullet 写法建议

每条 bullet 尽量回答其中 2-3 个问题：

```text
我负责了什么？
我用了什么方法、工具或流程？
范围有多大？
产生了什么结果、产出或结论？
如果没有量化数据，边界是什么？
```

推荐结构：

```text
动作 + 对象/范围 + 方法/工具 + 结果/产出
```

例如：

```text
梳理 30+ 条用户反馈，按场景归类为投递、面试、Gap 和转行问题，沉淀为智能体测试用例。
```

没有数据时也可以写，但要写清楚事实边界：

```text
搭建 Shopify 独立站基础页面、商品结构和支付配置，完成从品牌想法到可访问站点的最小闭环；项目未进入销售验证阶段。
```

不建议：

```text
负责多个项目，具备较强沟通能力和执行能力。
```

原因是这类表达太泛，用人部门很难在 1-2 分钟内看出你的核心优势。

## 英文简历写法建议

英文简历不是中文简历的逐句翻译。建议先判断目标地区、岗位习惯和 JD 核心能力，再重组内容。

常用动作词：

```text
led / owned / built / analyzed / coordinated / optimized / delivered / maintained / translated / documented
```

使用时要注意边界：

```text
led      适合你主导方向、决策或推进；
owned    适合你对一个模块或结果负责；
built    适合你从 0 到 1 搭建了系统、页面、流程或文档；
analyzed 适合你做过数据、反馈、JD、用户或业务问题分析；
supported / assisted 适合你参与但没有主导的工作。
```

不要把 `参与` 写成 `led`，不要把 `了解` 写成 `mastered`。如果项目没有量化结果，可以写清楚 deliverable、scope 或 current status。

示例：

```text
Built a Shopify storefront structure including product pages, payment setup and basic logistics policies; the project reached a browsable MVP but did not enter sales validation.
```

## 和 CCC 配合使用

如果你已经用 CCC 分析过 JD 或项目，可以把输出按下面方式落到本仓库：

| CCC 输出 | 放到哪里 | 注意 |
| --- | --- | --- |
| JD 岗位类型 / 核心能力 | `Template/notes/ccc-resume-brief.md` | 只保留 2-3 个最核心能力 |
| 项目事实卡 | `Template/notes/project-fact-card.md` | 先确认状态，不要把 `PARTIALLY_MAPPED` 当成定稿 |
| 简历补丁 | `Template/notes/jd-resume-patch.md` | 记录替换、删除、暂不写，而不是重写全部 |
| 中文项目 bullet | `Template/projects/job_*.tex` | 写事实、贡献和边界 |
| 英文项目 bullet | `Template/projects/job_en.tex` | 重组为英文简历表达，不逐句翻译 |
| 技能重点 | `Template/skills/job_*.tex` | 按目标 JD 只保留相关技能组 |

建议每次改简历前先问自己：

```text
这次修改是因为 JD 真需要，还是因为上一份简历的偏向被带过来了？
这个项目是 EVIDENCE_READY，还是只能写临时保守版本？
这个英文动作词是否真的有事实支撑？
```

## 隐私提醒

请不要把真实电话、邮箱、身份证、薪资截图、offer、合同、客户信息或公司内部信息提交到公开仓库。

可以这样替换：

```text
[姓名] / [城市] / [公司A] / [岗位B] / [项目代称] / [数据已脱敏]
```

## 编译说明

该模板依赖 XeLaTeX。不要使用 pdfLaTeX 编译，否则中文字体和断行会失败。

模板会按顺序尝试常见字体：

- 英文字体：`TeX Gyre Heros`、`Helvetica`、`Latin Modern Sans`
- 等宽字体：`Latin Modern Mono`、`Menlo`、`Courier New`
- 中文衬线字体：`Noto Serif CJK SC`、`Source Han Serif SC`、`Songti SC`、`SimSun`
- 中文无衬线字体：`Noto Sans CJK SC`、`Source Han Sans SC`、`PingFang SC`、`SimHei`

如果你的环境仍然缺字体，可以在 `Template/preamble.tex` 中替换为系统已安装的字体。
