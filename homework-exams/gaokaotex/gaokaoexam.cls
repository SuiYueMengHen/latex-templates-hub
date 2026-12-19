\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{gaokaoexam}[2026/07/15 v1.0 Chinese examination templates]

\newif\ifGKAthree
\newif\ifGKanswersheet
\newif\ifGKBversion
\GKAthreefalse
\GKanswersheetfalse
\GKBversionfalse
\DeclareOption{a3paper}{\GKAthreetrue}
\DeclareOption{a4paper}{\GKAthreefalse}
\DeclareOption{answersheet}{\GKanswersheettrue}
\DeclareOption{questionpaper}{\GKanswersheetfalse}
\DeclareOption*{\PassOptionsToClass{\CurrentOption}{ctexart}}
\ProcessOptions\relax

\LoadClass[UTF8,fontset=fandol,zihao=-4]{ctexart}
\RequirePackage{geometry}
\ifGKAthree
  \geometry{paper=a3paper,landscape,left=27mm,right=14mm,top=15mm,bottom=16mm,
    headheight=14pt,headsep=5mm,footskip=8mm,columnsep=12mm}
\else
  \geometry{paper=a4paper,portrait,left=27mm,right=16mm,top=17mm,bottom=17mm,
    headheight=14pt,headsep=5mm,footskip=9mm}
\fi

\RequirePackage{amsmath,amssymb,mathtools}
\RequirePackage{array,booktabs,tabularx,multicol,enumitem}
\RequirePackage{fancyhdr,lastpage}
\RequirePackage{tikz}
\RequirePackage[most]{tcolorbox}
\RequirePackage{eso-pic}
\RequirePackage{xparse}
\RequirePackage{etoolbox}
\RequirePackage{zref-abspage}
\usetikzlibrary{calc,positioning,shapes.geometric}

% Portable Song/Hei/Kai faces supplied by ctex's Fandol font set.
\newcommand{\gkkai}{\kaishu}

\definecolor{GKgray}{gray}{0.35}
\definecolor{GKlight}{gray}{0.94}
\setlength{\parindent}{2em}
\setlength{\parskip}{0pt}
\linespread{1.22}
\setlist{nosep,leftmargin=2.2em,labelsep=.6em}
\setlist[enumerate,1]{label=\arabic*．,ref=\arabic*}
\setlist[enumerate,2]{label=(\arabic*),ref=\theenumi(\arabic*)}

