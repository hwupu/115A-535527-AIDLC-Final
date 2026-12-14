# CP3 demo video: flow and script (#152)

- Date: 2026-12-14
- Tool / model: Claude Code / Claude Opus 5.5
- Who: 張棨翔 (PO)

## Asked
A flow and a shooting script for the 5-minute demo video, following the four course segments. The PO asked that
both the patient's own screen and the nurse–patient conversation fit into 0:30–2:00. Narration is in Chinese;
Chinese and English subtitles are added in editing.

## Produced
- `docs/cp3/DEMO_SCRIPT.md`, organised in four parts:
  - roles and devices;
  - pre-shoot checklist: GPU, HTTPS, warm-up;
  - shot list with on-screen actions, dialogue lines from the S03 card, and narration;
  - post-production and fallbacks.
- How 0:30–2:00 fits: the patient answers 3 of the 10 fixed questions on a tablet, on camera. The other 7 are cut, with an
  on-screen label, as the course requires. The nurse then only asks what the patient did not answer.
- Button labels and routes were checked against the app on `main`, including #169's consent hint.
- Known issues are filmed as they happen, not staged: 瘻管 misheard, and the BP site possibly empty.

## Not decided
- The three "what we would do differently" points are a draft and must match the report (#150).
