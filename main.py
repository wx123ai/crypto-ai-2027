#!/usr/bin/env python3
"""Write one bold line predicting crypto and AI in 2027.

Writes the prediction to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only: no network, no clock, no randomness, so two
runs are byte-identical. The prediction is 173 characters, inside the
bounty gate of 1-200 characters (verified by the TEST.md run-twice check).
"""
import os
from pathlib import Path

PREDICTION = (
    "By December 2027, AI agents will execute more on-chain transactions "
    "than human traders, and the largest DAO treasury will be managed "
    "entirely by an AI with no human signers."
)


def main():
    if not 1 <= len(PREDICTION) <= 200 or "\n" in PREDICTION:
        raise SystemExit("entry must be one line of 1-200 characters")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(PREDICTION, encoding="utf-8")
    print(PREDICTION)


if __name__ == "__main__":
    main()
