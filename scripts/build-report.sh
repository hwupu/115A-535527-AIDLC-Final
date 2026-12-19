#!/usr/bin/env bash
# Build Group01_CP3_report.pdf from docs/cp3/report/0*.md (#50).
# Needs pandoc (https://pandoc.org/installing.html) and Google Chrome or Chromium.
# Usage: ./scripts/build-report.sh [section.md ...]   (default: every 0*.md that exists, in order)
# Output: dist/report/Group01_CP3_report.pdf (dist/ is not committed).
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
report="$root/docs/cp3/report"
out="$root/dist/report"
mkdir -p "$out"

if [ "$#" -gt 0 ]; then
  sections=("$@")
else
  sections=()
  for f in "$report"/0*.md; do [ -e "$f" ] && sections+=("$f"); done
fi
[ "${#sections[@]}" -gt 0 ] || { echo "No sections found in $report" >&2; exit 1; }

chrome="${CHROME:-}"
if [ -z "$chrome" ]; then
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium" \
           google-chrome google-chrome-stable chromium chromium-browser; do
    if [ -x "$c" ] || command -v "$c" >/dev/null 2>&1; then chrome="$c"; break; fi
  done
fi
[ -n "$chrome" ] || { echo "Chrome not found; set CHROME=/path/to/chrome" >&2; exit 1; }
command -v pandoc >/dev/null || { echo "pandoc not found" >&2; exit 1; }

echo "Sections:"; printf '  %s\n' "${sections[@]#"$root"/}"

# GitHub-flavoured Markdown -> one HTML file with the CSS and any images embedded.
pandoc "${sections[@]}" \
  --from gfm --to html5 --standalone --embed-resources \
  --resource-path="$report" \
  --css "$report/report.css" \
  --metadata title="Group 01 — CP3 Final Report" \
  --metadata subtitle="AI voice triage assistant · CSIC30216 AI-in-the-Loop, NYCU, Fall 2026" \
  --metadata lang=en \
  --output "$out/Group01_CP3_report.html"

"$chrome" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$out/Group01_CP3_report.pdf" \
  "file://$out/Group01_CP3_report.html" 2>/dev/null

echo "Wrote ${out#"$root"/}/Group01_CP3_report.pdf"
