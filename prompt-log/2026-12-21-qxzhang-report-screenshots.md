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

## Follow-up on 2026-12-21 — report figures (#50)

- Tool / model: OpenAI Codex (GPT-6.3 Astra) and OpenAI ImageGen.
- Prompt: “你能改用AI生圖的方式來生成系統架構圖來讓架構變得更加漂亮嗎？”
  The user then asked how to strengthen the demo screenshots and chose the annotated layout (“照你建議吧”).
- Output: Codex used the documented workflow to draft a three-tier reference diagram. ImageGen illustrated
  the patient, nurse and physician above FastAPI, with local Whisper, the LLM service and Ollama below.
  Codex added English captions, matching symptom and triage-level markers, and links to the three video frames.
- Kept: the original demo frames with CSS overlays and the illustrated architecture in Figure 4.
  The nurse chooses the triage level. The TTAS table supplies a reference only.
- Changed: the captions now follow the same symptom and nurse-selected level through handoff. The appendix
  uses the video duration recorded in the team log. The original Graphviz rendering remains available separately.
- Verification by Codex: checked the embedded figures, marker positions and timestamp link targets in the A4 PDF.

## Update, 2026-12-21: carried on from the other session (Claude Code / Claude Opus 5.5)
- Committed the other session's changes as they were, after checking: the illustrated architecture matches the
  components in §1.2 (Vue 3, FastAPI, SQLite, Whisper medium, LLM service with prompt v5 + JSON Schema, Ollama
  gemma4:e4b; the nurse decides the level, TTAS rules are a reference only); the A/B markers sit on the save
  block and level 3 in Figure 2 and on the confirmed cough and level 3 in Figure 3; the time links open 1:02, 2:18
  and 2:25.
- Merged `main` (#192): the appendix keeps the video length 4 min 19 s and the contributor graph from #192.
- 吳普軒's review: 張棨翔's merged PR count is now 45, counting #192 and #193.
- `scripts/package-cp3.sh` passes: 20 pages, no TODO.
