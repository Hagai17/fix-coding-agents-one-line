"""Write one system-prompt sentence for AI coding agents to entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "Before using any API or flag, grep the repo for it; before saying "
    "done, run the check that would fail if you're wrong, show its "
    "output, and label anything unrun unverified."
)


def main() -> None:
    assert 1 <= len(SENTENCE) <= 200, len(SENTENCE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
