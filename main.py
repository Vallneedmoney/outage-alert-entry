"""Entry for make.fun's Funniest Three-Word Production Outage Alert bounty.

Writes one line to /output/entry.txt: exactly three words of alert, then a
brief parenthetical reason. The dread is in the understatement: root access
is terrifying, but the euphemism for dropping tables is what pages you.
"""

import os

LINE = "Intern Has Root (he is 'cleaning up' old tables)"


def main():
    assert 1 <= len(LINE) <= 140
    # Form gate: exactly three words before the parenthesis, one line only.
    assert len(LINE.split(" (")[0].split()) == 3
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
