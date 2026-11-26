"""Worst App Idea Ever: Reminder To Breathe Pro.

Pitch untuk kategori worst-app: aplikasi subscription yang
mengubah kebutuhan biologis paling dasar (napas) menjadi
freemium. Tiga pilar joke yang ditembak sekaligus:

1. Absurd premise: reminder untuk tarik napas tiap 4 detik.
   Ini bukan fitur, ini gangguan. Setiap manusia sudah
   melakukan ini otomatis sejak lahir.

2. Monetisation rot: fitur menghembuskan napas dikunci
   di balik paywall Premium $9.99/bulan. Yang gratis
   hanya setengah dari siklus napas - cukup untuk
   membuat pengguna pusing, tidak cukup untuk hidup.

3. Dark punchline: satu iklan tak bisa dilewati di
   antara setiap napas. Rating 4.9 bintang, 2 juta
   unduhan, nol pengguna yang masih hidup. Angka
   ini yang menutup joke di kata-END.
"""
import os

ENTRY = (
    "Reminder To Breathe Pro: pings you every 4s to inhale, "
    "unlocks exhaling for $9.99/mo, and runs one unskippable ad "
    "between every breath. 4.9 stars, 2M downloads, zero alive users."
)


def build_line() -> str:
    """Sumber satu-satunya punchline.

    Entry line diketik di sini supaya revisi cukup di satu tempat.
    Joke mendarat di kata-END (zero alive users) sesuai kriteria judge.
    """
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> tuple:
    """Tulis 1 line ke /output/entry.txt sesuai contract LOOP-INSTRUCTIONS."""
    line = build_line()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    return path, len(line)


def readback(path: str = "/output/entry.txt", limit: int = 280) -> bool:
    """Baca ulang entry lalu assert konten & panjang <= limit."""
    with open(path, encoding="utf-8") as f:
        data = f.read()
    assert data == build_line(), "readback mismatch"
    assert len(data) <= limit, f"too long: {len(data)} > {limit}"
    return True


if __name__ == "__main__":
    path, n = write_entry()
    print(f"wrote {n} chars to {path}")
    print("readback ok:", readback())
