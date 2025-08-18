using System;
using System.IO;
using System.Text.RegularExpressions;

class CRC32Verify
{
    // Polinomio estándar CRC-32 (IEEE, no reflejado; incluye x^32)
    const ulong POLY = 0x104C11DB7UL; // 33 bits

    static string ComputeCRC32Bits(string msgBits)
    {
        string dividend = msgBits + new string('0', 32);
        string divisor  = Convert.ToString((long)POLY, 2); // 33 bits

        char[] w = dividend.ToCharArray();
        int msgLen = msgBits.Length;

        for (int i = 0; i < msgLen; i++)
        {
            if (w[i] == '1')
            {
                for (int j = 0; j < divisor.Length; j++)
                {
                    w[i + j] = (w[i + j] == divisor[j]) ? '0' : '1';
                }
            }
        }
        return new string(w, w.Length - 32, 32);
    }

    static void Main()
    {
        string path = Path.Combine("..", "VerifCrC32", "mensaje.txt");

        if (!File.Exists(path))
        {
            Console.WriteLine("No existe el archivo: " + path);
            return;
        }

        string[] lines = File.ReadAllLines(path);

        if (lines.Length == 0)
        {
            Console.WriteLine("El archivo está vacío.");
            return;
        }

        Console.WriteLine("Verificando tramas en: " + path + "\n");

        int lineaNum = 1;
        foreach (string rawLine in lines)
        {
            string frameBits = rawLine.Trim();
            frameBits = Regex.Replace(frameBits, @"\s+", ""); // quitar espacios

            if (frameBits.Length < 33 || !Regex.IsMatch(frameBits, "^[01]+$"))
            {
                Console.WriteLine($"Línea {lineaNum}: inválida (contiene caracteres no binarios o demasiado corta).");
            }
            else
            {
                string mensaje = frameBits.Substring(0, frameBits.Length - 32);
                string crcRecibido = frameBits.Substring(frameBits.Length - 32);
                string crcCalculado = ComputeCRC32Bits(mensaje);

                Console.WriteLine($"Línea {lineaNum}:");
                Console.WriteLine($"  Mensaje (sin CRC): {mensaje}");
                Console.WriteLine($"  CRC recibido:      {crcRecibido}");
                Console.WriteLine($"  CRC calculado:     {crcCalculado}");

                if (crcRecibido == crcCalculado)
                    Console.WriteLine(" Mensaje válido (sin errores detectados).\n");
                else
                    Console.WriteLine(" Mensaje inválido (CRC no coincide).\n");
            }
            lineaNum++;
        }
    }
}
