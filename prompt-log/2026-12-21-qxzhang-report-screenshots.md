# Tool screenshots and video link in the CP3 report (#50)

- Date: 2026-12-21
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 張棨翔 (PO)

## Asked
Put screenshots of the tool and the YouTube link into the report PDF, using frames from the team's demo video.

## Produced
- Three frames from the 5-minute demo video (<https://youtu.be/3dpFVylpZUc>, 1:02, 2:18 and 2:25), cropped above
  the subtitle bar: `docs/cp3/report/img/demo-nurse-screen.png`, `demo-quotes-and-level.png`,
  `demo-physician-report.png` (Git LFS).
- `01-technical.md` §1.1: the video link and the three figures with captions.

## Checked by the human
- The frames show scenario S03 only; the video's header says a team member plays the patient and all data are
  fictional. The members agreed to the video being public (#187).
- Noted for the team: in the video's physician view, TOCC 職業 reads 「退燒藥」, a wrong draft that was confirmed.
  Figure 3 is cropped above that row; whether to mention it in Evaluation is the team's decision.

## Update, 2026-12-21: architecture diagram
- Asked: turn the text diagram in §1.2 into a proper image.
- Produced: `docs/cp3/report/img/architecture.dot` (Graphviz source, same content as the old text diagram plus
  the code checks from §1.4) and `architecture.png` rendered from it (`dot -Tpng -Gdpi=200`, Git LFS); §1.2 now
  shows it as Figure 4. Colours: people, code, AI models. An SVG was tried first and dropped: Chrome cut it off
  and changed the font in the PDF.
