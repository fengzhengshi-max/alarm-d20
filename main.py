import os

ENTRY = (
    "★★★★★ It glows all night, shrieks at 6:30, and one blind slap "
    "on snooze rents my own sleep back nine minutes at a time."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
