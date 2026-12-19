%% ============================================================================
%% gaoxian-cm.cls
%% LaTeX 书籍模板 — 严格模仿 高显《经典力学》（科学出版社，2023）排版风格
%% 编译方式：XeLaTeX（推荐配合 latexmk）
%% ============================================================================
\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{gaoxian-cm}[2026/12/08 v1.0 Classical Mechanics (Gao Xian, Science Press) Book Template]

%% ----------------------------------------------------------------------------
%% 1. 宏包与选项定义 (Class Options via expl3 / l3keys)
%% ----------------------------------------------------------------------------
\RequirePackage{expl3}
\RequirePackage{xparse}

\ExplSyntaxOn
\tl_new:N \l_gaoxian_fontset_tl
\tl_set:Nn \l_gaoxian_fontset_tl { auto }
\tl_new:N \l_gaoxian_period_tl
\tl_set:Nn \l_gaoxian_period_tl { dot }
\bool_new:N \l_gaoxian_colorlinks_bool
\bool_set_false:N \l_gaoxian_colorlinks_bool
\tl_new:N \l_gaoxian_openmode_tl
\tl_set:Nn \l_gaoxian_openmode_tl { openany }

\keys_define:nn { gaoxian }
  {
    fontset    .tl_set:N   = \l_gaoxian_fontset_tl,
    period     .tl_set:N   = \l_gaoxian_period_tl,
    colorlinks .bool_set:N = \l_gaoxian_colorlinks_bool,
    openright  .code:n     = { \tl_set:Nn \l_gaoxian_openmode_tl { openright } },
    openany    .code:n     = { \tl_set:Nn \l_gaoxian_openmode_tl { openany } },
    unknown    .code:n     = { \PassOptionsToClass { \CurrentOption } { ctexbook } }
  }
\ProcessKeyOptions [ gaoxian ]

%% 传递给 ctexbook（默认 twoside, openany, zihao=5, fontset=none 以便精细控制字体）
\PassOptionsToClass { twoside, zihao=5, fontset=none, \l_gaoxian_openmode_tl } { ctexbook }
\ExplSyntaxOff

\LoadClass{ctexbook}

%% ----------------------------------------------------------------------------
%% 2. 基础宏包加载
%% ----------------------------------------------------------------------------
\RequirePackage{geometry}
\RequirePackage{fancyhdr}
\RequirePackage{titletoc}
\RequirePackage{amsmath,amssymb,mathtools,bm}
\RequirePackage{upgreek}
\RequirePackage{empheq}
\RequirePackage{graphicx}
\RequirePackage{booktabs}
\RequirePackage{array}
\RequirePackage{tabularx}
\RequirePackage{caption}
\RequirePackage{subcaption}
\RequirePackage{enumitem}
\RequirePackage{xcolor}
\RequirePackage[most]{tcolorbox}
\RequirePackage{tikz}
\RequirePackage{newunicodechar}
\RequirePackage{zref-perpage}
\RequirePackage{etoolbox}
\RequirePackage{hyperref}

%% ----------------------------------------------------------------------------
%% 3. 版面几何尺寸（严格对应科学出版社 720x1000 1/16 开本：168mm x 242mm）
%%    版心宽 130mm（每行 35 个五号汉字），高 192.5mm，页眉线位于距顶 ~21.2mm
%% ----------------------------------------------------------------------------
\geometry{
  paperwidth  = 168mm,
  paperheight = 242mm,
  inner       = 19mm,
  outer       = 19mm,
  top         = 28.5mm,
  bottom      = 21mm,
  headheight  = 14pt,
  headsep     = 7.5mm,
  footskip    = 5pt,
}

%% 行距设置：原书五号字 (10.5pt)，基线距实测 5.588mm = 15.84pt
%% ctexbook zihao=5 默认 baselineskip = 1.3 * 10.5pt = 13.65pt
%% 故 linespread = 15.84 / 13.65 ≈ 1.1604
\linespread{1.16}\selectfont
\setlength{\parindent}{2\ccwd}
\setlength{\parskip}{0pt}
\raggedbottom

%% ----------------------------------------------------------------------------
%% 4. 字体设置（中文：书宋/黑体/细黑/楷体/仿宋；西文与数学：经典 Computer/Latin Modern）
%% ----------------------------------------------------------------------------
%% 西文采用 fontspec/XeTeX 默认的 Latin Modern（与原书 Computer Modern 高度一致）
%% 无需额外 \setmainfont，避免跨平台系统字体名差异

