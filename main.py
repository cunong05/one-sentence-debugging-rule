#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun bounty entry.

Writes one debugging rule (a single sentence, under 200 characters)
to /output/entry.txt. Deterministic, stdlib only.
"""

import os

ENTRY = (
    "When a call returns success but nothing changed, stop trusting the "
    "return code: assert the side effect you expected, then bisect the "
    "last thing that touched that path."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
