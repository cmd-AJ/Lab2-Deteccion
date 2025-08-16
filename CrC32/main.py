import sys

# Polinomio estándar CRC-32 (no reflejado)
POLY = 0x104C11DB7  # 33 bits, incluye el término x^32

def xor_division(msg_bits: str) -> str:
    dividend = msg_bits + "0"*32
    divisor = format(POLY, "b")
    dividend = list(dividend)

    for i in range(len(msg_bits)):
        if dividend[i] == "1":
            for j in range(len(divisor)):
                dividend[i+j] = str(int(dividend[i+j] != divisor[j]))

    return "".join(dividend[-32:])

def emisor(input_file: str):
    # Leer el mensaje binario desde el archivo
    with open(input_file, "r") as f:
        msg_bits = f.read().strip()

    crc = xor_division(msg_bits)
    transmitido = msg_bits + crc

    # Guardar el mensaje + CRC en el archivo de salida
    with open("../VerifCrC32/mensaje.txt", "w") as f:
        f.write(transmitido)

    print(f"Mensaje transmitido guardado en ../VerifCrC32/mensaje.txt, {transmitido}")

if len(sys.argv) < 2:
        print("Uso: python main.py <archivo_entrada.txt> ")
else:
        emisor(sys.argv[1])
