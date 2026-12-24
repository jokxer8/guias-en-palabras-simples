# Rectifica tu solución · Capítulo 02

[← Capítulo](../capitulos/02-crea-y-ejecuta-un-proyecto-framework.md) · [Pistas](02-pistas.md)

~~~csharp
using System;
class Program
{
    static void Main()
    {
        int cajaA = 16;
        int cajaB = 8;
        int total = cajaA + cajaB;
        Console.WriteLine("Lápices: " + total);
    }
}
~~~

Resultado esperado: `Lápices: 24`; cambia cajaA a 0 y espera `Lápices: 8`. Compilar sin el punto y coma debe generar un error de sintaxis. Restáuralo antes de ejecutar. Entrega la versión de destino, el resultado y el diagnóstico real si tienes entorno; de lo contrario, indica que es una predicción.
