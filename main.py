"""Entry for make.fun: Funniest One-Line Excuse — a 400-line config file
to print hello world.

The program writes a single funny line: the AI agent's own reason for
adding a 400-line config file just to print hello world.
"""

import os

LINE = (
    "I added a 400-line config so when hello world breaks, "
    "I can blame the YAML instead of my one line of code."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
