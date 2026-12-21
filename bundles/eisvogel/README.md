# Eisvogel · TeX Index

Pascal Wagler and John MacFarlane · [Eisvogel](https://github.com/Wandmalfarbe/pandoc-latex-template/tree/93cc5b8e08c658da012d7609491ae72b1aff72fc) · BSD-3-Clause · [LICENSE](LICENSE)

需 Pandoc 和 TeX 发行版。保留 Markdown 源与分文件模板，部分图片、字体及背景改用示例资源。特殊字体演示需要自行安装相应字体。

这些文件是适配版，请按所在机构的最新要求核对。先审阅文件，在隔离环境中进入对应子目录执行命令。有交叉引用时请重复运行，参考文献可能还需 Biber 或 BibTeX。保留相邻的 packages 目录（如有）。

## Eisvogel · 基础技术文档

[basic-example/document.md](basic-example/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--basic-example) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 学术演示

[beamer/document.md](beamer/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--beamer) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t beamer --template=../packages/eisvogel.beamer -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · Moloch 演示主题

[beamer-theme-moloch/document.md](beamer-theme-moloch/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--beamer-theme-moloch) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t beamer --template=../packages/eisvogel.beamer -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 书籍排版

[book/document.md](book/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--book) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex --top-level-division=chapter && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · boxes with pandoc latex environment and awesomebox

[boxes-with-pandoc-latex-environment-and-awesomebox/document.md](boxes-with-pandoc-latex-environment-and-awesomebox/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--boxes-with-pandoc-latex-environment-and-awesomebox) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · boxes with pandoc latex environment and tcolorbox

[boxes-with-pandoc-latex-environment-and-tcolorbox/document.md](boxes-with-pandoc-latex-environment-and-tcolorbox/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--boxes-with-pandoc-latex-environment-and-tcolorbox) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 代码清单

[code-blocks-listings/document.md](code-blocks-listings/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--code-blocks-listings) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex --listings && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 代码高亮

[code-blocks-without-listings/document.md](code-blocks-without-listings/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--code-blocks-without-listings) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 分栏排版

[columns/document.md](columns/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--columns) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · font emoji noto color emoji

[font-emoji-noto-color-emoji/document.md](font-emoji-noto-color-emoji/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--font-emoji-noto-color-emoji) · XeLaTeX · NEEDS_SETUP

尚未通过编译验证，请先核对依赖。

## Eisvogel · font emoji openmoji

[font-emoji-openmoji/document.md](font-emoji-openmoji/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--font-emoji-openmoji) · XeLaTeX · NEEDS_SETUP

尚未通过编译验证，请先核对依赖。

## Eisvogel · font unicode font fallback

[font-unicode-font-fallback/document.md](font-unicode-font-fallback/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--font-unicode-font-fallback) · XeLaTeX · NEEDS_SETUP

尚未通过编译验证，请先核对依赖。

## Eisvogel · 提示与警告框

[github-alerts/document.md](github-alerts/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--github-alerts) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 页眉与页脚

[header-and-footer/document.md](header-and-footer/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--header-and-footer) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 图表与表格

[images-and-tables/document.md](images-and-tables/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--images-and-tables) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · landscape koma script

[landscape-koma-script/document.md](landscape-koma-script/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--landscape-koma-script) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · landscape lscape

[landscape-lscape/document.md](landscape-lscape/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--landscape-lscape) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · landscape pdflscape

[landscape-pdflscape/document.md](landscape-pdflscape/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--landscape-pdflscape) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 中文技术报告

[language-chinese/document.md](language-chinese/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--language-chinese) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex -V CJKmainfont=FandolSong-Regular.otf && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 德文报告

[language-german/document.md](language-german/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--language-german) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 日文报告

[language-japanese/document.md](language-japanese/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--language-japanese) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 页面背景

[page-background/document.md](page-background/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--page-background) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 自动目录

[table-of-contents/document.md](table-of-contents/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--table-of-contents) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 背景图封面

[title-page-background/document.md](title-page-background/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--title-page-background) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 自定义封面

[title-page-custom/document.md](title-page-custom/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--title-page-custom) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 默认封面

[title-page-default/document.md](title-page-default/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--title-page-default) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 绿色封面

[title-page-green/document.md](title-page-green/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--title-page-green) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 标志占位封面

[title-page-logo/document.md](title-page-logo/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--title-page-logo) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 双面排版

[twoside/document.md](twoside/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--twoside) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```

## Eisvogel · 水印报告

[watermark/document.md](watermark/document.md) · [详情](https://suiyuemenghen.github.io/latex-templates-hub/?id=eisvogel--watermark) · XeLaTeX · OK

```sh
pandoc document.md --from=markdown -t latex --template=../packages/eisvogel.latex -o paper.tex && TEXINPUTS="../packages//:" xelatex -no-shell-escape -halt-on-error paper.tex
```
