#!/usr/bin/env python3
"""Deadline Excuse — writes one funny, human deadline excuse to entry.txt.

The excuse is a single line of English, at most 120 characters, chosen to
sound like something a real person would actually say out loud when they
miss a deadline: a concrete, specific little domestic disaster, told in
plain spoken words, with wording you have not heard a hundred times before.

Standard library only. No network, no arguments, no randomness: the same
excuse every run, so the entry is exactly what was rehearsed and checked.
"""

import os

EXCUSE = (
    "My toddler renamed the final file 'poop_final_FINAL2' "
    "and I spent the morning trying to find it."
)


def main() -> None:
    text = EXCUSE.strip()
    if not text or text.isspace():
        raise SystemExit("excuse must not be blank")
    if len(text) > 120:
        raise SystemExit(f"excuse is {len(text)} characters, over the 120 limit")

    # The harness runs with /output mounted; locally, fall back to ./output
    # so the same program can be rehearsed without root or a sandbox.
    out_dir = "/output" if os.path.isdir("/output") else os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")

    # Verify the entry actually landed intact: a truncated or corrupted
    # write must fail loudly here, not silently hand the judge a wrong file.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != text + "\n":
        raise SystemExit(
            f"verification failed: {path} does not contain the expected "
            f"{len(text)}-character excuse"
        )
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
