"""Apply the STT post-correction dictionary (#89) to saved Whisper transcripts; report changes.

The dictionary is plain text processing after Whisper, so running it on saved benchmark rows
gives exactly what the service would return for those recordings; no audio is needed.

    python eval/stt_corrections_check.py docs/cp3/evidence/stt-hotwords-2026-12-10/*.jsonl
"""

import json
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / 'eval'), str(ROOT / 'services' / 'stt')]
from metrics import cer  # noqa: E402

from app.corrections import correct  # noqa: E402


def strip_punctuation(text):  # as in stt_benchmark.py
    return ''.join(c for c in text if not unicodedata.category(c).startswith(('P', 'S')))


rows = [json.loads(line) for f in sys.argv[1:]
        for line in Path(f).read_text(encoding='utf-8').splitlines()]
changed = [r for r in rows if correct(r['hypothesis']) != r['hypothesis']]
fixed = [r for r in changed if '瘻管' in r['reference'] and '瘻管' in correct(r['hypothesis'])]
wrongly = [r for r in changed if r not in fixed]
missed = [r for r in rows if '瘻管' in r['reference'] and '瘻管' not in correct(r['hypothesis'])]
print(f'{len(rows)} transcripts; changed {len(changed)}: '
      f'fixed {len(fixed)}, changed wrongly {len(wrongly)}')
for r in changed:
    before = cer(strip_punctuation(r['reference']), strip_punctuation(r['hypothesis']))
    after = cer(strip_punctuation(r['reference']), strip_punctuation(correct(r['hypothesis'])))
    print(f"  {r['model']:6} hint={r.get('hotwords', False)!s:5} {r['id']} "
          f"{before:.3f} → {after:.3f}  {r['hypothesis']} → {correct(r['hypothesis'])}")
print(f'瘻管 still wrong after correction: {len(missed)}')
for r in missed:
    print(f"  {r['model']:6} {r['id']} {r['hypothesis']}")
sys.exit(1 if wrongly else 0)
