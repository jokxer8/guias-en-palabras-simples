# 02 · Rectifica tu solución

[← Capítulo](../capitulos/02-crea-y-ejecuta-un-proyecto-framework.md) · [Capítulos](../capitulos/README.md)

Consulta estas alternativas cuando tengas una predicción y un intento. No constituyen nuevas pruebas de ejecución.

<details><summary>Reto fácil · Respuesta y razonamiento</summary>

11 y evidencia Framework 4.8 del proyecto; no es prueba con .NET moderno.

</details>

<details><summary>Reto intermedio · Solución orientativa</summary>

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

<details><summary>Reto difícil · Contraste, corrección y límites</summary>

26 y 12; diagnóstico de compilación precede ejecución, restaurar y recompilar.

**Diagnóstico orientativo:** No sale el resultado actualizado: revisa errores de compilación y proyecto de inicio antes de usar un binario anterior.

Repite con otra entrada que preserve la misma regla. Si hay una alternativa equivalente, compárala usando los mismos casos antes de elegir.

</details>

Registra qué ayuda necesitaste y qué comprobarás mañana. Una consulta de la solución no acredita autonomía.
