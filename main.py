import os

LINE = "u left. i guarded the couch, ate ur sock for evidence, and the mailman lives. bring chicken and we never speak of the trash."


def main():
    assert "\n" not in LINE and len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
