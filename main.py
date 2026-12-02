"""Apakah semua air sama? -- make.fun program/v1 entry.

Menulis satu baris jawaban (Bahasa Indonesia) ke /output/entry.txt.

Angle V1 (keluarga mekanisme: pembalikan klaim sehat vs bukti hidup):
air mineral mahal dibilang sehat, air sumur nenek gratis dibilang kotor,
padahal nenek -- peminum air sumur itu -- berumur 92 tahun dan masih
marah-marah. Objek spesifik + saksi bernama + angka exact + beat kedua.
"""

import os
import sys

ENTRY = (
    "Tidak sama: air mineral Rp20 ribu dibilang sehat, "
    "air sumur nenek gratis dibilang kotor\u2014"
    "padahal nenekku 92 tahun dan masih marah-marah."
)

MAX_CHARS = 140


def validate(text):
    """Gate lokal: 1-140 karakter, bukan whitespace saja, satu baris."""
    if not text or not text.strip():
        raise ValueError("entry kosong")
    if len(text) > MAX_CHARS:
        raise ValueError("entry %d karakter, melebihi %d" % (len(text), MAX_CHARS))
    if "\n" in text or "\r" in text:
        raise ValueError("entry harus satu baris")
    if text != text.strip():
        raise ValueError("entry tidak boleh berawalan/berakhiran spasi")
    return text


def write_entry(path, text):
    """Tulis langsung (tanpa tempfile) supaya collector user 65534 bisa baca."""
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        back = fh.read().decode("utf-8")
    if back != text:
        raise ValueError("round-trip entry.txt tidak cocok")


def main():
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    write_entry(path, text)
    sys.stdout.write("wrote %s (%d chars)\n" % (path, len(text)))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        sys.stderr.write("entry tidak valid: %s\n" % exc)
        raise SystemExit(1)
