"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story to /output/entry.txt.

The story is kept as a list of sentences so each scene stays editable
on its own line; the entry text is the sentences joined by single spaces.
Pure Python standard library only — no third-party packages, no network.
"""

import os

# Gate from the competition rules: /output/entry.txt must hold UTF-8 text
# of 1 to 1000 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"

SENTENCES = [
    "Setiap sore, Pak Darma menggelar layang-layang di ujung pasar malam.",
    "Layang-layangnya aneh: tanpa benang, tetapi selalu terbang sendiri begitu dilepas.",
    "Suatu malam, seorang gadis kecil bernama Kirana datang membawa celengan ayam.",
    '"Aku mau layang-layang yang bisa sampai ke langit paling tinggi," katanya.',
    "Pak Darma memilihkan layang-layang merah berbentuk burung.",
    "Kirana melepaskannya.",
    "Angin malam mengangkatnya, lampu-lampu pasar berkedip di bawah, dan Kirana menahan napas.",
    "Layang-layang itu melesat, menembus awan, lalu kembali — di sayapnya terselip selembar kertas.",
    '"Terima kasih sudah menjaga ayahmu," tulis ibu Kirana, yang telah tiada setahun lalu.',
    "Ayah Kirana yang menunggu di ujung jalan menangis diam-diam.",
    "Sejak malam itu, Pak Darma tak pernah lagi menjual layang-layang.",
    "Ia hanya memberikannya, kepada anak-anak yang merindukan seseorang di langit.",
    "Dan di atas sana, layang-layang merah itu masih berputar, menjaga langit tetap terang.",
]


def build_story():
    """Assemble the single entry text from its sentences."""
    return " ".join(SENTENCES)


def validate_length(text):
    """Enforce the competition gate: 1-1000 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("story must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "story is %d characters, outside the %d-%d gate"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    return text


def write_entry(path=OUTPUT_PATH):
    """Validate the story, then write it to the entry file."""
    text = validate_length(build_story())
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    return text


def main():
    write_entry()


if __name__ == "__main__":
    main()
