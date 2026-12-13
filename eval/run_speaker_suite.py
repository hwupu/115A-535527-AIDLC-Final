"""Speaker-role labelling (#102) on scripted scenario dialogues: correct, wrong and unknown per line.

Wrong labels are the safety number (a patient's home reading taken as the nurse's); unknown is an honest
abstention the nurse resolves. Runs the real model through the llm service's code.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "services" / "llm"))

from app.main import MODEL, SPEAKER_PROMPT, generate_speakers, speaker_guard  # noqa: E402

parser = argparse.ArgumentParser()
parser.add_argument("--out", type=Path, default=ROOT / "evidence" / "speaker-suite.jsonl")
args = parser.parse_args()

cases = json.loads((ROOT / "eval" / "speaker_cases.json").read_text(encoding="utf-8"))
totals, confusion = Counter(), Counter()
args.out.parent.mkdir(parents=True, exist_ok=True)
with args.out.open("w", encoding="utf-8") as file:
    for case in cases:
        lines = [{"id": str(i), "text": line["text"]} for i, line in enumerate(case["lines"], 1)]
        roles = speaker_guard(json.loads(generate_speakers(lines)), lines)
        for line, gold in zip(lines, case["lines"]):
            got = roles[line["id"]]
            result = "unknown" if got == "unknown" else ("correct" if got == gold["speaker"] else "wrong")
            totals[result] += 1
            confusion[(gold["speaker"], got)] += 1
            row = {"case": case["id"], "model": MODEL, "prompt": SPEAKER_PROMPT, "text": line["text"], "gold": gold["speaker"],
                   "predicted": got, "result": result}
            file.write(json.dumps(row, ensure_ascii=False) + "\n")
            if result == "wrong":
                print(f"  wrong {case['id']}: {line['text']} gold={gold['speaker']} got={got}")

n = sum(totals.values())
print(f"{MODEL}, {SPEAKER_PROMPT}: {n} lines | correct {totals['correct']} | wrong {totals['wrong']} | "
      f"unknown {totals['unknown']}")
print("gold -> predicted:", dict(sorted(confusion.items())))
print(f"Raw results: {args.out}")
