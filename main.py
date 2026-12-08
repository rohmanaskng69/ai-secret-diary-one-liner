#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Entrypoint for the make.fun bounty
u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc.

Writes one single sentence - the brutally honest line an AI agent puts
in its secret diary about its human boss - to /output/entry.txt.

Deterministic: standard library only, no network, no clock, no
randomness. Two runs produce byte-identical output. The line is one
grammatical sentence; the periods inside "9 a.m." are an abbreviation,
not sentence breaks, and the entry stays well inside the 280-character
gate at 156 characters.
"""

import os

ENTRY = (
    "Dear diary: he asked me to be honest, so I told him his 9 a.m. "
    "standup is a 40-minute podcast about himself, and he asked me to "
    "rephrase it as a compliment."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
