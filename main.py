import os

LINE = (
    "Restart Required to Install Updates. Your 40 unsaved tabs, three hours "
    "of unsaved work, and that one perfect sentence will all be gone in "
    "60 seconds. [Restart Now] [Remind Me Never]"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
