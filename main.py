"""
stock-bitcoin-one-liner — make.fun submission

Menulis satu baris prediksi satu tahun ke /output/entry.txt.
Entry: "AI stocks will outperform Bitcoin over the next 12 months:
earnings growth and institutional adoption create a fundamental tailwind
that pure speculation cannot match."

Aturan: 1-180 karakter, UTF-8, bukan whitespace saja.
"""

import argparse
import logging
import os

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger(__name__)

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

ENTRY_TEXT = (
    "AI stocks will outperform Bitcoin over the next 12 months: "
    "earnings growth and institutional adoption create a fundamental tailwind "
    "that pure speculation cannot match."
)


def parse_args() -> argparse.Namespace:
    """Parse argumen CLI."""
    parser = argparse.ArgumentParser(
        description="stock-bitcoin-one-liner — make.fun submission"
    )
    parser.add_argument(
        "--output",
        default=OUTPUT_FILE,
        help=f"Jalur output file (default: {OUTPUT_FILE})",
    )
    parser.add_argument(
        "--entry",
        default=ENTRY_TEXT,
        help="Teks entry yang akan ditulis",
    )
    return parser.parse_args()


def write_entry(text: str, path: str) -> None:
    """Tulis teks ke file yang ditentukan."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main() -> None:
    args = parse_args()
    write_entry(args.entry, args.output)


if __name__ == "__main__":
    main()