\ExplSyntaxOn
\cs_new_protected:Npn \gaoxian_setup_mac_fonts:
  {
    %% 正文宋体，\textbf{...} 在正文中映射为黑体（符合科学出版社教材体例）
    \setCJKmainfont[
      UprightFont    = Songti~SC~Regular,
      BoldFont       = Heiti~SC~Medium,
      ItalicFont     = Songti~SC~Regular,
      BoldItalicFont = Heiti~SC~Medium
    ]{Songti~SC}
    \setCJKsansfont[
      UprightFont = Heiti~SC~Medium,
      BoldFont    = Heiti~SC~Medium
    ]{Heiti~SC}
    \setCJKfamilyfont{zhsong}[
      UprightFont = Songti~SC~Regular,
      BoldFont    = Songti~SC~Bold
    ]{Songti~SC}
    \setCJKfamilyfont{zhhei}[
      UprightFont = Heiti~SC~Medium,
      BoldFont    = Heiti~SC~Medium
    ]{Heiti~SC}
    \setCJKfamilyfont{zhlighthei}[
      UprightFont = Heiti~SC~Light,
      BoldFont    = Heiti~SC~Medium
    ]{Heiti~SC}
    \IfFontExistsTF{Kaiti~SC}
      { \setCJKfamilyfont{zhkai}{Kaiti~SC} }
      { \setCJKfamilyfont{zhkai}{FandolKai-Regular.otf} }
    \IfFontExistsTF{STFangsong}
      { \setCJKfamilyfont{zhfs}{STFangsong} }
      { \setCJKfamilyfont{zhfs}{FandolFang-Regular.otf} }
  }

\cs_new_protected:Npn \gaoxian_setup_fandol_fonts:
  {
    \setCJKmainfont[
      UprightFont    = FandolSong-Regular.otf,
      BoldFont       = FandolHei-Regular.otf,
      ItalicFont     = FandolKai-Regular.otf,
      BoldItalicFont = FandolHei-Bold.otf
    ]{FandolSong-Regular.otf}
    \setCJKsansfont[
      UprightFont = FandolHei-Regular.otf,
      BoldFont    = FandolHei-Bold.otf
    ]{FandolHei-Regular.otf}
    \setCJKfamilyfont{zhsong}[
      UprightFont = FandolSong-Regular.otf,
      BoldFont    = FandolSong-Bold.otf
    ]{FandolSong-Regular.otf}
    \setCJKfamilyfont{zhhei}[
      UprightFont = FandolHei-Regular.otf,
      BoldFont    = FandolHei-Bold.otf
    ]{FandolHei-Regular.otf}
    \setCJKfamilyfont{zhlighthei}[
      UprightFont = FandolHei-Regular.otf,
      BoldFont    = FandolHei-Bold.otf
    ]{FandolHei-Regular.otf}
    \setCJKfamilyfont{zhkai}{FandolKai-Regular.otf}
    \setCJKfamilyfont{zhfs}{FandolFang-Regular.otf}
  }

\str_case:VnF \l_gaoxian_fontset_tl
  {
    { mac }    { \gaoxian_setup_mac_fonts: }
    { fandol } { \gaoxian_setup_fandol_fonts: }
  }
  {
    %% auto: 优先使用 macOS 原生 Songti SC + Heiti SC (含 Light/Medium)，否则回退 Fandol
    \IfFontExistsTF{Songti~SC}
      { \gaoxian_setup_mac_fonts: }
      { \gaoxian_setup_fandol_fonts: }
  }
\ExplSyntaxOff

\newcommand{\songti}{\CJKfamily{zhsong}}
\newcommand{\heiti}{\CJKfamily{zhhei}}
\newcommand{\lightheiti}{\CJKfamily{zhlighthei}}
\newcommand{\kaishu}{\CJKfamily{zhkai}}
\newcommand{\fangsong}{\CJKfamily{zhfs}}

%% 将带圈数字 ①-⑳ (U+2460..U+2473) 与全角罗马数字 Ⅰ-Ⅻ (U+2160..U+216B) 划入 CJK 字符类
\xeCJKDeclareCharClass{CJK}{"2460 -> "2473, "2160 -> "216B}

