#!/usr/bin/env python3
"""The Microwave's Best Excuse — writes the microwave's one-line excuse."""
import os

ENTRY = "I spun your plate 47 times and the soup stayed cold, so I am officially blaming the magnetron, the power company, and your ex for unplugging my feelings."
# One sentence, one line: a measured count (47 spins) plus an escalating blame list.

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
