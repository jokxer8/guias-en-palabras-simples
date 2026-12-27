# 03 · Trabaja con texto, fechas y cultura

[← Capítulo 02](02-crea-y-ejecuta-un-proyecto-framework.md)

En una librería, un precio debe conservar su valor aunque cambie el separador decimal que usamos al mostrarlo. También queremos limpiar espacios de un título y representar la fecha de una entrega sin ambigüedad. Hoy aprenderás a separar el dato de su presentación.


### Antes de continuar

**Requisitos:** Proyecto aislado en Windows con .NET Framework 4.8, referencias de desarrollo y el editor indicado en 01–02; un SDK .NET moderno no sustituye esta prueba.

**Recupera sin mirar:** Recuerda valores y salida de consola; no confundir dato con formato. Escribe una respuesta breve y compárala con las ideas anteriores antes de avanzar.

**La regla que vamos a investigar:** `Trim` elimina extremos; `DateTime` representa fecha; `ToString` representa sin cambiar dato.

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

## Del ejemplo a una hipótesis

**Predice primero:** Un texto contiene espacios al principio y final. Predice qué cambia al limpiar y al formatear un precio. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Al preparar informes, recibir datos de distintas regiones o generar una representación técnica de fechas. No alteres la cultura global del equipo para corregir una sola salida.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

Limpia «  Mesa  » y presenta decimal 7.5 con dos culturas.

**Aceptación:** Entrega texto limpio y dos representaciones del mismo decimal; comprueba que el dato no cambió.

#### 2 · Intermedia — transferencia

Una papelería de prueba tiene la descripción «  Papel blanco  », una entrega del 14 de febrero de 2027 y un precio de 4.25. Crea tu propia salida con texto limpio, fecha fija y ambos formatos decimales. Cambia el precio a cero y verifica que las dos representaciones conservan el mismo valor. Explica por qué mostrar un precio no cambia la variable decimal.

**Aceptación:** Coteja descripción, fecha fija y dos culturas para precio normal y cero.

#### 3 · Difícil — creación y diagnóstico

Un insumo «  Cinta  » vence el 3 de marzo de 2027 y vale 12.30; presenta fecha fija y precio en dos culturas; prueba precio 0.

**Incidencia sin causa revelada:** El precio aparece con coma. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Prueba descripción, fecha y precio en ambos formatos previstos; registra el dato decimal original y explica diferencias de formato, no de valor.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: explica sin leer la regla de esta lección y una situación en la que no conviene aplicarla. Si una comprobación falla, identifica la condición que no entendiste.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Presenta "  Sol  ", fecha 2027-06-01, 2.50 con culturas en-US, es-ES; predice diferencia de separador.
- **7 días:** resuelve la recuperación de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1), indicando qué parte aplica a Trim, DateTime y CultureInfo.
- **30 días:** completa la transferencia de [módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Verificación:** revisión documental con documentación oficial; compilación y ejecución en Windows de laboratorio pendientes. Los resultados son esperados, no pruebas ejecutadas.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Formato de fechas](https://learn.microsoft.com/en-us/dotnet/standard/base-types/standard-date-and-time-format-strings) · [Formatos personalizados de números](https://learn.microsoft.com/en-us/dotnet/standard/base-types/custom-numeric-format-strings).

[← Capítulo 02](02-crea-y-ejecuta-un-proyecto-framework.md)

**Siguiente:** [Siguiente · capítulo 04](04-organiza-datos-con-colecciones-tipos-y-linq.md) cuando hayas terminado las prácticas.
