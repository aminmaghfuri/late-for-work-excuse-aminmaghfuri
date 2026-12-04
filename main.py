"""Entry for One Line Only: The Late-for-Work Excuse Contest.

Writes the winning excuse to /output/entry.txt.
Winner: candidate A (97 karakter), Mika SIAP SUBMIT — round-robin 7-0.
"""

import os

ENTRY_TEXT = "Sorry I'm late — my GPS took me to a job interview I never applied for, and the offer was better."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
