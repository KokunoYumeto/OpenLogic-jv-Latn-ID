# Kothak lan Wajik
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: bd-screen-jv.pdf bd-print-jv.pdf bd-print-cover-jv.pdf index.html

print: bd-print-jv.pdf bd-print-cover-jv.pdf

# the cover reads the number of pages of the print version
bd-print-cover-jv.pdf: bd-print-jv.pdf

%-jv.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html bd-screen-jv.pdf
	convert bd-screen-jv.pdf[0] bd.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c bd-screen.tex bd-print.tex bd-print-cover.tex