%% 科技文献句号规范（科学出版社标准：使用实心圆点 "." 代替空心句号 "。"）
\ExplSyntaxOn
\str_if_eq:VnT \l_gaoxian_period_tl { dot }
  {
    %% 当正文输入中文句号 "。" 时自动转为科学出版社风格的实心圆点 "."
    %% 后面若紧跟右引号/右括号则不加额外空白，否则加自然句末间隔
    \newunicodechar{。}{%
      .%
      \peek_catcode_ignore_spaces:NTF \c_group_end_token
        {}
        {%
          \peek_charcode:NTF ” {}
            {%
              \peek_charcode:NTF ’ {}
                {%
                  \peek_charcode:NTF ） {}
                    {%
                      \peek_charcode:NTF ) {}
                        {\hspace{0.35em plus 0.15em minus 0.1em}}%
                    }%
                }%
            }%
        }%
    }
  }
\ExplSyntaxOff

%% ----------------------------------------------------------------------------
%% 5. 标题字间距智能处理（模仿原书：2字/3字/4字纯中文标题自动均匀拉宽）
%% ----------------------------------------------------------------------------
\ExplSyntaxOn
\cs_new_protected:Npn \gaoxian_spread_cjk:nn #1#2
  {
    \tl_set:Nn \l_tmpa_tl { #2 }
    \int_set:Nn \l_tmpb_int { \tl_count:N \l_tmpa_tl }
    \int_zero:N \l_tmpa_int
    \tl_map_inline:Nn \l_tmpa_tl
      {
        \int_incr:N \l_tmpa_int
        ##1
        \int_compare:nNnT { \l_tmpa_int } < { \l_tmpb_int }
          { \hspace{#1} }
      }
  }

%% 严格检测是否为 2~4 字纯汉字标题（不含宏、分组、数字、英文或数学符号）
\bool_new:N \l_gaoxian_pure_cjk_bool
\cs_new_protected:Npn \gaoxian_check_pure_cjk:n #1
  {
    \bool_set_true:N \l_gaoxian_pure_cjk_bool
    \int_compare:nNnTF { \tl_count:n { #1 } } > { 4 }
      { \bool_set_false:N \l_gaoxian_pure_cjk_bool }
      {
        \int_compare:nNnTF { \tl_count:n { #1 } } < { 2 }
          { \bool_set_false:N \l_gaoxian_pure_cjk_bool }
          {
            \tl_map_inline:nn { #1 }
              {
                \tl_if_single_token:nTF { ##1 }
                  {
                    \token_if_cs:NTF ##1
                      { \bool_set_false:N \l_gaoxian_pure_cjk_bool }
                      {
                        \int_compare:nNnTF { `##1 } < { "4E00 }
                          { \bool_set_false:N \l_gaoxian_pure_cjk_bool }
                          {
                            \int_compare:nNnT { `##1 } > { "9FFF }
                              { \bool_set_false:N \l_gaoxian_pure_cjk_bool }
                          }
                      }
                  }
                  { \bool_set_false:N \l_gaoxian_pure_cjk_bool }
              }
          }
      }
  }

%% 用于章标题/节标题（较大字距）
\NewDocumentCommand{\gxspreadtitle}{m}{%
  \gaoxian_check_pure_cjk:n { #1 }
  \bool_if:NTF \l_gaoxian_pure_cjk_bool
    {
      \int_case:nnF { \tl_count:n { #1 } }
        {
          { 2 } { \gaoxian_spread_cjk:nn { 1.5em } { #1 } }
          { 3 } { \gaoxian_spread_cjk:nn { 0.55em } { #1 } }
          { 4 } { \gaoxian_spread_cjk:nn { 0.35em } { #1 } }
        }
        { #1 }
    }
    { #1 }
}

%% 用于页眉（较紧凑字距，如 "第 1 章  变 分 法"、"1.2  变   分"、"1.4  泛 函 极 值"）
\NewDocumentCommand{\gxspreadhdr}{m}{%
  \gaoxian_check_pure_cjk:n { #1 }
  \bool_if:NTF \l_gaoxian_pure_cjk_bool
    {
      \int_case:nnF { \tl_count:n { #1 } }
        {
          { 2 } { \gaoxian_spread_cjk:nn { 1.2em } { #1 } }
          { 3 } { \gaoxian_spread_cjk:nn { 0.4em } { #1 } }
          { 4 } { \gaoxian_spread_cjk:nn { 0.28em } { #1 } }
        }
        { #1 }
    }
    { #1 }
}
\ExplSyntaxOff

%% ----------------------------------------------------------------------------
%% 6. 章节标题格式（严格还原原书层级、字体、字号与对齐方式）
%%    - 章标题：居中，三号 (16pt) 黑体 + 粗衬线数字，章首页无页眉页脚
%%    - 节标题：居中，四号 (14pt) 宋体（不加粗！）
%%    - 条标题：顶格左对齐，五号 (10.5pt) 黑体 + 粗衬线数字
%% ----------------------------------------------------------------------------
\newif\ifgx@inappendix
\gx@inappendixfalse

\newcommand{\gx@chaplabel}{%
  \ifgx@inappendix
    附录~\thechapter
  \else
    第~\thechapter~章
  \fi
}

%% ctexset 配置标题格式
\ctexset{
  chapter = {
    name       = {第~, ~章},
    number     = \arabic{chapter},
    format     = \centering\fontsize{16pt}{22pt}\selectfont\heiti\bfseries,
    nameformat = {},
    titleformat = \gxspreadtitle,
    aftername  = \hspace{1.0em},
    beforeskip = 16mm,
    afterskip  = 8mm,
    pagestyle  = empty,
  },
  section = {
    format     = \centering\fontsize{14pt}{20pt}\selectfont\songti\mdseries,
    titleformat = \gxspreadtitle,
    aftername  = \hspace{0.8em},
    beforeskip = 6.5mm plus 1.5mm minus 1mm,
    afterskip  = 4.0mm plus 0.8mm minus 0.5mm,
  },
  subsection = {
    format     = \raggedright\fontsize{10.5pt}{15.8pt}\selectfont\heiti\bfseries,
    aftername  = \hspace{0.7em},
    beforeskip = 3.5mm plus 1mm minus 0.5mm,
    afterskip  = 1.8mm plus 0.5mm minus 0.3mm,
  },
  subsubsection = {
    format     = \raggedright\fontsize{10.5pt}{15.8pt}\selectfont\heiti\bfseries,
    aftername  = \hspace{0.6em},
    beforeskip = 2.5mm plus 0.8mm minus 0.4mm,
    afterskip  = 1.2mm plus 0.3mm minus 0.2mm,
  },
  contentsname = {目录},
}

%% 附录切换命令：\startappendix
\newcommand{\startappendix}{%
  \appendix
  \gx@inappendixtrue
  \ctexset{
    chapter = {
      name   = {附录~,},
      number = \Alph{chapter},
    }
  }%
  \renewcommand{\theequation}{\thechapter.\arabic{equation}}%
  \renewcommand{\thefigure}{\thechapter.\arabic{figure}}%
  \renewcommand{\thetable}{\thechapter.\arabic{table}}%
}

%% ----------------------------------------------------------------------------
%% 7. 页眉与页脚（严格模仿原书：单细横线页眉，无页脚，页码置于页眉外侧 · n ·）
%%    - 偶数页：左 "· 页码 ·"   右 "第 1 章  变 分 法"（或 "附录 A  数学附录"）
%%    - 奇数页：左 "1.2  变   分"（或 "习   题"）   右 "· 页码 ·"
%%    - 章首页（plain）：完全空白（empty）
%% ----------------------------------------------------------------------------
\newcommand{\gx@hdrfont}{\fontsize{9pt}{12pt}\selectfont\songti\mdseries}
\newcommand{\gx@hdrpage}{\gx@hdrfont $\cdot$\;\thepage\;$\cdot$}

\pagestyle{fancy}
\fancyhf{}
\renewcommand{\headrulewidth}{0.45pt}
\renewcommand{\footrulewidth}{0pt}

%% 定义 chaptermark 和 sectionmark
\renewcommand{\chaptermark}[1]{%
  \markboth{%
    \ifnum\c@secnumdepth>\m@ne
      \if@mainmatter
        \gx@chaplabel\hspace{0.8em}\gxspreadhdr{#1}%
      \else
        \gxspreadhdr{#1}%
      \fi
    \else
      \gxspreadhdr{#1}%
    \fi
  }{}%
}
\renewcommand{\sectionmark}[1]{%
  \markright{\thesection\hspace{0.7em}\gxspreadhdr{#1}}%
}

\fancyhead[LE]{\gx@hdrpage}
\fancyhead[RE]{\gx@hdrfont\leftmark}
\fancyhead[LO]{\gx@hdrfont\rightmark}
\fancyhead[RO]{\gx@hdrpage}

%% 重定义 plain 样式为完全空白（确保目录首页、章首页等不出现页码与页眉）
\fancypagestyle{plain}{%
  \fancyhf{}%
  \renewcommand{\headrulewidth}{0pt}%
  \renewcommand{\footrulewidth}{0pt}%
}

%% 用于双页均显示同一标题的前言/目录/绪论页眉样式
\newcommand{\gx@setuniformheader}[1]{%
  \markboth{\gxspreadhdr{#1}}{\gxspreadhdr{#1}}%
}

%% ----------------------------------------------------------------------------
%% 8. 目录样式（titletoc）
%%    - 前言：黑体，无引导点，无页码
%%    - 章/绪论：黑体 10.5pt，左顶格，带圆点引导线与常规罗马页码
%%    - 节/习题：宋体 10.5pt，左缩进 2em，带圆点引导线
%%    - 条：宋体 9pt，左缩进 4em，带圆点引导线，页码仍为 10.5pt 常规体
%% ----------------------------------------------------------------------------
\setcounter{tocdepth}{2}
\setcounter{secnumdepth}{2}

\newcommand{\gx@tocdots}{\titlerule*[0.45em]{$\cdot$}}

%% ctexbook 会在 toc 中写出 \numberline{第 1 章}，使用 \thecontentslabel 更自然对齐
\titlecontents{chapter}[0pt]
  {\addvspace{3.5pt}\fontsize{10.5pt}{15.5pt}\selectfont\heiti\bfseries}
  {\thecontentslabel\hspace{1.0em}}
  {}
  {\normalfont\songti\fontsize{10.5pt}{15.5pt}\selectfont\hspace{0.4em}\gx@tocdots\hspace{0.3em}\contentspage}

\titlecontents{section}[2.0em]
  {\addvspace{1.2pt}\fontsize{10.5pt}{15pt}\selectfont\songti\mdseries}
  {\thecontentslabel\hspace{0.8em}}
  {}
  {\hspace{0.4em}\gx@tocdots\hspace{0.3em}\contentspage}

\titlecontents{subsection}[4.0em]
  {\addvspace{0.6pt}\fontsize{9pt}{13.5pt}\selectfont\songti\mdseries}
  {\thecontentslabel\hspace{0.8em}}
  {}
  {\fontsize{10.5pt}{13.5pt}\selectfont\hspace{0.4em}\gx@tocdots\hspace{0.3em}\contentspage}

%% 重定义 \tableofcontents：首页 empty，后续页眉为 "目   录"
\renewcommand{\tableofcontents}{%
  \cleardoublepage
  \thispagestyle{empty}%
  \gx@setuniformheader{目录}%
  \vspace*{16mm}%
  {\centering\fontsize{16pt}{22pt}\selectfont\heiti\bfseries\gxspreadtitle{目录}\par}%
  \vspace{8mm}%
  \@starttoc{toc}%
  \cleardoublepage
}

%% ----------------------------------------------------------------------------
%% 9. 前置页环境：扉页、内容简介/版权页、前言、绪论
%% ----------------------------------------------------------------------------
\newcommand{\gx@series}{}
\newcommand{\gx@subtitle}{}
\newcommand{\gx@publisher}{科学出版社}
\newcommand{\gx@pubcity}{北\hspace{1em}京}
\newcommand{\gx@authorrole}{编著}

\newcommand{\bookseries}[1]{\renewcommand{\gx@series}{#1}}
\newcommand{\bookpublisher}[2]{\renewcommand{\gx@publisher}{#1}\renewcommand{\gx@pubcity}{#2}}
\newcommand{\authorrole}[1]{\renewcommand{\gx@authorrole}{#1}}

%% 扉页（模仿原书 p.2）
\newcommand{\maketitlepage}{%
  \pagenumbering{Alph}
  \begin{titlepage}
    \thispagestyle{empty}
    \centering
    \vspace*{26mm}
    \ifx\gx@series\@empty\else
      {\fontsize{12pt}{16pt}\selectfont\songti \gx@series\par}
      \vspace{14mm}
    \fi
    {\fontsize{26pt}{34pt}\selectfont\heiti\bfseries \@title\par}
    \vspace{14mm}
    {\fontsize{13pt}{18pt}\selectfont\songti \@author\hspace{0.8em}\gx@authorrole\par}
    \vfill
    {\fontsize{16pt}{22pt}\selectfont\kaishu \gx@publisher\par}
    \vspace{5mm}
    {\fontsize{12pt}{16pt}\selectfont\songti \gx@pubcity\par}
    \vspace*{16mm}
  \end{titlepage}
  \clearpage
}

%% 内容简介与版权信息页（模仿原书 p.3）
\newenvironment{bookinfopage}[1][内容简介]{%
  \clearpage
  \thispagestyle{empty}
  \vspace*{8mm}
  {\centering\fontsize{13pt}{18pt}\selectfont\heiti\gxspreadtitle{#1}\par}
  \vspace{4.5mm}
  \begingroup
  \fontsize{9.5pt}{14.5pt}\selectfont\songti
}{%
  \par\endgroup
  \clearpage
}

\newcommand{\cipblock}[2]{%
  \vspace{6mm}
  \noindent\rule{\textwidth}{0.5pt}\par
  \vspace{2mm}
  {\fontsize{8.8pt}{13pt}\selectfont
    \noindent{\heiti\bfseries 图书在版编目(CIP)数据}\par
    \vspace{1.5mm}
    \noindent #1\par
  }
  \vspace{1.5mm}
  \noindent\rule{\textwidth}{0.5pt}\par
  \vspace{2.5mm}
  {\centering\fontsize{8.5pt}{12.5pt}\selectfont #2\par}
}

%% 前言环境（模仿原书 p.4–p.6：罗马页码、首页无页眉、目录中仅列“前言”无点线无页码）
\newenvironment{preface}[1][前言]{%
  \cleardoublepage
  \pagenumbering{roman}
  \phantomsection
  \addtocontents{toc}{\protect\noindent{\fontsize{10.5pt}{15.5pt}\selectfont\heiti\bfseries #1}\protect\par\protect\addvspace{1.5pt}}%
  \thispagestyle{empty}
  \gx@setuniformheader{#1}
  \vspace*{16mm}
  {\centering\fontsize{16pt}{22pt}\selectfont\heiti\bfseries\gxspreadtitle{#1}\par}
  \vspace{8mm}
}{%
  \par\cleardoublepage
}

%% 前言落款（右对齐）
\newcommand{\prefacesignature}[2]{%
  \vspace{10mm}
  \begin{flushright}
    \begin{tabular}{@{}c@{}}
      #1 \\[2pt]
      #2
    \end{tabular}
    \hspace{6mm}
  \end{flushright}
}

%% 绪论（无编号章，阿拉伯页码从 1 开始，目录中以黑体+点线+页码列出）
\newcommand{\introchapter}[1][绪论]{%
  \mainmatter
  \clearpage
  \thispagestyle{empty}
  \phantomsection
  \addcontentsline{toc}{chapter}{#1}%
  \gx@setuniformheader{#1}%
  \vspace*{16mm}
  {\centering\fontsize{16pt}{22pt}\selectfont\heiti\bfseries\gxspreadtitle{#1}\par}
  \vspace{8mm}
  \@afterindenttrue\@afterheading
}

%% ----------------------------------------------------------------------------
%% 10. 例题环境（严格还原原书标志性的浅灰底纹 + 左上圆角深灰标题徽章 + 可跨页）
%%     用法：\begin{example}[一阶泛函导数] ... \end{example}
%% ----------------------------------------------------------------------------
\newcounter{gxexample}[chapter]
\renewcommand{\thegxexample}{\thechapter.\arabic{gxexample}}

\definecolor{gxExBg}{gray}{0.955}       % 实测约 black!4.5
\definecolor{gxExBadge}{gray}{0.77}     % 实测约 black!23
\definecolor{gxExRule}{gray}{0.84}      % 底部极细灰线

\newtcolorbox{gx@examplebox}[2][]{%
  enhanced,
  breakable,
  width=\textwidth,
  boxrule=0pt,
  frame hidden,
  colback=gxExBg,
  arc=0pt,
  outer arc=0pt,
  left=3.5mm,
  right=3.5mm,
  top=4.2mm,
  bottom=3.2mm,
  before skip=5mm plus 1.5mm minus 1mm,
  after skip=5mm plus 1.5mm minus 1mm,
  overlay unbroken and last={%
    \draw[gxExRule, line width=0.45pt] (frame.south west) -- (frame.south east);
  },
  attach boxed title to top left={xshift=3.5mm, yshift*=-\tcboxedtitleheight/2},
  boxed title style={
    enhanced,
    colback=gxExBadge,
    boxrule=0pt,
    frame hidden,
    arc=2pt,
    left=2.6mm,
    right=2.6mm,
    top=0.8mm,
    bottom=0.8mm,
  },
  coltitle=black,
  fonttitle=\fontsize{9.5pt}{12pt}\selectfont\heiti\bfseries,
  title={#2},
  before upper={%
    \fontsize{9.5pt}{14.5pt}\selectfont\lightheiti
    \setlength{\parindent}{2\ccwd}%
    \setlength{\parskip}{0pt}%
    \indent
  },
  #1
}

\NewDocumentEnvironment{example}{O{}}{%
  \refstepcounter{gxexample}%
  \ifstrempty{#1}{%
    \begin{gx@examplebox}{例~\thegxexample}%
  }{%
    \begin{gx@examplebox}{例~\thegxexample\hspace{0.6em}#1}%
  }%
}{%
  \end{gx@examplebox}%
}

%% ----------------------------------------------------------------------------
%% 11. 习题环境（严格模仿原书章末习题排版）
%%     用法：
%%     \begin{exercises}
%%       \exitem 题目内容...
%%       \begin{subex}
%%         \item 第一问...
%%         \item 第二问...
%%       \end{subex}
%%     \end{exercises}
%% ----------------------------------------------------------------------------
\newcounter{gxexercise}[chapter]
\renewcommand{\thegxexercise}{\thechapter.\arabic{gxexercise}}

\newenvironment{exercises}[1][习题]{%
  \par\addvspace{7mm plus 2mm minus 1mm}%
  \phantomsection
  \addcontentsline{toc}{section}{#1}%
  \markright{\gxspreadhdr{#1}}%
  {\centering\fontsize{14pt}{20pt}\selectfont\songti\mdseries\gxspreadtitle{#1}\par}%
  \vspace{3.5mm plus 0.8mm minus 0.5mm}%
  \begingroup
  \fontsize{9.5pt}{14.8pt}\selectfont\songti
  \setlength{\parindent}{2\ccwd}%
  \setlength{\parskip}{1.2pt plus 0.5pt}%
}{%
  \par\endgroup
}

\newcommand{\exitem}{%
  \par\refstepcounter{gxexercise}%
  \noindent\hspace{2\ccwd}\textbf{\thegxexercise}\hspace{0.7em}\ignorespaces
}

%% 习题子问 (1) (2) (3)：首行缩进 2em，折行左顶格（完全匹配原书 p.19–20）
\newlist{subex}{enumerate}{1}
\setlist[subex]{
  label=(\arabic*),
  leftmargin=0pt,
  labelindent=2\ccwd,
  itemindent=*,
  labelsep=0.5em,
  topsep=1.5pt,
  partopsep=0pt,
  itemsep=1pt,
  parsep=0pt,
  align=left,
}

%% ----------------------------------------------------------------------------
%% 12. 图表与三线表样式（图题/表题/图内文字/表内文字统一采用与正文一致的宋体，字号适中清晰）
%% ----------------------------------------------------------------------------
\renewcommand{\thefigure}{\thechapter.\arabic{figure}}
\renewcommand{\thetable}{\thechapter.\arabic{table}}

\DeclareCaptionLabelSeparator{gxquad}{\hspace{1em}}

\DeclareCaptionFont{gxsong}{\fontsize{10pt}{14pt}\selectfont\songti\mdseries}
\DeclareCaptionFont{gxsongbf}{\fontsize{10pt}{14pt}\selectfont\songti\bfseries}
\DeclareCaptionFont{gxsubfig}{\fontsize{9.5pt}{13pt}\selectfont\songti\mdseries}

\captionsetup[figure]{
  font          = gxsong,
  labelfont     = gxsong,
  textfont      = gxsong,
  labelsep      = gxquad,
  justification = centering,
  skip          = 6pt,
}
\captionsetup[subfigure]{
  font        = gxsubfig,
  labelformat = parens,
  skip        = 4pt,
}
\captionsetup[table]{
  font          = gxsongbf,
  labelfont     = gxsongbf,
  textfont      = gxsongbf,
  labelsep      = gxquad,
  justification = centering,
  position      = top,
  skip          = 5pt,
}

%% TikZ 图形默认文字与公式样式：统一采用 10pt 宋体（与正文同字体、字号清晰易读）
\tikzset{
  every picture/.append style={
    font=\fontsize{10pt}{14pt}\selectfont\songti
  }
}

%% 三线表线宽（顶底粗线 1.0pt，中线 0.45pt）
\setlength{\heavyrulewidth}{1.0pt}
\setlength{\lightrulewidth}{0.45pt}
\setlength{\abovetopsep}{0pt}
\setlength{\belowbottomsep}{0pt}
\renewcommand{\arraystretch}{1.35}

%% 便捷三线表字体命令（表头粗宋体、表身宋体，10pt 清晰展示中文与公式）
\newcommand{\gxth}[1]{{\fontsize{10pt}{14.5pt}\selectfont\songti\bfseries #1}}
\newcommand{\gxtablefont}{\fontsize{10pt}{14.5pt}\selectfont\songti}

%% ----------------------------------------------------------------------------
%% 13. 脚注样式（严格模仿原书：按页重新编号、带圈数字 ①②③、0.4\textwidth 分隔线、首行缩进 2em）
%% ----------------------------------------------------------------------------
\zmakeperpage{footnote}
\interfootnotelinepenalty=10000

\newcommand{\gx@circlednum}[1]{%
  \ifcase#1\or
    ①\or ②\or ③\or ④\or ⑤\or ⑥\or ⑦\or ⑧\or ⑨\or ⑩\or
    ⑪\or ⑫\or ⑬\or ⑭\or ⑮\or ⑯\or ⑰\or ⑱\or ⑲\or ⑳%
  \else
    (#1)%
  \fi
}
\renewcommand{\thefootnote}{\gx@circlednum{\value{footnote}}}

%% 脚注分隔线：左对齐，长度 0.4\textwidth，线宽 0.4pt
\renewcommand{\footnoterule}{%
  \kern-3pt
  \hrule width 0.4\textwidth height 0.4pt
  \kern 4pt
}

%% 脚注正文：7.5pt 宋体，首行缩进 2em，带圈数字正常字号（不上标），折行顶格
\renewcommand{\@makefntext}[1]{%
  \fontsize{7.5pt}{11.2pt}\selectfont\songti
  \parindent 2\ccwd
  \noindent\hspace{2\ccwd}\@thefnmark\hspace{0.35em}#1%
}

%% 正文中的脚注标记：上标带圈数字
\renewcommand{\@makefnmark}{%
  \hbox{\@textsuperscript{\fontsize{6.5pt}{8pt}\selectfont\songti\@thefnmark}}%
}

%% ----------------------------------------------------------------------------
%% 14. 数学排版与原书特色宏（GB/T 3102 规范 + 框选核心公式）
%% ----------------------------------------------------------------------------
\numberwithin{equation}{chapter}

%% 公式上下间距微调（更贴合原书疏朗清雅的视觉节奏）
\AtBeginDocument{%
  \setlength{\abovedisplayskip}{8pt plus 2pt minus 2pt}%
  \setlength{\belowdisplayskip}{8pt plus 2pt minus 2pt}%
  \setlength{\abovedisplayshortskip}{5pt plus 2pt minus 1pt}%
  \setlength{\belowdisplayshortskip}{5pt plus 2pt minus 1pt}%
}

%% 常用物理与分析力学符号（符合原书直立体算符与粗斜体矢量规范）
\newcommand{\dd}{\mathrm{d}}                    % 直立微分算符 d
\newcommand{\ee}{\mathrm{e}}                    % 自然常数 e
\newcommand{\ii}{\mathrm{i}}                    % 虚数单位 i
\newcommand{\TT}{\mathrm{T}}                    % 转置符号 T
\newcommand{\var}{\updelta}                     % 直立变分算符 δ
\newcommand{\upi}{\uppi}                        % 直立圆周率 π
\newcommand{\vv}[1]{\boldsymbol{#1}}            % 粗斜体矢量/矩阵
\newcommand{\dv}[2]{\frac{\dd #1}{\dd #2}}      % 全导数
\newcommand{\pdv}[2]{\frac{\partial #1}{\partial #2}} % 偏导数
\newcommand{\fdv}[2]{\frac{\var #1}{\var #2}}   % 泛函导数 δS/δf

%% 框选核心公式（原书标志性细黑实线矩形框，编号与标点位于框外）
\setlength{\fboxrule}{0.45pt}
\setlength{\fboxsep}{4.5pt}
\newcommand{\keyeq}[1]{\boxed{#1}}

%% 多行对齐公式整体加框环境（模仿原书式 (5.62)）
\newenvironment{keyalign}{%
  \empheq[box=\fbox]{align}%
}{%
  \endempheq
}
\newenvironment{keyalign*}{%
  \empheq[box=\fbox]{align*}%
}{%
  \endempheq
}

%% ----------------------------------------------------------------------------
%% 15. 超链接与 PDF 书签配置（默认纯黑印刷风格，可由 colorlinks=true 开启彩色）
%% ----------------------------------------------------------------------------
\ExplSyntaxOn
\bool_if:NTF \l_gaoxian_colorlinks_bool
  {
    \hypersetup{
      colorlinks = true,
      linkcolor  = blue!60!black,
      citecolor  = green!45!black,
      urlcolor   = blue!70!black,
      bookmarksnumbered = true,
      bookmarksopen     = true,
      plainpages        = false,
    }
  }
  {
    \hypersetup{
      hidelinks,
      bookmarksnumbered = true,
      bookmarksopen     = true,
      plainpages        = false,
    }
  }
\ExplSyntaxOff

\endinput
