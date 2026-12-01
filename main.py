"""Entry for the One Funny Line bounty.

One short funny line that stands on its own: a bank app that
refuses to call its owner's month a budget.
"""

import os

ENTRY_TEXT = "My bank app titled my spending summary 'Your Month in Review' — even it could not call that a budget with a straight face."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
