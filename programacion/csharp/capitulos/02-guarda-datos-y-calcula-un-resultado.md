# 02 · Guarda datos y calcula un resultado en C#

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-crea-y-ejecuta-una-aplicacion-de-consola.md)

**Al terminar:** Usar `string` para texto, `int` para números enteros e insertar valores dentro de una frase con `$` y llaves.

![8 pasos → Descuenta 3 hechos → Quedan 5](../assets/02-recorrido.svg)

## Antes de empezar

Imagina una tarea de ocho pasos con tres ya hechos. Quieres ver «Revisar notas: faltan 5 pasos», no solo el número 5. En `Program.cs` guardarás el nombre como texto (`string`) y los conteos como enteros (`int`). Con `$` delante de las comillas y los nombres entre llaves, `Console.WriteLine` muestra la frase con sus valores. Después usarás `dotnet run` en la terminal para comprobarla.

Una **variable** es un nombre para usar un dato. `int pasos = 8;` declara el nombre `pasos`, indica que es un entero y con `=` le da un valor inicial. `pasos - hechos` calcula una diferencia. Reutiliza `Console.WriteLine` del capítulo 01: con `$` y `{faltan}` escribe el valor calculado dentro de la frase. Escribe la línea que esperas ver antes de ejecutar el programa.

## ¿Por qué?
Si tu programa solo muestra una frase, queda igual aunque cambien tus datos. Con variables puedes guardar el nombre de una tarea y calcular lo que falta.

## ¿Para qué?
Usar `string` para texto, `int` para números enteros e insertar valores dentro de una frase con `$` y llaves.

## ¿Cómo?
Abre el proyecto `PrimerCSharp` del capítulo anterior. Reemplaza el contenido de `Program.cs`. Las llaves insertan datos en el texto solo si colocas `$` antes de las comillas.

Archivo: `Program.cs`.

```csharp
string tarea = "Revisar notas";
int pasos = 8;
int hechos = 3;
int faltan = pasos - hechos;

Console.WriteLine($"{tarea}: faltan {faltan} pasos.");
```

```shell
dotnet run --project .
```

**Comprueba el resultado.** La salida esperada es `Revisar notas: faltan 5 pasos.`. Con 8 pasos hechos, quedan 0.

## ¿Cuándo usarlo?
Cuando quieres dar un resultado fácil de leer, por ejemplo cuántas partes quedan por terminar.

## Ponlo en práctica
Prueba primero con `hechos = 0` y luego con `hechos = 9`. ¿Debería el segundo valor aceptarse?

<details>
<summary>Comprueba tu respuesta</summary>

Con 0 quedan 8; con 9 saldría −1 (en la consola: `-1`). Una tarea no puede tener más pasos hechos que pasos previstos. Todavía no se rechaza esa entrada; lo veremos con una condición.

</details>

Siguiente capítulo: [Toma decisiones y valida texto con TryParse](03-toma-decisiones-y-valida-texto-con-tryparse.md).
