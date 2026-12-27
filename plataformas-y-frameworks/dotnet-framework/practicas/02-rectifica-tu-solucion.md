# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-crea-y-ejecuta-un-proyecto-framework.md) · [Pistas](02-pistas.md)

Contrasta una práctica a la vez después de resolverla. Los resultados que siguen son modelos razonados; una prueba técnica necesita ejecución en el entorno indicado.

<details>
<summary>Fácil · Suma</summary>

11, destino Framework 4.8. Si no compila revisa punto y coma; no presentes ejecución .NET moderno como Framework.

</details>

<details>
<summary>Intermedia · Dos cajas</summary>

24 y 8. Quitar ; genera error de sintaxis; restaura y recompila, verifica salida nueva; registra entorno real.

</details>

<details>
<summary>Difícil · Cajas</summary>

26 y 12. Si falta ; no se genera nuevo ejecutable; si sale valor anterior no lo cuentes como prueba. Restaura, build correcto y ejecuta ese proyecto.

</details>

<details>
<summary>Implementación orientativa del reto intermedio</summary>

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

</details>

Registra tu grado de autonomía (0–4) y repite con la recuperación del capítulo.
