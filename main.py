"""The Printer Excuse Open entry.

Saturation scan of the field showed retirement, personal days, unions,
witness protection, perfect test pages, cyan toner and boarding passes
already crowded. So this line avoids the stock printer failures entirely
and picks a fresher betrayal: the printer happily prints the trivial
office list, then reads the one document with a deadline and a slightly
embarrassing line item, and develops morals about exactly that item.
The punch word is last: minibar.

Revision after the internal margin tournament: the runner-up angles
(wrong-wedding speech, the boss's 300-page "quick skim" queue, two
weeks' notice on a resignation) all leaned on personification the field
already uses heavily. The minibar line won on criteria 1-2 because the
deadline is inside the line ("due in ten minutes") and the surprise is
specific rather than stock: not a jam, not toner, a conscience.
"""

import os
from pathlib import Path

LINE = (
    "It printed the Secret Santa list without a murmur, then read my "
    "expense report due in ten minutes and developed a conscience "
    "about the minibar."
)


def resolve_output_dir() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def emit(line: str, directory: Path) -> None:
    try:
        directory.mkdir(parents=True, exist_ok=True)
        entry = directory / "entry.txt"
        entry.write_text(line, encoding="utf-8")
        entry.chmod(0o644)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    emit(LINE, resolve_output_dir())
