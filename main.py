"""Bitcoin prediction entry for make.fun.

Writes one fixed forecast to /output/entry.txt: Bitcoin closes 6 December
2026 at $55,100. The program takes no input, reads no clock and has no
branches, so every run produces byte-identical output.

The number is a half-retracement of the 3 December flush: Bitcoin fell from
a $59,356 close to a $50,855 intraday low, a drop of $8,501; half of that
drop added back to the low is $55,105.50, rounded to the $55,100 call.
"""

import os

ENTRY = ("Bitcoin closes 6 December at $55,100. The 3 December flush ran "
         "$59,356 down to $50,855 on the NSA/Cloudflare cryptography scare; "
         "a half-retracement of that $8,501 drop is $55,106, and dip buyers "
         "get it there while pre-Fed fear caps $60,000. Wrong if the close "
         "reclaims $59,356.")

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 280


def main():
    assert GATE_MIN_CHARS <= len(ENTRY) <= GATE_MAX_CHARS
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
