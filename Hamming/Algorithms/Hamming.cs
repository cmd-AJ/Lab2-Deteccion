using System;
using System.Collections.Generic;

public class Hamming
{
    public static string HammingAlgo(string bite, int length)
    {
        // Step 1: Calculate number of parity bits r
        int r = encontrarR(length);
        int totalLength = length + r;

        Console.WriteLine($"Data length: {length}, Parity bits: {r}, Total length: {totalLength}");

        // Step 2: Create array for Hamming code (1-based indexing)
        char[] hammingCode = new char[totalLength + 1]; // Adding 1 for 1-based indexing

        // Step 3: Insert data bits into non-parity positions
        int dataIndex = 0;
        for (int i = 1; i <= totalLength; i++)
        {
            // Skip positions that are powers of two (parity positions)
            if (!IsPowerOfTwo(i))
            {
                hammingCode[i] = bite[dataIndex];
                dataIndex++;
            }
        }

        // Step 4: Calculate parity bits
        for (int i = 0; i < r; i++)
        {
            int parityPos = 1 << i; // 1,2,4,8,... (positions for parity bits)
            int parity = 0;

            // Check for bits that affect the parity bit (positions that have a 1 at bit i)
            for (int j = 1; j <= totalLength; j++)
            {
                if ((j & parityPos) != 0)
                {
                    if (hammingCode[j] == '1')
                        parity ^= 1; // XOR to calculate parity
                }
            }

            // Assign parity bit
            hammingCode[parityPos] = parity == 1 ? '1' : '0';
        }

        // Step 5: Build final Hamming code string
        string result = new string(hammingCode, 1, totalLength); // Skip the 0th index (1-based indexing)
        Console.WriteLine($"Hamming code: {result}");
        return result;
    }

    // Method to find number of parity bits (r)
    private static int encontrarR(int numerolong)
    {
        int r = 0;
        // Loop to calculate number of parity bits needed
        while ((numerolong + r + 1) > (1 << r))
        {
            r++;
        }
        return r;
    }

    // Helper method to check if a number is a power of two
    private static bool IsPowerOfTwo(int x) => (x & (x - 1)) == 0;

}
