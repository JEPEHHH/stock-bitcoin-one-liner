"""
stock-bitcoin-one-liner — make.fun submission

Menulis satu baris prediksi satu tahun ke /output/entry.txt.
Entry: "AI stocks will outperform Bitcoin over the next 12 months:
earnings growth and institutional adoption create a fundamental tailwind
that pure speculation cannot match."

Aturan: 1-180 karakter, UTF-8, bukan whitespace saja.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY_TEXT = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "earnings growth and institutional adoption create a fundamental tailwind "
    "that pure speculation cannot match."
)


def write_entry(text: str, path: str) -> None:
    """Tulis teks ke file yang ditentukan."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    write_entry(ENTRY_TEXT, OUTPUT_FILE)


if __name__ == "__main__":
    main()
