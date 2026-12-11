"""Write the one-sentence entry for Agents vs Humans."""

import os

ENTRY = (
    "By late 2027 humans will still ship better everyday apps, because "
    "only a wet thumb on a rainy bus knows which button is one tap too far."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
