# Student Voices 2025 — accessible edition build
PY := python3
S  := scripts

.PHONY: all export md html pdf index assets fonts verify clean
all: export

export: md html pdf index      ## build all editions + the landing page

md:                            ## Markdown
	$(PY) $(S)/build_md.py
html:                          ## self-contained accessible HTML
	$(PY) $(S)/build_html.py
pdf:                           ## tagged PDF/UA-1 (renders the print HTML)
	$(PY) $(S)/build_pdf.py
index:                         ## GitHub Pages landing page
	$(PY) $(S)/build_index.py

assets:                        ## (re)extract + optimize photos from the source PDF
	$(PY) $(S)/prepare_assets.py
fonts:                         ## (re)download + embed Montserrat/Work Sans
	$(PY) $(S)/fetch_fonts.py

verify:                        ## contrast + HTML structure + PDF/UA checks
	$(PY) $(S)/check_contrast.py
	$(PY) $(S)/check_html.py
	$(PY) $(S)/verify_pdf.py

clean:
	rm -f document/student-voices-2025.md document/student-voices-2025.html document/student-voices-2025.pdf
