# Alcyone LaTeX Rebuttal Starter (Free MIT Edition)

[![Open in Overleaf](https://img.shields.io/badge/Open%20in-Overleaf-47A141?logo=overleaf&logoColor=white)](https://www.overleaf.com/docs?snip_uri=https://raw.githubusercontent.com/alcyonecraft/latex-rebuttal-starter/main/rebuttal_starter.tex)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24644471.svg)](https://doi.org/10.5281/zenodo.24644471)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

Clean, zero-blue LaTeX point-by-point peer-review response letter template built for SCI journals and top-conference major revisions. Compiles out of the box on **Overleaf (`pdfLaTeX`)** and local TeX Live with **zero fragile third-party packages**.

![LaTeX Rebuttal Preview](assets/A6_preview_pages.png)

## Why Researchers Use This Template

- **1-Click Overleaf Launch**: Click **Open in Overleaf** above to start editing immediately without installing LaTeX locally.
- **Editor Summary Table First**: Opens with a crisp `booktabs` three-line summary table mapping every comment ID (`E-C1`, `R1-C1`, `R2-C1`) to the exact section/table changed—letting handling editors verify revisions in 15 seconds.
- **Neutral-Gray Reviewer Boxes (Zero Extra Dependencies)**: Clean left-accented shaded boxes built with standard `xcolor` + `colortbl` (no `framed.sty` or `tcolorbox` build errors).
- **One-Line Diff Highlighting**: `\revdiff{...}` renders revised manuscript excerpts in dark brick red (`#9E2A2B`) while keeping hyperlinks uncolored (`hidelinks`).

## Included in This Free MIT Starter

- `rebuttal_starter.tex` — Complete, self-contained peer-review response letter template with Editor, Reviewer 1, and Reviewer 2 blocks.
- `rebuttal_starter.pdf` — Pre-compiled reference PDF.

## Quickstart

### Option 1: Overleaf (Recommended, 1 Click)
Click **[Open in Overleaf](https://www.overleaf.com/docs?snip_uri=https://raw.githubusercontent.com/alcyonecraft/latex-rebuttal-starter/main/rebuttal_starter.tex)**.

### Option 2: Local Compile
```bash
pdflatex rebuttal_starter.tex
```

## Companion Free Tools & Full Suite

- **Free Offline Pre-Submission QA Tools** (7 pt font check, BibTeX retraction audit, CSV to `booktabs`, De-AI linter): https://alcyonecraft.github.io/tools.html
- **Full `alcyone_rebuttal.cls` Class** (automatic `E-C#` / `R#-C#` counters, multi-round tracking & `latexdiff` clean-compile guide): https://alcyonecraft.gumroad.com/l/latex-rebuttal-template
- **Complete 7-in-1 Researcher Suite**: https://alcyonecraft.gumroad.com/l/complete-researcher-suite (code `GITHUB20` for 20% off)
