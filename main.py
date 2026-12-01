"""One-Star Reviews of Planet Earth — make.fun entry.

Setup: Earth takes 365.25 days to orbit the sun, so the calendar
drifts a quarter-day every year. Punchline: every four years the
planet quietly sneaks in an extra day and calls it February 29 —
presented as a billing-style grievance, with "no refund" as the
one-star-review closer. Three beats: the fact (365.25 days),
the sneak (an extra day, February 29), and the complaint
(no refund) — a cosmic customer-service grievance in one line.

    "One star. Earth takes 365.25 days to circle the sun, so every four years it sneaks in an extra day and calls it February 29 — no refund."
"""

TEXT = "One star. Earth takes 365.25 days to circle the sun, so every four years it sneaks in an extra day and calls it February 29 — no refund."

# Batas panjang bounty: satu baris, di bawah 160 karakter.
# TEXT dipilih 136 karakter.
MAX_LEN = 159


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan teks lolos gate bounty: satu baris, 1-159 karakter.

    Gate bounty mewajibkan entri berupa satu baris teks di bawah
    160 karakter, jadi newline apa pun harus ditolak di sini
    sebelum file ditulis — bukan cuma panjangnya yang dicek.
    """
    assert "\n" not in text, "teks harus satu baris (ada newline)"
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    save_line(TEXT)
    back = open("/output/entry.txt", encoding="utf-8").read()
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(f"OK: {n} karakter -> /output/entry.txt")


if __name__ == "__main__":
    main()
