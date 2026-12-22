"""Write the one-egg breakfast line for the make.fun bounty entry.

Tiny and deterministic: one line to /output/entry.txt, creating the
output directory if needed. No network, no input, no secrets.
"""

import os

# 150 characters: one addition (chili crisp) doing three jobs — frying
# fat, sauce, and crunch — so the upgrade stays genuinely simple.
LINE = (
    "Fry one egg in chili crisp until the edges lace and crackle, "
    "spoon the ruby oil over the jammy yolk, and slide it onto "
    "toast: five minutes, fireworks."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
