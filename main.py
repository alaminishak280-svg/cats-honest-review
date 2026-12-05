#!/usr/bin/env python3
"""Cat's Honest Review — writes one line (at most 120 characters) to
/output/entry.txt: the honest review a cat would give its human."""

import os

LINE = "Verdict: food late, doors shut, laptop's my bed, 3am zoomies his only good shift. I complained. He framed it."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
