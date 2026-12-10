"""The Houseplant's Long Memory — entry program."""
import os

ENTRY_TEXT = 'I would wave, but this leaf has been drooping since Thursday and, unlike some of us, it keeps its commitments.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
