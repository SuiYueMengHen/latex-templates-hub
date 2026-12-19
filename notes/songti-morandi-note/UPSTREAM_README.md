<div align="center">

🌸 KouKou Aesthetic Note Template

宋体高颜值复习笔记模版

拒绝平庸的黑白文档。




这是一份专为追求 排版美感 与 阅读体验 的学习者设计的 LaTeX 模版。




基于 宋体 (Noto Serif CJK SC) 与 莫兰迪配色 (Morandi Colors) 打造。

👀 查看预览 • 🚀 快速开始 • 📥 下载模版

</div>

🎨 效果预览 (Preview)

<!-- ⚠️ 请务必替换下方的图片链接！在本地编译 https://www.google.com/search?q=main.tex 后截图，命名为 preview.png 上传到仓库即可 -->

<div align="center">
<img src="preview.png" alt="KouKou Template Preview" width="800" style="box-shadow: 0 4px 8px 0 rgba(0,0,0,0.2); border-radius: 10px;">





<em>（此处展示模版实际渲染效果，建议包含目录、概念框与公式框）</em>
</div>

✨ 核心亮点 (Highlights)

传统的 LaTeX 模版往往配色单调、字体生硬。本模版由 kou kou 精心打磨，实现了美观与实用的完美平衡：

1. ✒️ 极致的宋体美学

告别生硬的黑体！全文档采用 衬线体 (Serif) 设计，带来如纸质书般的阅读体验：

中文：Noto Serif CJK SC (思源宋体)，笔画优雅，古风盎然。

英文：Noto Serif，与中文字形完美融合，书卷气十足。

2. 🎨 莫兰迪配色 (Morandi Palette)

不管是屏幕阅读还是打印，这套低饱和度的配色方案都令人赏心悦目：

功能模块

颜色名称

色值 (RGB)

视觉效果

概念定义

🌿 青黛 (Teal)

0, 128, 128

清新醒目

核心公式

🏮 朱砂 (Brick Red)

178, 34, 34

警示强调

解题策略

🔮 紫藤 (Violet)

75, 0, 130

优雅沉稳

章节标题

🌊 深蓝 (Midnight)

25, 25, 112

层次分明

3. 🧩 三大核心功能框

无需手写复杂的 tcolorbox 代码，只需调用预设环境，自带柔和阴影：

conceptbox：用于定义、定理。

formulabox：用于重要公式。

methodbox：用于解题步骤（含分割线）。

🚀 快速开始 (Quick Start)

环境要求

本模版使用了 fontspec 宏包进行字体深度定制，必须使用以下编译器之一：

✅ LuaLaTeX (推荐，编译速度快，内存管理好)

✅ XeLaTeX

方式一：Overleaf 用户 (推荐)

下载本项目中的 main.tex。

上传至 Overleaf。

点击左上角 Menu，将 Compiler 设置为 LuaLaTeX。

点击 Recompile 即可 (Overleaf 自带 Noto 系列字体，无需上传)。

方式二：本地 VS Code / TeXLive

确保系统已安装 Noto Serif CJK SC 字体。
(如果没有该字体，可在代码 main.tex 第 20 行修改为您系统有的宋体，如 FandolSong 或 SimSun)

使用 lualatex main.tex 编译。

📝 使用示例 (Example)

% 1. 引入模版 (直接在 main.tex 编写)

% 定义一个概念：青黛色背景
\begin{conceptbox}{线性代数基本定理}
    n 阶行列式是由 n! 项的代数和组成的...
\end{conceptbox}

% 强调一个公式：朱砂色边框
\begin{formulabox}[拉普拉斯展开]
    \[ |A| = \sum_{j=1}^{n} a_{ij} A_{ij} \]
\end{formulabox}

% 记录解题方法：紫藤色风格
\begin{methodbox}{爪形行列式解法}
    \tcblower
    \textbf{第一步}：利用第 1 列消去第 1 行的元素...
\end{methodbox}


📄 开源协议 (License)

本项目基于 MIT License 开源。
您可以自由地使用、修改、分发本模版，哪怕是用于商业用途，但请保留作者署名。

<div align="center">

Made with ❤️ by [kou kou]

</div>
