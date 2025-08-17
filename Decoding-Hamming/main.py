import sys

def find_parity_error(hamming_code):
    n = len(hamming_code)
    error_position = 0
    syndrome_bits = [] 

    r = 1
    while 2 ** (r - 1) < n + 1:
        parity_pos = 2 ** (r - 1)  # posición de paridad 
        parity = 0

        for i in range(1, n + 1):  
            if i & parity_pos:  
                parity ^= int(hamming_code[i - 1])

        if parity != 0:
            error_position += parity_pos
            syndrome_bits.append(parity_pos)
        r += 1

    return error_position, syndrome_bits


def check_hamming_file(file_path):
    with open(file_path, 'r') as file:
        for line_number, line in enumerate(file, 1):
            hamming_code = line.strip()
            if not hamming_code:
                continue

            print(f"\nLinea {line_number}: Codigo original: {hamming_code}")

            error_position, syndrome_bits = find_parity_error(hamming_code)

            if error_position == 0:
                print("El codigo de Hamming es valido (no hay errores detectado).")
            else:
                string_index = error_position - 1  # 0-based
                wrong_bit = hamming_code[string_index]

                print(f"Error detectado en la posición: {error_position} (1-based).")
                print(f"En el index: {string_index} (0-based).")
                print(f"Bit erroneo es: {wrong_bit}")
                print(f"Posibles bits: {syndrome_bits}")

                if error_position & (error_position - 1) == 0:
                    print("Error occurrido en un bit de paridad.")
                else:
                    print("Error occurrido en un bit de no paridad.")

                hamming_code = list(hamming_code)
                hamming_code[string_index] = '0' if wrong_bit == '1' else '1'
                corrected_code = ''.join(hamming_code)
                print(f"Posible correction si existe dos o más errores: {corrected_code}")

                check_after, _ = find_parity_error(corrected_code)
                if check_after == 0:
                    print("Corregido.")
                else:
                    print("ERROR: Multiples errores detectados")


if len(sys.argv) != 2:
    print("Usage: python main.py <file.txt>")
    sys.exit(1)

file_path = sys.argv[1]
check_hamming_file(file_path)
