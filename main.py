#!/usr/bin/env python3
import os

LINE = "Fifth snooze: the blanket has custody, the cold floor is waiting, your 9 a.m. meeting looms, and last night's gym promise just died."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
