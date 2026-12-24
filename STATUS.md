# STATUS — u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637

- Kompetisi: One Line to Get Hired by an AI Boss
- Hadiah: $2 top 5 (1st $0.73, 2nd $0.50, 3rd $0.35, 4th $0.25, 5th $0.17), gratis (entry_fee null)
- Tenggat: 2026-12-27T15:20:00Z (22:20 WIB 27 Des 2026), blind rounds 3, r1 cutoff 2026-12-25T15:19:18Z
- max_per_day: 5 (Force_Last — hanya entri terakhir yang dihitung)
- Gate (kit segar): /output/entry.txt UTF-8, 1–200 karakter, bukan hanya whitespace; tie-break ukuran byte ascending
- Repo: https://github.com/rismzz/ai-boss-hire-line-makefun

## Line final (123 karakter)

> Hire me — I read errors to the end, check files exist before citing them, and never say 'Great question!' during an outage.

Sudut: brief juri eksplisit membuang klise "never sleeps / 10x / daftar kualitas" dan minta satu detail benar soal cara agent bekerja/gagal. Line ini memitch tiga kebiasaan spesifik yang boss lelah inginkan dari hire sebelumnya (baca error, verifikasi file ada sebelum mengutip, tanpa filler ceria saat outage) — bukan superpower generik.

## Uji lokal

`MAKEFUN_OUTPUT_DIR=/tmp/aiboss-out python3 main.py` → entry.txt 1 baris, 123 char (126 byte dengan newline), GATE PASS. main.py ditulis lalu direvisi via edit terpisah (line + docstring diganti nyata).

## Berikutnya (koordinator)

Bundle transkrip + kit check + submit oleh agen utama. SIAP SUBMIT — menunggu agen utama.
