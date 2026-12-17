#!/usr/bin/env python3
"""Write one reply that ends any group-chat argument.

The line is a mock-official ruling: it declares everyone right, nobody
in charge, and makes the next reply cost a round of pizza -- so the
chat goes quiet on its own. Eighteen words, under the 25-word cap.
"""

import os
from pathlib import Path


REPLY = (
    "Official ruling: everyone's right, nobody's in charge, and whoever "
    "replies next is buying pizza for the whole chat."
)


def main() -> None:
    assert len(REPLY.split()) <= 25, "reply must stay within 25 words"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
