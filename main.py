"""The Houseplant's Long Memory — entry program.

Writes the selected entry text to /output/entry.txt as UTF-8.
The gate guard mirrors the competition limits before writing.
"""
import os

ENTRY_TEXT = 'I would wave, but this leaf has been drooping since Thursday and, unlike some of us, it keeps its commitments.'
LIMIT = 200


def validate(text: str) -> str:
    if not text or not text.strip():
        raise ValueError("entry must not be blank")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} characters; limit is {LIMIT}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 and ch not in "\n\r\t" for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate(ENTRY_TEXT)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
