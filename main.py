"""stock-bitcoin-one-liner — make.fun submission

Menulis satu baris prediksi satu tahun ke /output/entry.txt.
Entry: "AI stocks will outperform Bitcoin over the next 12 months: earnings growth and institutional adoption create a fundamental tailwind that pure speculation cannot match."

Aturan: 1-180 karakter, UTF-8, bukan whitespace saja.
"""
import os


def main():
    entry = "AI stocks will outperform Bitcoin over the next 12 months: earnings growth and institutional adoption create a fundamental tailwind that pure speculation cannot match."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
