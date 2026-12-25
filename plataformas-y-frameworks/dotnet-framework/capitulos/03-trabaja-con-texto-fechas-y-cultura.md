# 03 · Trabaja con texto, fechas y cultura

[← Capítulo 02](02-crea-y-ejecuta-un-proyecto-framework.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 04 · Organiza datos con colecciones, tipos y LINQ

En una librería, un precio debe conservar su valor aunque cambie el separador decimal que usamos al mostrarlo. También queremos limpiar espacios de un título y representar la fecha de una entrega sin ambigüedad. Hoy aprenderás a separar el dato de su presentación.

## Las piezas que vas a usar

- Conservamos `class Program`, `static void Main()`, `using`, las llaves, el signo de asignación `=`, las comillas, el punto y coma y `Console.WriteLine` del [capítulo anterior](02-crea-y-ejecuta-un-proyecto-framework.md).
- `string` es texto. `titulo.Trim()` devuelve un texto sin espacios al principio ni al final; no modifica la cadena original. El punto accede al método, los paréntesis vacíos indican que no le damos argumentos. `ToUpperInvariant()` transforma las letras sin depender de la configuración regional, útil para códigos internos, no necesariamente para nombres de personas.
- `DateTime` representa una fecha y hora. `new DateTime(2027, 1, 6)` crea un valor que contiene el año, el mes y el día; la coma separa cada argumento y `new` crea el valor. No interpreta una fecha escrita como texto.
- `decimal` almacena cantidades decimales. La letra `m` al final de `12.5m` indica un literal decimal en C#; el punto en el código separa la parte entera y fraccionaria.
- `CultureInfo` describe reglas regionales para representar valores. `using System.Globalization;` permite escribir ese nombre directamente. `new CultureInfo("es-ES")` selecciona convenciones españolas y `new CultureInfo("en-US")` las estadounidenses; el guion es parte de sus nombres, no una resta. `CultureInfo.InvariantCulture` es una cultura estable para intercambios técnicos.
- `ToString("0.00", cultura)` convierte un número a texto con dos posiciones decimales. Los ceros son marcadores, no números que se sumen; el punto del patrón se convierte al separador regional. Para fechas, `"yyyy-MM-dd"` indica año de cuatro cifras, mes y día de dos; las letras distinguen mayúsculas y minúsculas (`MM` es mes). Las comas separan el patrón y la cultura.
- En `"Etiqueta: " + dato`, el signo más une texto y valor convertido a texto, igual que en el capítulo 02. Queremos entregar fechas y precios ya formateados al mensaje.

### ¿Por qué?

La fecha «06/01/2027» podría entenderse como enero o junio. Un número presentado con coma decimal no debe almacenarse como texto para calcular.

### ¿Para qué?

Para mostrar un mismo valor según una cultura elegida, crear fechas sin ambigüedad y conservar el dato original.

### ¿Cómo?

Crea una aplicación de consola nueva de C# con destino .NET Framework 4.8 como en el capítulo 02. Escribe el siguiente programa en Program.cs, no en la consola. Antes de compilar, predice qué espacios se eliminan, qué cambia con la cultura y qué se mantiene.

~~~csharp
using System;
using System.Globalization;

class Program
{
    static void Main()
    {
        string titulo = "  Cuaderno azul  ";
        string limpio = titulo.Trim();
        DateTime entrega = new DateTime(2027, 1, 6);
        decimal precio = 12.5m;
        CultureInfo espana = new CultureInfo("es-ES");
        CultureInfo estadosUnidos = new CultureInfo("en-US");

        Console.WriteLine(limpio.ToUpperInvariant());
        Console.WriteLine(entrega.ToString("yyyy-MM-dd", CultureInfo.InvariantCulture));
        Console.WriteLine(precio.ToString("0.00", espana));
        Console.WriteLine(precio.ToString("0.00", estadosUnidos));
    }
}
~~~

Compila y ejecuta sin depuración. La salida esperada es:

~~~text
CUADERNO AZUL
2027-01-06
12,50
12.50
~~~

Cambia el precio a 3m: predice las dos últimas líneas. Después cambia el día a 8 y consulta la fecha. Si usas un mes 13, el constructor produce una excepción al ejecutar: no es una fecha válida, aunque el código pueda compilar. Revierte el cambio de prueba.

![Recorrido: Dato original, Tipo y formato, Salida verificable.](../assets/mapa-03.svg)

### ¿Cuándo usarlo?

Al preparar informes, recibir datos de distintas regiones o generar una representación técnica de fechas. No alteres la cultura global del equipo para corregir una sola salida.

### Práctica

Una papelería de prueba tiene la descripción «  Papel blanco  », una entrega del 14 de febrero de 2027 y un precio de 4.25. Crea tu propia salida con texto limpio, fecha fija y ambos formatos decimales. Cambia el precio a cero y verifica que las dos representaciones conservan el mismo valor. Explica por qué mostrar un precio no cambia la variable decimal.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Los resultados son esperados, no pruebas ejecutadas.

Fuentes: [Formato de fechas](https://learn.microsoft.com/en-us/dotnet/standard/base-types/standard-date-and-time-format-strings) · [Formatos personalizados de números](https://learn.microsoft.com/en-us/dotnet/standard/base-types/custom-numeric-format-strings).

[← Capítulo 02](02-crea-y-ejecuta-un-proyecto-framework.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 04 · Organiza datos con colecciones, tipos y LINQ
