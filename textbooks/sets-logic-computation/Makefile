.PHONY: all screen print cover FORCE
.NOTPARALLEL:
all: screen print cover

screen: slc-screen-jv.pdf
slc-screen-jv.pdf: slc-screen.tex FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<

print: slc-print-jv.pdf
slc-print-jv.pdf: slc-print.tex FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<

cover: slc-print-cover-jv.pdf
slc-print-cover-jv.pdf: slc-print-cover.tex slc-print-jv.pdf FORCE
	latexmk -r ../../latexmkrc -halt-on-error -file-line-error $<
FORCE:

PANDOC ?= pandoc
INDEX_TEMPLATE ?= ../../../../misc/index-template.html
index.html: README.md $(wildcard $(INDEX_TEMPLATE)) FORCE
	$(PANDOC) $< -f markdown -t html --standalone $(if $(wildcard $(INDEX_TEMPLATE)),--template $(INDEX_TEMPLATE),) -o $@
