%
% msca-pf.cls
% Usage: \documentclass{msca-pf}
%

\NeedsTeXFormat{LaTeX2e}
\ProvidesClass{msca-pf}[2026/03/27 MSCA Postdoctoral Fellowships Application Form v5.0]

\LoadClass[12pt,a4paper]{article}

% ============================================
% Packages
% ============================================
\RequirePackage[fontsize=11bp]{fontsize}
\RequirePackage{amsmath}
\RequirePackage{graphicx}
\RequirePackage[left=15mm,right=15mm,top=28mm,bottom=25mm]{geometry}
\RequirePackage{txfonts}
\RequirePackage{xcolor}
\RequirePackage{setspace}
\RequirePackage{fancyhdr}
\RequirePackage{mdframed}
\RequirePackage[utf8]{inputenc}
\RequirePackage{layout}
\RequirePackage{enumerate}
\RequirePackage{enumitem}
\RequirePackage{booktabs}
\RequirePackage{colortbl}
\RequirePackage{soul}
\RequirePackage{url}
\RequirePackage{longtable}
\RequirePackage{wrapfig}
\RequirePackage{array}
\RequirePackage{amssymb}
\RequirePackage{lastpage}
\RequirePackage{tabularray}

% ============================================
% Custom Commands
% ============================================
\newcommand{\checkbox}[1]{%
  \ifnum#1=1
    \makebox[0pt][l]{\raisebox{0.15ex}{\hspace{0.1em}$\checkmark$}}%
  \fi
  $\square$
}

\newcommand{\header}[3]{\noindent {\fontsize{14}{0}\textbf{#1\quad #2}} \textcolor{lightgray}{\fontsize{9}{0}{}}}

\newcommand{\headersmall}[3]{\noindent {\fontsize{12}{0}\textit{\textbf{#1\quad #2}}} \textcolor{lightgray}{\fontsize{9}{0}{}}}

\newcommand{\headersmalltwo}[2]{\noindent {\fontsize{12}{0}\textit{\textbf{#1\quad #2}}} }

% ============================================
% Custom Column Types
% ============================================
\newcolumntype{L}{>{\raggedleft}p{0.22\textwidth}} 
\newcolumntype{R}{p{0.72\textwidth}}
\newcommand\VRule{\color{gray}\vrule width 0.5pt}

\newcolumntype{I}{>{\raggedleft}p{0.12\textwidth}} 
\newcolumntype{D}{p{0.82\textwidth}}
\newcolumntype{P}[1]{>{\centering\arraybackslash}p{#1}}

% ============================================
% Page Layout
% ============================================
\setlength{\footskip}{4.4pt}

% ============================================
% Page Style
% ============================================
\pagestyle{fancy}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[C]{\vspace{-2mm}
\begin{mdframed}[backgroundcolor=gray!40]
\begin{center}{\small Part B page \thepage\;of\;\pageref{LastPage}}\end{center}
\end{mdframed}}

\fancyhead[L]{\textcolor{black}{\fontsize{8.05}{0}{\textbf{\normalfont Call: HORIZON-MSCA-2025-PF-01: MSCA Postdoctoral Fellowships 2026}}} \\ \vspace{-5pt}\begin{flushright}  \textcolor{gray}{\fontsize{8.05}{0}{\textbf{\normalfont EU Grants: Application form (HE MSCA PF): V5.0 – 27.03.2026}}}\end{flushright} }

% ============================================
% Underline Depth
% ============================================
\setuldepth{Berlin}