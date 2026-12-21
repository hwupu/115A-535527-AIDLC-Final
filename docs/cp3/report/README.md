# CP3 report: one file per section

Each owner edits only their own file, so we can write in parallel without conflicts. #50 joins them into
`Group01_CP3_report.pdf` (sections in this order, then the appendix). English, course submission.

| File | Section (points) | Owner | Card |
|---|---|---|---|
| `01-technical.md` | Technical (15) | 張棨翔 | #148 |
| `02-design.md` | Design (8) | 吳普軒 | #149 |
| `03-evaluation.md` | Evaluation (20) | 林均澔 (text), 劉順松 (numbers) | #51 |
| `04-team-process.md` | Team process and retrospective (12) | 劉順松 | #150 |
| `05-appendix.md` | Appendix: repo link, demo commit, README, DECISIONS.md, other links | 張棨翔 | #50 |

Links point to `https://github.com/hwupu/115A-535527-AIDLC-Final/...` so they work in the PDF; the course staff
open the links in the report. Lines marked `TODO(12/21)` are filled in after the Final Presentation.

## Building the PDF

`./scripts/build-report.sh` joins every `0*.md` here, in order, into `dist/report/Group01_CP3_report.pdf`
(`dist/` is not committed). It needs [pandoc](https://pandoc.org/installing.html) and Google Chrome or Chromium:
pandoc turns the Markdown into one HTML file with `report.css` and any images embedded, and Chrome prints it to PDF.

- Only some sections: `./scripts/build-report.sh docs/cp3/report/01-technical.md docs/cp3/report/02-design.md`
- Chrome somewhere else: `CHROME=/path/to/chrome ./scripts/build-report.sh`
- Windows: run it in Git Bash with `CHROME="/c/Program Files/Google/Chrome/Application/chrome.exe"`, or run the two
  commands in the script by hand.
- Images: put them next to the section (for example `img/nurse.png`) and link them relatively, `![…](img/nurse.png)`.
  All other links stay full `https://github.com/...` URLs.
- Each section starts on a new page, except the first, which follows the title on page 1.

Before submitting, open the PDF and check: every section is there in order, tables fit the page, a few links open
the right file on GitHub, the contributor-graph screenshot is in, and no `TODO` is left
(`grep -n TODO docs/cp3/report/*.md`).

Tried on 2026-12-16 with 01 and 02 (pandoc 3.6, Chrome, macOS): 9 pages, headings, tables, the architecture
diagram, Chinese text and all 78 links work.
