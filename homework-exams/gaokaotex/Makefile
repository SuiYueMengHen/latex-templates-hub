TEX := exam-a3 exam-a4 answer-a3 answer-a4 answer-a3-b answer-a4-b

.PHONY: all clean
all: $(TEX:%=build/%.pdf)

build/%.pdf: %.tex gaokaoexam.cls exam-content.tex answer-a3-content.tex answer-a4-content.tex | build
	latexmk -xelatex -outdir=build $<

build:
	mkdir -p build

clean:
	latexmk -C -outdir=build
