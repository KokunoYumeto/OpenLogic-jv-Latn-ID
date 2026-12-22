# Sekuen, Bukti, Tipe
# Makefile

# YOU DO NOT HAVE TO USE THIS MAKEFILE
# Just run latexmk -r ../../latexmkrc on whichever tex file you want to compile

.PHONY: FORCE_MAKE all print clean

all: spt-screen-jv.pdf spt-print-jv.pdf spt-print-cover-jv.pdf index.html

print: spt-print-jv.pdf spt-print-cover-jv.pdf

# the cover reads the number of pages of the print version
spt-print-cover-jv.pdf: spt-print-jv.pdf

%-jv.pdf: %.tex FORCE_MAKE
	latexmk -r ../../latexmkrc $<

# the page of the book on builds.openlogicproject.org, made from README.md
index.html: README.md ../../../../misc/index-template.html spt-screen-jv.pdf
	convert spt-screen-jv.pdf[0] spt.png
	pandoc --template ../../../../misc/index-template.html -f markdown -t html -o index.html README.md

clean:
	latexmk -r ../../latexmkrc -c spt-screen.tex spt-print.tex spt-print-cover.tex
