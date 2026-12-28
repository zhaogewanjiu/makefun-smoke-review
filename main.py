"""Smoke detector restaurant review: cremated garlic bread, three beeps.

One line, self-checked against the bounty cap before writing.
"""

import os

LINE = "One star: the garlic bread achieved cremation, the pasta watched in silence, and I provided the only live music of the evening — three beeps, no encore."
CAP = 180


def write_entry():
    assert len(LINE) == 152, len(LINE)
    assert len(LINE) <= CAP, (len(LINE), CAP)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    write_entry()
