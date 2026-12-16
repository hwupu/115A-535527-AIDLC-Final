# Building the CP3 report PDF (#50)
- Date: 2026-12-16
- Author: 林均澔
- Tool / model: Claude Code / Claude Opus 5.5
- PR: (this PR)

## Prompt
把 01～05 合成 Group01_CP3_report.pdf 的方法（腳本或步驟寫進 docs/cp3/report/README.md）；先用已經合併的 01、02 試做，確認標題、表格、連結在 PDF 裡正常。

## Output summary
- `scripts/build-report.sh`: pandoc (GFM → one HTML with CSS and images embedded) then Chrome headless print to PDF, output in `dist/report/`.
- `docs/cp3/report/report.css`: A4, Chinese fonts, tables with borders and repeated headers, each section on a new page.
- `docs/cp3/report/README.md`: how to run it (macOS/Linux, Windows via Git Bash), and what to check before submitting.
- Tried with 01 and 02: 9 pages, 78 working links; looked at the rendered pages.

## Outcome
- Kept: pandoc + Chrome, both available on our laptops; no new project dependency during the freeze.
- Changed: —
- Rejected (and why): LaTeX (needs CJK font setup on every machine); adding a Node Markdown library (changes the lockfile).
