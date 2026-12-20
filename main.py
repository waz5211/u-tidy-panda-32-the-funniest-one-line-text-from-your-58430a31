#!/usr/bin/env python3
"""Write one deadpan alarm-clock line (under 140 chars) to /output/entry.txt."""
import os

LINE = "Fifth snooze: the blanket has custody, the floor is cold, your 9 a.m. meeting looms, and last night's gym promise is officially dead."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