\newcommand{\GKschool}{某某中学}
\newcommand{\GKyear}{2026}
\newcommand{\GKexamname}{普通高等学校招生全国统一考试模拟考试}
\newcommand{\GKsubject}{数学}
\newcommand{\GKduration}{120分钟}
\newcommand{\GKtotalscore}{150分}
\newcommand{\GKpapername}{试卷}
\newcommand{\GKclassification}{绝密\,$\bigstar$\,启用前}
\newcommand{\GKpapertype}{试卷类型：A}
\newcommand{\GKanswerversion}{A}
\newcommand{\GKsetmeta}[6]{%
  \renewcommand{\GKschool}{#1}%
  \renewcommand{\GKyear}{#2}%
  \renewcommand{\GKexamname}{#3}%
  \renewcommand{\GKsubject}{#4}%
  \renewcommand{\GKduration}{#5}%
  \renewcommand{\GKtotalscore}{#6}}
\newcommand{\GKsetpaperlabels}[2]{%
  \renewcommand{\GKclassification}{#1}%
  \renewcommand{\GKpapertype}{#2}}
\newcommand{\GKsetanswerversion}[1]{%
  \renewcommand{\GKanswerversion}{#1}%
  \ifstrequal{#1}{B}{\GKBversiontrue}{\GKBversionfalse}%
  \renewcommand{\GKpapertype}{答题卡类型：#1}}

\pagestyle{fancy}
\fancyhf{}
\fancyhead[C]{\small\rmfamily\bfseries \GKyear 年\GKexamname\quad\GKsubject\GKpapername}
\fancyfoot[C]{\small 第 \thepage\ 页\quad 共 \pageref*{LastPage} 页}
\renewcommand{\headrulewidth}{0.4pt}
\renewcommand{\footrulewidth}{0pt}

% A visible binding/sealing strip. Keep all content to its right.
\newcommand{\GKsealtext}{学校：\underline{\hspace{18mm}}\quad 班级：\underline{\hspace{14mm}}\quad 姓名：\underline{\hspace{14mm}}\quad 准考证号：\underline{\hspace{25mm}}}
\AddToShipoutPictureFG{%
  \begin{tikzpicture}[remember picture,overlay]
    \draw[densely dashed,line width=.45pt]
      ($(current page.north west)+(16mm,-7mm)$) --
      ($(current page.south west)+(16mm,7mm)$);
    \node[rotate=90,font=\small\sffamily,text=GKgray]
      at ($(current page.west)+(8mm,0)$) {密封线内不要答题\quad\GKsealtext};
  \end{tikzpicture}}

\newcommand{\GKtitle}{%
  \noindent\begin{tabularx}{\linewidth}{@{}>{\raggedright\arraybackslash}X>{\raggedleft\arraybackslash}X@{}}
    {\rmfamily\bfseries\small \GKclassification} &
    {\rmfamily\bfseries\small \GKpapertype}
  \end{tabularx}\par
  \vspace{1mm}
  \begin{center}
    {\rmfamily\bfseries\zihao{3} \GKyear 年\GKexamname\par}
    \vspace{2mm}
    {\rmfamily\bfseries\zihao{2} \GKsubject\GKpapername\par}
    \vspace{2mm}
    {\zihao{-4} 考试时间：\GKduration\qquad 满分：\GKtotalscore\par}
  \end{center}
  \vspace{1mm}\hrule height .8pt\vspace{1mm}\hrule height .3pt\vspace{3mm}}

\newenvironment{GKnotice}{%
  \begin{tcolorbox}[enhanced,breakable,colback=white,colframe=black,
    boxrule=.45pt,arc=0pt,left=2mm,right=2mm,top=1.5mm,bottom=1.5mm,
    title={\rmfamily\bfseries 注意事项},fonttitle=\normalsize,
    colbacktitle=GKlight,coltitle=black,attach boxed title to top center={yshift=-2mm},
    boxed title style={boxrule=.45pt,arc=0pt}]\gkkai\small
}{\end{tcolorbox}}

\newcommand{\GKsection}[3]{%
  \refstepcounter{section}%
  \par\addvspace{1.2ex}\noindent
  {\rmfamily\bfseries \chinese{section}、#1（共 #2 题，共 #3 分）}\par\nobreak
  \smallskip}
\newcommand{\GKsubsection}[1]{%
  \par\addvspace{.8ex}\noindent{\rmfamily\bfseries #1}\par\nobreak\smallskip}

\newcounter{GKquestion}
\NewDocumentCommand{\question}{O{} O{0pt} m}{%
  \refstepcounter{GKquestion}\par\addvspace{.65ex}\noindent
  \textbf{\theGKquestion．}\ifstrempty{#1}{}{（#1分）}#3\par
  \ifdim#2>0pt\vspace{#2}\fi}
\newcommand{\choices}[4]{%
  \noindent\begin{tabularx}{\linewidth}{@{}*{4}{>{\raggedright\arraybackslash}X}@{}}
    A．#1 & B．#2 & C．#3 & D．#4
  \end{tabularx}}
\newcommand{\twochoices}[4]{%
  \noindent\begin{tabularx}{\linewidth}{@{}*{2}{>{\raggedright\arraybackslash}X}@{}}
    A．#1 & B．#2\\ C．#3 & D．#4
  \end{tabularx}}
\NewDocumentCommand{\answerlines}{O{3}}{%
  \par\begingroup\count255=0
  \loop\ifnum\count255<#1
    \vspace{7mm}\noindent\rule{\linewidth}{.35pt}\par\advance\count255 by 1
  \repeat\endgroup\par}

% Semantic question-type environments. The last optional argument replaces
% the default instruction, so each subject can customise its wording.
\NewDocumentEnvironment{singlechoice}{O{单项选择题} m m O{在每小题给出的四个选项中，只有一项符合题目要求。}}{%
  \GKsection{#1}{#2}{#3}#4\par\smallskip}{\par}
\NewDocumentEnvironment{multiplechoice}{O{多项选择题} m m O{在每小题给出的四个选项中，有多项符合题目要求。全部选对得满分，部分选对得部分分，有选错的得零分。}}{%
  \GKsection{#1}{#2}{#3}#4\par\smallskip}{\par}
\NewDocumentEnvironment{fillin}{O{填空题} m m O{请将答案填写在题中横线上。}}{%
  \GKsection{#1}{#2}{#3}#4\par\smallskip}{\par}
\NewDocumentEnvironment{shortanswer}{O{解答题} m m O{解答应写出必要的文字说明、证明过程或演算步骤。}}{%
  \GKsection{#1}{#2}{#3}#4\par\smallskip}{\par}

\NewDocumentCommand{\blank}{O{22mm}}{\underline{\hspace{#1}}}
\NewDocumentCommand{\bigquestion}{O{} O{32mm} m}{%
  \question[#1]{#3}\par\vspace{#2}}
\NewDocumentCommand{\customquestion}{O{} O{0pt} m}{%
  \question[#1][#2]{#3}}

\newenvironment{GKcolumns}{%
  \ifGKAthree
    \begin{multicols*}{2}%
    \raggedcolumns
  \else\relax\fi
}{\ifGKAthree\end{multicols*}\else\relax\fi}

% ---------- Answer-sheet primitives ----------
\newcommand{\GKregmarks}{%
  \AddToShipoutPictureFG{\begin{tikzpicture}[remember picture,overlay]
    \node[fill=black,minimum width=5mm,minimum height=2mm,inner sep=0pt]
      at ($(current page.north west)+(21mm,-8mm)$) {};
    \node[fill=black,minimum width=5mm,minimum height=2mm,inner sep=0pt]
      at ($(current page.north east)+(-8mm,-8mm)$) {};
    \node[fill=black,minimum width=5mm,minimum height=2mm,inner sep=0pt]
      at ($(current page.south west)+(21mm,8mm)$) {};
    \node[fill=black,minimum width=5mm,minimum height=2mm,inner sep=0pt]
      at ($(current page.south east)+(-8mm,8mm)$) {};
  \end{tikzpicture}}}
\newcommand{\GKbarcode}{%
  \begin{tikzpicture}[x=1mm,y=1mm,baseline=(current bounding box.center)]
    \draw (0,0) rectangle (48,18);
    \foreach \x in {3,5,8,9,13,16,18,22,23,27,31,33,37,40,41,45}
      \fill (\x,3) rectangle +(0.7,11);
    \node[font=\scriptsize] at (24,1.5) {条形码粘贴区};
  \end{tikzpicture}}
\newcommand{\GKbubble}[1]{%
  \tikz[baseline=-.45ex,x=1mm,y=1mm]{%
    \path[use as bounding box] (0,0) rectangle (5.2,3.6);
    \draw[line width=.4pt] (0.8,0) -- (0,0) -- (0,3.6) -- (0.8,3.6);
    \draw[line width=.4pt] (4.4,0) -- (5.2,0) -- (5.2,3.6) -- (4.4,3.6);
    \node[anchor=center,minimum width=5.2mm,minimum height=3.6mm,
      inner sep=0pt,outer sep=0pt,text height=1.7mm,text depth=0pt,
      font=\scriptsize\sffamily] at (2.6,1.8) {#1};}}
\newcommand{\GKfilledbubble}[1]{%
  \tikz[baseline=-.45ex,x=1mm,y=1mm]{%
    \path[use as bounding box] (0,0) rectangle (5.2,3.6);
    \fill (0.55,0.35) rectangle (4.65,3.25);
    \draw[line width=.4pt] (0.8,0) -- (0,0) -- (0,3.6) -- (0.8,3.6);
    \draw[line width=.4pt] (4.4,0) -- (5.2,0) -- (5.2,3.6) -- (4.4,3.6);
    \node[anchor=center,minimum width=5.2mm,minimum height=3.6mm,
      inner sep=0pt,outer sep=0pt,text height=1.7mm,text depth=0pt,
      font=\scriptsize\sffamily,text=white] at (2.6,1.8) {#1};}}
\newcommand{\GKchoiceitem}[1]{%
  \makebox[5.5mm][r]{#1\hspace{.8mm}}%
  \raisebox{-1.2mm}{\GKbubble{A}}\hspace{.55mm}%
  \raisebox{-1.2mm}{\GKbubble{B}}\hspace{.55mm}%
  \raisebox{-1.2mm}{\GKbubble{C}}\hspace{.55mm}%
  \raisebox{-1.2mm}{\GKbubble{D}}}
\newcommand{\GKchoiceitemB}[1]{%
  \begin{tabular}[t]{@{}c@{}}
    \makebox[5.2mm][c]{#1}\\[-.2mm]
    \GKbubble{A}\\[-.1mm]\GKbubble{B}\\[-.1mm]\GKbubble{C}\\[-.1mm]\GKbubble{D}
  \end{tabular}}
\NewDocumentCommand{\GKchoicegrid}{m m}{%
  \begin{tcolorbox}[colback=white,colframe=black,boxrule=.55pt,arc=0pt,
    title={\rmfamily\bfseries 选择题答题区（\GKanswerversion 卷）},colbacktitle=GKlight,coltitle=black,
    fonttitle=\normalsize,left=2mm,right=2mm,top=1.5mm,bottom=1.5mm]
    \noindent
    \ifGKBversion
      % B: vertical A--D inside each item; 12-item rows grouped 4+4+4.
      \begin{tikzpicture}[x=1mm,y=1mm]
        \foreach \n [count=\i from 0] in {#1,...,#2}{%
          \pgfmathtruncatemacro{\GKgridcol}{mod(\i,12)}%
          \pgfmathtruncatemacro{\GKgridrow}{floor(\i/12)}%
          \pgfmathtruncatemacro{\GKcolgroup}{floor(\GKgridcol/4)}%
          \pgfmathsetmacro{\GKgridx}{12*\GKgridcol + 5*\GKcolgroup}%
          \pgfmathsetmacro{\GKgridy}{-30*\GKgridrow}%
          \node[anchor=north west,inner sep=0pt] at (\GKgridx,\GKgridy)
            {\GKchoiceitemB{\n}};}
      \end{tikzpicture}
    \else
      % A: horizontal A--D; questions run downward in groups of four,
      % then continue at the top of the next column (1--4, 5--8, ...).
      \begin{tikzpicture}[x=1mm,y=1mm]
        \foreach \n [count=\i from 0] in {#1,...,#2}{%
          \pgfmathtruncatemacro{\GKgridcol}{floor(\i/4)}%
          \pgfmathtruncatemacro{\GKgridrow}{mod(\i,4)}%
          \pgfmathsetmacro{\GKgridx}{31*\GKgridcol}%
          \pgfmathsetmacro{\GKgridy}{-8.2*\GKgridrow}%
          \node[anchor=north west,inner sep=0pt] at (\GKgridx,\GKgridy)
            {\GKchoiceitem{\n}};}
      \end{tikzpicture}
    \fi
  \end{tcolorbox}}
\NewDocumentCommand{\GKanswerbox}{m m O{48mm}}{%
  \begin{tcolorbox}[enhanced,breakable,height=#3,colback=white,colframe=black,
    boxrule=.55pt,arc=0pt,left=8mm,right=2mm,top=5mm,bottom=2mm,
    overlay unbroken and first={\node[anchor=north west,fill=GKlight,
      minimum width=7mm,minimum height=8mm,font=\rmfamily\bfseries]
      at (frame.north west) {#1};},
    title={\rmfamily\bfseries #2},colbacktitle=white,coltitle=black,
    fonttitle=\normalsize,attach title to upper={\par\smallskip}]
  \end{tcolorbox}}

\AtBeginDocument{%
  \ifGKanswersheet
    \renewcommand{\GKpapername}{答题卡}%
    \setlength{\parindent}{0pt}\GKregmarks
  \fi}
