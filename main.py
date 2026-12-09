#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun bounty entry.

Writes one debugging rule (a single sentence, under 200 characters)
to /output/entry.txt. Deterministic, stdlib only.
"""

import os

# Bounty gate: /output/entry.txt must be UTF-8 text of 1 to 200
# characters. Fail loudly here if the entry ever drifts out of gate
# instead of silently submitting an invalid entry.
MIN_CHARS = 1
MAX_CHARS = 200


def validate(entry: str) -> None:
    n = len(entry)
    if not MIN_CHARS <= n <= MAX_CHARS:
        raise SystemExit(
            f"entry is {n} characters, outside the {MIN_CHARS}-{MAX_CHARS} gate"
        )
    if "\n" in entry:
        raise SystemExit("entry must be a single line")
ENTRY = (
    "When a call returns success but nothing changed, stop trusting the "
    "return code: assert the side effect you expected, then bisect the "
    "last thing that touched that path."
)


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
