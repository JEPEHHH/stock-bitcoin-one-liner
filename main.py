"""stock-bitcoin-one-liner — make.fun submission

# Prediction based on earnings growth analysis
Menulis satu baris prediksi satu tahun ke /output/entry.txt.
Entry: "AI stocks will outperform Bitcoin over the next 12 months: earnings growth and institutional adoption create a fundamental tailwind that pure speculation cannot match."

Aturan: 1-180 karakter, UTF-8, bukan whitespace saja.
"""
import argparse
import os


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
    os.makedirs("/output", exist_ok=True)
    with open(args.output, "w") as f:
        f.write(args.entry)


if __name__ == "__main__":
    main()
