"""Just One More Dependency: one line, written by robo, 17 Dec 2026."""
import os
from pathlib import Path

# The excuse: a tiny helper, an absurd transitive tail, one trivial job.
LINE = (
    "Trust me, this tiny helper only adds 3,812 dependencies, "
    "and at least one of them knows how to tell if a number is odd."
)
MAX_CHARS = 200


def check_gate(line):
    if not line.strip() or "\n" in line or len(line) > MAX_CHARS:
        raise ValueError(f"gate fail: {len(line)} chars")
    return line


def main():
    line = check_gate(LINE)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars")
    print(line)


if __name__ == "__main__":
    main()
