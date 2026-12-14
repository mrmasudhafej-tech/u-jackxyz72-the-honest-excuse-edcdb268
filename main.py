"""The Honest Excuse — one line for the boss, written to /output/entry.txt."""

import os

# Honest, specific, and accountable: confession first, finished draft promised.
LINE = "Sorry, I missed the deadline — I scheduled it for Efficient Me, but Regular Me showed up all week, reorganized his tabs, called that 'getting started,' and you'll have the finished draft by noon."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
