"""One sentence that makes a stranger smile.

Writes a single warm, witty sentence (max 280 characters) to
/output/entry.txt, as required by the competition.
"""

import os

ENTRY = (
    "A stranger on the 7:40 bus pointed at my left shoelace, waited "
    "while I knelt to tie it, then said, \"There, now the day can't "
    "trip you,\" and for the first time in three weeks I actually "
    "believed him."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
