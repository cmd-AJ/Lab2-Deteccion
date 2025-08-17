# crc32_from_input.py
# Usage: python crc32_from_input.py input.txt
# Reads a bitstring from the given file, computes CRC-32 via polynomial long-division (MSB-first),
# prints the message, CRC, and final frame, and writes the frame to ../VerifCrC32/mensaje.txt

import sys
import os

# 33-bit generator polynomial from your PDF (degree 32, leading 1 included).
GEN_POLY_33 = int("100000100110000010001110110110111", 2)  # 0x104C11DB7

def crc32_division_bits(msg_bits: str) -> str:
    """Compute CRC-32 remainder via polynomial long-division (MSB-first)."""
    working = int(msg_bits + "0" * 32, 2)
    total_len = len(msg_bits) + 32
    gen_len = GEN_POLY_33.bit_length()  # 33 bits

    for shift in range(total_len - gen_len, -1, -1):
        if (working >> (shift + gen_len - 1)) & 1:
            working ^= (GEN_POLY_33 << shift)

    remainder = working & ((1 << 32) - 1)
    return f"{remainder:032b}"

def build_frame_bits(msg_bits: str):
    """Return (frame_bits, crc_bits) where frame = message || CRC bits."""
    crc_bits = crc32_division_bits(msg_bits)
    return msg_bits + crc_bits, crc_bits

def main():
    if len(sys.argv) < 2:
        print("Uso: python crc32_from_input.py archivo.txt")
        return

    filename = sys.argv[1]

    try:
        with open(filename, "r", encoding="utf-8") as f:
            msg_bits = f.readline().strip()
    except FileNotFoundError:
        print(f"No se encontró el archivo: {filename}")
        return

    if not msg_bits or not all(c in "01" for c in msg_bits):
        print("El archivo debe contener solo '0' y '1' en una línea.")
        return

    frame_bits, crc_bits = build_frame_bits(msg_bits)

    print("Mensaje (bits):   ", msg_bits)
    print("CRC-32 (32 bits): ", crc_bits)
    print("Trama final:      ", frame_bits)

    # Write to ../VerifCrC32/mensaje.txt (relative to current working directory)
    out_dir = os.path.join("..", "VerifCrC32")
    out_path = os.path.join(out_dir, "mensaje.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as out:
        out.write(frame_bits + "\n")

    print(f"\nTrama escrita en: {out_path}")

if __name__ == "__main__":
    main()
