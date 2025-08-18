import sys
import os

GEN_POLY_33 = int("100000100110000010001110110110111", 2)  # 0x104C11DB7

def crc32_division_bits(msg_bits: str) -> str:
    working = int(msg_bits + "0" * 32, 2)
    total_len = len(msg_bits) + 32
    gen_len = GEN_POLY_33.bit_length()  # 33 bits

    for shift in range(total_len - gen_len, -1, -1):
        if (working >> (shift + gen_len - 1)) & 1:
            working ^= (GEN_POLY_33 << shift)

    remainder = working & ((1 << 32) - 1)
    return f"{remainder:032b}"

def build_frame_bits(msg_bits: str):
    crc_bits = crc32_division_bits(msg_bits)
    return msg_bits + crc_bits, crc_bits

def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py archivo.txt")
        return

    filename = sys.argv[1]

    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"No se encontró el archivo: {filename}")
        return

    # Validate all lines
    for i, line in enumerate(lines, 1):
        if not all(c in "01" for c in line):
            print(f"Línea {i} inválida (solo se permiten '0' y '1'): {line}")
            return

    # Prepare output dir
    out_dir = os.path.join("..", "VerifCrC32")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "mensaje.txt")

    with open(out_path, "w", encoding="utf-8") as out:
        for i, msg_bits in enumerate(lines, 1):
            frame_bits, crc_bits = build_frame_bits(msg_bits)

            print(f"\nLínea {i}:")
            print("Mensaje (bits):   ", msg_bits)
            print("CRC-32 (32 bits): ", crc_bits)
            print("Trama final:      ", frame_bits)

            out.write(frame_bits + "\n")

    print(f"\nTodas las tramas fueron escritas en: {out_path}")



main()
