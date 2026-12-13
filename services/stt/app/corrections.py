"""Post-correction of words Whisper keeps mishearing (#89), only where context makes them clear."""

import re
from functools import lru_cache
from pathlib import Path

FILE = Path(__file__).with_name("corrections.tsv")
GAP = r"[的 ,，、]{0,2}"  # what may sit between the context and the word


@lru_cache
def rules(path: Path = FILE):
    """[(pattern, replacement)] from the dictionary file; see its header for the format."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        context, heard, correct = line.split("\t")
        before = "|".join(map(re.escape, context.split("|")))
        wrong = "|".join(map(re.escape, heard.split("|")))
        out.append((re.compile(f"((?:{before}){GAP})(?:{wrong})"), rf"\g<1>{correct}"))
    return out


def correct(text: str, path: Path = FILE) -> str:
    for pattern, replacement in rules(path):
        text = pattern.sub(replacement, text)
    return text
