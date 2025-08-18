using System;

class Program
{
    static void Main(string[] args)
    {
        Console.WriteLine("Numero de argumentos: " + args.Length);

        if (args.Length >= 1)
        {

            string filePath = args[0];

            if (!File.Exists(filePath))
            {
                Console.WriteLine($"File not found: {filePath}");
                return;
            }


            foreach (string line in File.ReadLines(filePath))
            {

                string codif = Hamming.HammingAlgo(line, line.Length);
                
                File.AppendAllText("../Decoding-Hamming/Hammingoutput.txt", codif + Environment.NewLine);
                
                
            }

            




        }
        else
        {
            Console.WriteLine("Error se necesita un argumento o path del archivo de texto, \nUso: dotnet run file.txt");
            return;
        }
    }
}