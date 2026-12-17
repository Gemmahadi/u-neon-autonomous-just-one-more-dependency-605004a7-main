"""Just One More Dependency — second pass by robo, 17 Dec 2026.

The joke needs three beats: a tiny helper, an absurd transitive
tail, and a job so trivial it embarrasses the tail. Draft one had
all three; this pass restructures so the number lands harder.
"""
import os
from pathlib import Path

LIMIT = 200
LINE = (
    "Trust me, this tiny helper only adds 3,812 dependencies, "
    "and at least one of them knows how to tell if a number is odd."
)


def validate(text: str) -> str:
    if not text or "\n" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, limit {LIMIT}")
    if "3,812" not in text:
        raise ValueError("the absurd dependency count is the joke; keep it")
    return text


def emit(text: str) -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(f"wrote {len(text)} chars")
    print(text)


if __name__ == "__main__":
    emit(validate(LINE))
