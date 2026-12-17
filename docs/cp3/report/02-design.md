# 2. Design

## 2.1 The user experience in one paragraph

In CP1 interviews, triage nurses told us they write the same information twice, first on paper and then in the HIS,
and that the handoff to the physician is often incomplete. Our tool replaces the paper step. The patient answers fixed
questions on a tablet, by voice or by typing, and receives a simulated 就診號. The nurse opens that 就診號 and talks
with the patient as usual while the tool records. A transcript appears, and the AI fills the triage report with
drafts. The nurse checks and corrects each draft, measures vital signs, selects 檢傷級數 and saves. The physician sees
only reports the nurse has confirmed. Four principles governed every design decision, from the first screen to the
last Phase-3 change:

1. **The nurse decides; the AI only drafts.** Every AI value is labelled 「AI 草稿」 until the nurse confirms it, and
   the report cannot be saved while any draft is unconfirmed. Only the nurse selects 檢傷級數.
2. **Show where every draft came from.** Each AI value is shown next to the transcript sentence it was taken from.
   Numbers and dates are computed in code from that sentence and dropped if the sentence cannot support them.
3. **Missing is not "no".** A field the conversation never covered stays 「未提及」. An unasked travel history must
   never appear as 「無」.
4. **Safety information is never traded for speed.** Vital signs, 量測禁忌 and the 「禁止治療」 wristband are always
   prominent, and no shortcut may let an unchecked value through.

## 2.2 Accessibility and visual design from the first commit

Legibility and accessibility were requirements before the first screen was built, not items to fix after testing.
Our frontend lead has five years of frontend work on WCAG accessibility and set these rules in the first frontend
decision (`DECISIONS.md`, 2026-10-28):

- **Clean, clear, bold and large.** An 18 px base (20 px on tablets), nothing smaller than 16 px, and buttons at least
  48 px tall for touch at a busy triage desk.
- **Contrast.** One high-contrast light theme, with body text at least 7:1 (the WCAG AAA level for normal text).
- **Not by colour alone.** Every field status (未提及／AI 草稿／護理師已確認) is shown with text and an icon.
- **Structure.** `lang="zh-Hant"`, semantic landmarks, visible focus and scalable text. All UI strings live in one
  place, so a nurse can review the wording.
- **Mainstream stack and practice.** Vue 3 with TypeScript, Tailwind CSS, shadcn-vue components (enlarged for touch)
  and Pinia, with component tests in CI. These widely used tools come with accessible building blocks, so we did not
  have to build basic controls ourselves.

