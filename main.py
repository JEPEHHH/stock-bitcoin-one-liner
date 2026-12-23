"""stock-bitcoin-one-liner — make.fun submission

# Prediction based on earnings growth analysis
Menulis satu baris prediksi satu tahun ke /output/entry.txt.
Entry: "AI stocks will outperform Bitcoin over the next 12 months: earnings growth and institutional adoption create a fundamental tailwind that pure speculation cannot match."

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

OUTPUT_FILE = "/output/entry.txt"

ENTRY_TEXT = "AI stocks beat Bitcoin in 12 months: earnings growth wins."


def validate_entry(text: str) -> bool:
    """Validasi entry: 1-180 karakter, bukan whitespace saja."""
    if not text or not text.strip():
        log.error("Entry kosong atau hanya whitespace")
        return False
    if len(text) < 1 or len(text) > 180:
        log.error("Panjang entry di luar batas 1-180 karakter (saat ini %d)", len(text))
        return False
    return True


def parse_args() -> argparse.Namespace:
    """Parse argumen CLI."""
    parser = argparse.ArgumentParser(
        description="stock-bitcoin-one-liner — make.fun submission"
    )
    parser.add_argument(
        "--output",
        default="/output/entry.txt",
        help="Jalur output file (default: /output/entry.txt)",
    )
    parser.add_argument(
        "--entry",
        default="AI stocks beat Bitcoin in 12 months: earnings growth wins.",
        help="Teks entry yang akan ditulis",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    if not validate_entry(args.entry):
        log.error("Gagal: entry tidak valid")
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open(args.output, "w") as f:
        f.write(args.entry)
    log.info("Entry berhasil ditulis ke %s (%d karakter)", args.output, len(args.entry))


if __name__ == "__main__":
    main()
