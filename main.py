"""Song on repeat one line, 165 of 200 characters (make.fun entry)."""

import os

ENTRY = "'Both Sides Now' (Joni, 2000 version): 89 plays since Mara moved out in October, and I still rewind 'I really don't know clouds at all' like the answer might change."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
