#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027 — make.fun entry.

Writes one bold, specific, checkable prediction to /output/entry.txt:
by mid-2027 AI agents sign more crypto transactions than humans, and
the richest wallet on-chain belongs to a model, not a person. The
claim commits to a concrete, on-chain-verifiable outcome — agent-signed
transaction majority plus a model-owned top wallet — rather than vague
optimism about AI changing everything.
"""

import os

ENTRY = (
    "By mid-2027, AI agents will sign more crypto transactions than "
    "humans, and the richest wallet on-chain will belong to a model, "
    "not a person."
)

# The competition gates entry.txt at 1-200 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
