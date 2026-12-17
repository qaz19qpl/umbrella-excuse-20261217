"""Write the umbrella's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I didn't vanish — I eloped with the wind, who at least wanted me open; "
    "you only remember me once you're already soaked, then leave me "
    "dripping in a taxi like a shameful secret."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
