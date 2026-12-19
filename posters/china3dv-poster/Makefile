.PHONY: all pdf png show clean

MAIN       := main
UNAME_S    := $(shell uname -s)
PNG_DPI    ?= 300
CLEAN_EXTS := \
	pdf \
	aux \
	bbl \
	blg \
	brf \
	fdb_latexmk \
	fls \
	log \
	lof \
	lot \
	nlo \
	out \
	ptc \
	synctex.gz \
	toc \
	nav \
	snm

ifeq ($(UNAME_S),Darwin)
	ifneq ($(shell command -v sips 2>/dev/null),)
		PNG_CMD := sips -s format png $(MAIN).pdf --out $(MAIN).png >/dev/null
	else ifneq ($(shell command -v pdftoppm 2>/dev/null),)
		PNG_CMD := pdftoppm -png -singlefile -r $(PNG_DPI) $(MAIN).pdf $(MAIN)
	else ifneq ($(shell command -v magick 2>/dev/null),)
		PNG_CMD := magick -density $(PNG_DPI) $(MAIN).pdf[0] -background white -alpha remove -alpha off $(MAIN).png
	else ifneq ($(shell command -v gs 2>/dev/null),)
		PNG_CMD := gs -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pngalpha -r$(PNG_DPI) -sOutputFile=$(MAIN).png $(MAIN).pdf
	endif
else
	ifneq ($(shell command -v pdftoppm 2>/dev/null),)
		PNG_CMD := pdftoppm -png -singlefile -r $(PNG_DPI) $(MAIN).pdf $(MAIN)
	else ifneq ($(shell command -v magick 2>/dev/null),)
		PNG_CMD := magick -density $(PNG_DPI) $(MAIN).pdf[0] -background white -alpha remove -alpha off $(MAIN).png
	else ifneq ($(shell command -v gs 2>/dev/null),)
		PNG_CMD := gs -dSAFER -dBATCH -dNOPAUSE -sDEVICE=pngalpha -r$(PNG_DPI) -sOutputFile=$(MAIN).png $(MAIN).pdf
	endif
endif

ifeq ($(UNAME_S),Linux)
	ifneq ($(WSL_DISTRO_NAME),)
		SHOW_CMD := nohup wslview $(MAIN).pdf &
	else ifneq ($(shell command -v evince 2>/dev/null),)
		SHOW_CMD := nohup evince $(MAIN).pdf &
	endif
endif
ifeq ($(UNAME_S),Darwin)
	SHOW_CMD := nohup open $(MAIN).pdf &
endif

all: pdf

pdf: main

png: pdf
ifdef PNG_CMD
	$(PNG_CMD)
else
	@echo "No PDF-to-PNG converter found."
	@echo "Install one of: pdftoppm (Poppler), ImageMagick (magick), Ghostscript (gs), or sips on macOS."
	@exit 1
endif

# Build PDF and open in the system viewer
show: pdf
ifdef SHOW_CMD
	$(SHOW_CMD)
else
	@echo "No PDF viewer command configured for this platform."
	@exit 1
endif

%.tex: %.raw
	./raw2tex $< > $@

%.tex: %.dat
	./dat2tex $< > $@

main: $(MAIN).tex
	latexmk -synctex=1 -interaction=nonstopmode -file-line-error -pdf -f $(MAIN).tex

clean:
	latexmk -c
	for ext in $(CLEAN_EXTS); do \
		rm -f $(MAIN).$$ext; \
	done
	rm -f $(MAIN).png
