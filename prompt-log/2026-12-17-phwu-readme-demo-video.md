# README: demo video replaces the cover image (#152)

- Date: 2026-12-17
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 吳普軒
- PR: #187

## Asked
Can the CP3 demo video (https://www.youtube.com/watch?v=3dpFVylpZUc) go in the README? Then: we don't need the
cover image anymore.

## Produced
- `README.md`: the demo video at the top. GitHub does not play embedded video, so it first used the YouTube
  thumbnail linked to the video, with a line saying the patient is played by a teammate and the data is fictional.
- Follow-up ("people use a short GIF that links to YouTube"): downloaded our own video, picked 1:30–1:37 (transcript
  with speaker labels, AI draft with its quote, bilingual subtitles), made `docs/assets/demo.gif` with ffmpeg
  (720 px, 10 fps, 1.6 MB) and linked it to the video.
- Removed the cover image from the README and deleted `docs/assets/cover.png` (nothing else used it).

## Outcome
- Kept: GIF linked to YouTube. I removed the heading and reworded the line under it myself.
- Git LFS: skipped for `demo.gif` by my choice. One small file that will not change; LFS would count README views
  against the LFS bandwidth quota and show a pointer file in zip downloads.
- Raised: the video is unlisted, and a link in a public README makes it findable; asked XiangLibra (video owner) to
  confirm in review.