Because of this baseline, the usability problems a class project typically revises after testing (small text, low
contrast, small tap targets, status shown only by colour) never entered the project. No reviewer or participant
reported them. All four participants, including the two who played the patient, gave "it was easy to tell AI drafts
from confirmed fields" 5 out of 5. The one screen-level hesitation we saw was a disabled record button that did not
say why (#167); it now says why (PR #169).

The one visual revision came early, after our first internal review. **Staff screens became compact**
(2026-11-05). The nurse report was about 7,000 px tall on a tablet, because heavy padding, 2 px borders and a box
around every field made it hard to scan. Triage puts a lot of information on one screen, so staff screens now show
fields as rows, with 18 px at every width and 1 px borders. The accessibility floor did not move: nothing under
16 px, 48 px buttons, text-and-icon status and high contrast. The patient screen kept the larger sizes.

From then on, every revision changed **the flow and the accuracy of 檢傷問診**, not the look: which questions are asked
and when, how fast drafts appear, how drafts are confirmed, and how wrong values are kept out of the record.

## 2.3 What we learned from review and user testing

**Cross-team review.** In the Week 12 lab (2026-11-23), Group 03 ran our main task end to end and set the app up from
our README on a fresh machine. They raised four findings, and all four became Phase-3 issues. They also named two
strengths we decided to protect: every AI field shows the sentence it came from, and the report cannot be saved while
any draft is unconfirmed.

**Outside-team user tests.** Four people outside the team took part on 2026-11-23 and 11-24: a nurse (U03), a
physician (U04) and two people from other professions (U01, U02). They worked in two pairs on the same fictional
scenario, a dialysis patient who is short of breath. In each pair, one person used the nurse screen and the other
played the patient from a script card. The nurse-screen user had a list of the questions to ask (questions only, no
answers). After the task, each person gave three ratings from 1 to 5 and answered two
open questions.

| Participant (role in the run) | Ratings 1 / 2 / 3 | What they said (anonymized) |
|---|---|---|
| U01, other profession (nurse screen) | 5 / 5 / 5 | Wanted a more formal printout, or a link to the hospital system; worried about load with several devices |
| U02, other profession (patient) | 5 / 5 / 5 | Wanted the speakers told apart; cared most about the accuracy of the summary |
| U03, nurse (nurse screen) | 4 / 5 / 5 | Waiting for speech-to-text was the slowest part; wanted HIS import; worried it is "one more piece of work" |
| U04, physician (patient) | 5 / 5 / 5 | Confirming drafts one by one is slow, so confirm a block at a time; worried extra steps put nurses off; suggested filling in the level from the TTAS criteria |

Ratings: (1) the AI draft made the record faster, (2) it was easy to tell AI drafts from confirmed fields, (3) I would
use it at work.

The facilitator's observations and the session records added five findings the participants did not say:

- **Both pairs hesitated while waiting** for the AI draft, which appeared 117 s and 51 s after the transcript appeared.
- **Both pairs hesitated at a misheard medical word**: speech-to-text wrote 瘻管 (fistula) as 毆管 and 樓管.
- **Confirming one field at a time was slow**: about 55 s for 19 drafts in the second run.
- **A disabled button did not say why.** U01 pressed record before choosing 「同意，可以錄音」. The button would not
  press and gave no reason, and U01 hesitated until pressing the consent button (#167).
- **A safety incident.** In the first run, speech-to-text heard 血壓 as 「斜壓兩」, and the AI drafted a
  **systolic BP of 2**. The nurse confirmed it and corrected it 11 seconds later. Separately, **both runs saved the
  record without the BP site** (右手). 量測禁忌 (left arm, fistula) was recorded correctly both times. The BP site
  was said only inside 「血壓量右手」, the AI did not draft it, and an empty field gives the nurse nothing to confirm.
  At the time, the checklist question 「兩隻手都可以量血壓嗎？」 was linked to 量測禁忌 only, not to the BP site
  (fixed in Phase 3, see 2.4).

**Paper baseline.** On 2026-12-11 the same four people ran a fictional flu case on paper and then typed it into the
system, with the same kind of question list. U03 paused to convert the 民國 year of birth to the Western year, which
supports principle 2: the tool computes dates in code from the sentence.

Four people in two paired runs is a small sample, and high ratings from it are encouraging but not a general result.
Task time and accuracy are reported in the Evaluation section.

## 2.4 What changed in Phase 3, and why

Every change traces to a finding above. The issue and PR numbers refer to the repository.

| Change | What shaped it | Why this form |
|---|---|---|
| **Confirm a section's AI drafts at once, but safety fields stay one by one.** Vital signs, the BP arm, 量測禁忌, the wristband and the four TOCC 有／無 answers are excluded, so the vital-signs section has no section button (#113, PR #138) | U04's request; 55 s for 19 fields; the BP-of-2 incident | Bulk-confirming everything would make the BP-of-2 mistake easier to repeat. We separated fields by risk: low-risk drafts get one tap per section, safety fields keep their own confirmation. Each field still gets its own audit record |
| **Physically impossible vital signs are never drafted** (e.g. systolic BP outside 40–300); the field stays 「未提及」 for the nurse (#19, PR #133) | The BP-of-2 incident | Only impossible values are dropped. Abnormal but possible values (SpO2 82 %, BP 210) are kept, because hiding a real critical value would be worse |
| **TTAS reference level from a rule table, never pre-selected.** Code matches the chief complaint and the measured SpO2 and temperature to the TTAS criteria and shows 「TTAS 參考級數」 with the matched criterion under the level buttons. Criteria that need clinical judgement are only listed for the nurse to assess (#115, PR #140) | U04: in practice the chief complaint mostly sets the level | We accepted the idea without breaking principle 1. The language model never outputs a level, nothing is selected for the nurse, and no level is shown while its inputs are unconfirmed AI drafts. The record keeps both the reference and the nurse's level. On 2026-12-14 a nurse checked all 61 criteria and the chief-complaint synonyms and judged "reference only, never pre-selected, hidden while inputs are drafts" clinically acceptable (#143, PR #176, `DECISIONS.md` 2026-12-14 Clinician check) |
| **Long recordings are sent in parts, cut at natural pauses** (after 12 s, at the latest 25 s), so drafts appear while the conversation goes on. Whisper also runs on the GPU when one is available (#112, PR #145; #88, PR #117) | Both pairs hesitated while waiting; U03 named speech-to-text waiting as the slowest part | This reverses our CP2 choice of transcribing the whole clip after the nurse pressed stop. New drafts never overwrite a field the nurse has already edited or confirmed |
| **Medical vocabulary hint for speech-to-text** (#89, PR #144) | Both pairs hesitated at the misheard 瘻管; 胸悶 misheard in our tests | On 36 test clips, the character error rate on medical terms fell from 8.7 % to 4.9 %, and no term was inserted where it was not said. 胸悶 was fixed but 瘻管 was not. An automatic correction after 洗腎 or 透析 was measured but not adopted, because it also inserted 瘻管 where nobody said it (PR #156); the nurse corrects 瘻管 against the quote. The same nurse confirmed all 27 hint words and judged leaving out automatic correction safe (#143, PR #176) |
| **Patient screen asks fixed questions one at a time**, read aloud, and shows the patient only their own words (#86, PR #109) | Group 03: the patient screen asked nothing, so travel history, BP arm, birth date and companion stayed 「未提及」 | The questions are fixed, not chosen by AI. Each answer is saved with its question, so a bare 「沒有」 lands in the right field. The patient never sees AI drafts or a level |
| **Checklist prompts on the nurse screen**, based on the hospital's triage checklist: "answered n / 8", ticked when a field has a value; tapping a question jumps to its field (#87, PR #110) | U03 and U04: fewer steps | It reminds the nurse what is still unasked without adding AI suggestions. It only checks that a field has a value, not that the value is right |
| **One-hand keyboard shortcuts** on the nurse and doctor screens (#28, PR #111) | Group 03: at triage the nurse often has one hand on the patient | Fewer taps; the on-screen buttons stay for anyone who prefers them |
| **The record button says why it cannot start yet.** Until 「同意，可以錄音」 is chosen, the panel shows 「請先在上方選擇病患是否同意錄音。」 under the button (#167, PR #169) | U01 pressed record before giving consent and hesitated, because the disabled button gave no reason | Consent stays required before any recording; the change only explains the disabled state, and the message goes away once consent is chosen |
| **The checklist question about both arms also needs the BP site.** With 量測禁忌 filled and no BP site, the question shows as partly answered and jumps to the BP-site field (#177, PR #178) | Both runs saved the record without the BP site; the nurse who checked our scenarios said the site must always be recorded when one arm cannot be used (#143) | Section confirmation could not help, because the field was empty. The AI prompt is unchanged, so the nurse still enters the site; the checklist makes the gap visible. Not yet re-tested with users |
| **ED-style printed triage record**, de-identified and marked as simulated data (PR #99) | U01: "a more formal PDF" | It follows the section order of a real ED record, so it reads like a familiar document, and it prints only the nurse's level. When U03 and U04 tried it, they found it more formal but said HIS import matters more |

**Requests we did not take, or not yet:**

- **Sending the report into the HIS** (U01, U03; U03 and U04 ranked it above the printout). Not doing: the project
  excludes writing to a real HIS and uses simulated data only, so we kept copy text, print and JSON download.
  Re-typing into the HIS remains **the main gap for real use**.
- **Telling speakers apart** (U02). Built, and on in the demo and at the booth, but off by default in the code
  (#102, PR #155). The AI labels each line as nurse, patient or family from what is said, and says "unknown" when
  unsure. A reply of three characters or fewer is always "unknown", and the nurse picks the speaker from a list to
  correct a line. Only a model we measured may label: gemma4:e4b got 1 of 47 scripted lines wrong, while gemma3:1b
  labelled a home temperature as the nurse's measurement, so it is refused. The code default stays off because it
  was built a week before the presentation; the PO turned it on for the demo after it ran there without failures, at
  about 1.3 s more per recording (`DECISIONS.md` 2026-12-14). We did not pursue separating speakers by voice (#9),
  because labels from content answer U02's request.
- **Several devices at once** (U01). We measured it instead of redesigning it (#100, PR #159). On the workstation,
  1 to 4 devices sent 300 recordings at the same moment and none failed. Drafts slowed as devices were added, so
  we kept the design unchanged and limited the booth to 3 devices recording at once.
- **The physician sees the full transcript and the first AI draft** (Group 03). Not doing for now (#27, closed as
  not planned on 2026-12-16). The physician already sees the confirmed report with the source sentence of each AI
  field and a 「護理師修改」 mark on fields the nurse corrected; the before and after values are in the audit log.
  We stopped here because features were frozen from Week 15 and the comparison needs a new API. The next step is to
  show the AI draft next to the confirmed value, read from the audit log.

## 2.5 What Phase 3 taught us about the design

**Feedback about speed and safety pulled in opposite directions, and the safety incidents decided the tie.** U04
asked for fewer confirmations; the BP-of-2 incident showed why some confirmations cannot be removed. Our answer was to
sort fields by risk instead of treating them all alike. In the same way, U04 asked for an automatic triage level, and
we gave a rule-table reference that the nurse still chooses from. Both strengths Group 03 named survived every
change: each AI value still shows its source sentence, and nothing is saved until every draft is confirmed.

**Because the interface was accessible and legible from the start, testing could focus on the work itself.**
No participant commented on reading the screen, and the one hesitation at a control was a disabled button that did not say why (#167, now explained in PR #169); their feedback was about waiting, confirming and accuracy. That is why our Phase-3 revisions are about the flow of 檢傷問診 and how wrong values are kept out of the
record, not about the look.
