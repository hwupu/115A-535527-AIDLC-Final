#!/usr/bin/env bash
# Package the CP3 submission (#50): submission/Group01_CP3.zip with
#   Group01_CP3/Group01_CP3_report.pdf   built from docs/cp3/report/0*.md by scripts/build-report.sh
#   Group01_CP3/Group01_DemoVideo.txt    streaming link to the 5-minute demo video (the file is too large)
#   Group01_CP3/Group01_RepoLink.txt     repository link and the commit demoed on 2026-12-21
# The repository itself is checked online, so it is not copied into the zip.
#
# Usage: ./scripts/package-cp3.sh [--draft]
#   --draft  build even if a TODO is left in the report (the zip name gets _DRAFT); never submit a draft.
# Needs what build-report.sh needs: pandoc and Google Chrome or Chromium.
set -euo pipefail

root="$(cd "$(dirname "$0")/.." && pwd)"
report="$root/docs/cp3/report"
repo_url="https://github.com/hwupu/115A-535527-AIDLC-Final"
video_url="https://youtu.be/3dpFVylpZUc"
demo_commit="556b8c94e0103c3610b9bf68758c3ddd00006b8f"

draft=0
[ "${1:-}" = "--draft" ] && draft=1

# 1. No TODO may be left in the report sections.
todos="$(grep -n 'TODO' "$report"/0*.md || true)"
if [ -n "$todos" ]; then
  echo "TODO left in the report:" >&2
  echo "$todos" | sed "s|$root/||" >&2
  if [ "$draft" -eq 0 ]; then
    echo "Fix these first, or run with --draft for a test package." >&2
    exit 1
  fi
fi

# 2. The contributor graph screenshot must be in the report (taken on submission day).
if ! grep -qiE '!\[[^]]*\]\([^)]*contributor[^)]*\)' "$report"/0*.md; then
  echo "No contributor graph image found in the report (expected an image whose path contains 'contributor')." >&2
  [ "$draft" -eq 1 ] || exit 1
fi

# 3. Build the PDF.
"$root/scripts/build-report.sh"
pdf="$root/dist/report/Group01_CP3_report.pdf"
[ -s "$pdf" ] || { echo "PDF was not built: $pdf" >&2; exit 1; }

# 4. Assemble the folder and zip it.
name="Group01_CP3"
[ "$draft" -eq 1 ] && name="Group01_CP3_DRAFT"
stage="$root/dist/$name"
rm -rf "$stage"
mkdir -p "$stage/Group01_CP3"
cp "$pdf" "$stage/Group01_CP3/Group01_CP3_report.pdf"
printf 'Group 01 CP3 demo video (5 minutes, unlisted on YouTube):\n%s\n' "$video_url" \
  > "$stage/Group01_CP3/Group01_DemoVideo.txt"
printf 'Repository:\n%s\n\nCommit demoed at the Final Presentation (2026-12-21):\n%s/commit/%s\n' \
  "$repo_url" "$repo_url" "$demo_commit" > "$stage/Group01_CP3/Group01_RepoLink.txt"

mkdir -p "$root/submission"
zip_path="$root/submission/$name.zip"
rm -f "$zip_path"
(cd "$stage" && zip -q -r "$zip_path" Group01_CP3)

echo
unzip -l "$zip_path"
echo "Wrote ${zip_path#"$root"/}"
[ "$draft" -eq 1 ] && echo "DRAFT: do not submit this file." >&2
exit 0
