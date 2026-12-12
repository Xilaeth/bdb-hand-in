# Seminararbeit - Das Spiegelungsprinzip für Brownsche Bewegungen

**Seminar**: Das Buch der Beweise

**Semester**: Wintersemester 2026/27

**Autor**: Felix Krone

---

Dieses Repository dokumentiert den Schreibprozess meiner Seminararbeit im Rahmen des Seminars **Das Buch der Beweise**. Es basiert auf meinem Vortrag zum Thema "Das Spiegelungsprinzip für Brownsche Bewegungen" und erweitert dieses. Weiter enthält es auch den '.tex'-code der Beamer-Presentation.

## Anforderungen

Dieses Projekt wurde auf einer Ubuntu 26.04.1 LTS Maschine geschrieben und verwendet die folgenden apt-Pakete:

- texlive-latex-base
- texlive-latex-recommended
- texlive-luatex
- texlive-pictures
- latexmk
- biber

## Externe Werkzeuge

- Für die Bibliographie wurde [https://zbib.org/](https://zbib.org/) verwendet. 

## Kompilierung

'main.tex' kann wie folgt kompiliert werden:

```bash
latexmk -luatex -silent -f main.tex
latexmk -luatex -silent -f presentation.tex
