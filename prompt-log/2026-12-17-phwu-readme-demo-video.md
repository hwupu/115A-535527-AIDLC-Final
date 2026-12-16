# README: demo video replaces the cover image (#152)

- Date: 2026-12-17
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 吳普軒
- PR: (this PR)

## Asked
Can the CP3 demo video (https://www.youtube.com/watch?v=3dpFVylpZUc) go in the README? Then: we don't need the
cover image anymore.

## Produced
- `README.md`: a "Demo 影片（4:19）" section at the top. GitHub does not play embedded video, so it is the YouTube
  thumbnail linked to the video, with a line saying the patient is played by a teammate and the data is fictional.
- Removed the cover image from the README and deleted `docs/assets/cover.png` (nothing else used it).

## Outcome
- Kept: thumbnail link; heading uses the real length (4:19) rather than the 5-minute course limit.
- Raised: the video is unlisted, and a link in a public README makes it findable; asked XiangLibra (video owner) to
  confirm in review.
