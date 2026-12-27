# 01 · Crea y ejecuta tu primera aplicación en C#

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-guarda-datos-y-calcula-un-resultado.md)

## Antes de empezar: recupera y anticipa

Necesitas el SDK de .NET (no solo el entorno de ejecución (runtime)), un editor de texto y una carpeta vacía de práctica. Si dotnet no se reconoce, detente y consulta la instalación oficial del SDK para tu sistema; no improvises cambios de permisos.

Sin consultar el capítulo anterior: Distingue terminal y archivo; qué significa guardar? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** El SDK prepara y compila el código; `-o` indica carpeta, `cd` cambia la carpeta actual, `.` representa la actual. El punto de Console.WriteLine selecciona el miembro, los paréntesis reciben el texto, las comillas lo delimitan y ; cierra la instrucción.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

El primer programa no necesita ventanas. La herramienta `dotnet` prepara y ejecuta el proyecto; el texto que tú escribes va en `Program.cs`. Usarás `Console.WriteLine(...)` para mostrar una frase y pasar a la línea siguiente. Cuando veas esa frase, sabrás que guardaste el archivo correcto y ejecutaste el proyecto.

**Al terminar:** Crear un proyecto con .NET y reconocer el archivo donde escribes tus instrucciones.

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Crea el proyecto → Edita Program.cs → Ejecuta dotnet run](../assets/01-recorrido.svg)

</details>

Lee `dotnet new console` como «crea los archivos iniciales de una aplicación de texto» y `dotnet run` como «construye y abre el proyecto». `Program.cs` es el archivo que editas; los dos comandos van en la terminal. Antes de empezar, decide qué frase te servirá como señal de que ejecutaste tu propio cambio y no el ejemplo generado.

## ¿Por qué?
Antes de hacer un programa con ventanas, es más fácil aprender con una salida de texto que puedas comprobar al instante.

## ¿Para qué?
Crear un proyecto con .NET y reconocer el archivo donde escribes tus instrucciones.

## ¿Cómo?
En una carpeta de práctica, ejecuta los comandos de preparación. Después sustituye todo el contenido de `Program.cs` por la línea de abajo. `Console.WriteLine` escribe un texto y deja el cursor en la siguiente línea.

```shell
dotnet --version
dotnet new console -o PrimerCSharp
cd PrimerCSharp
```

Archivo: `Program.cs`.

```csharp
Console.WriteLine("Mi primera aplicacion en C#");
```

```shell
dotnet run --project .
```

<details>
<summary>Comprueba después de predecir</summary>

**Comprueba el resultado.** Al final de la ejecución debe aparecer `Mi primera aplicacion en C#`. La primera vez, el SDK puede añadir avisos de bienvenida antes de esa línea.

</details>

## ¿Cuándo usarlo?
Cuando empiezas con C# o necesitas comprobar que el SDK funciona.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Saludo para biblioteca: muestra «Biblioteca abierta» en Program.cs; una línea de salida. | La frase indicada aparece una sola vez al ejecutar el proyecto correcto; entrega ubicación de Program.cs. |
| Intermedio | Dos señales distintas: muestra «Inicio» y «Fin» en dos líneas; guarda y vuelve a ejecutar tras cambiar solo Fin por Listo. | La salida tiene dos líneas en el orden pedido y solo cambia la segunda al repetir. |
| Difícil | En otro proyecto vacío llamado Taller, crea una ficha de tres líneas (título, aula, cierre); ejecuta dos veces, cambiando solo el aula; localiza la carpeta y registra las líneas. | La ficha presenta tres líneas y la segunda ejecución modifica exclusivamente el aula; identifica su archivo .csproj. |

[Pistas progresivas](../practicas/01-pistas.md) · [Rectifica tus resultados](../practicas/01-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. El SDK prepara y compila el código. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Ponlo en práctica
Cambia la frase por `Mi consola funciona`. Guarda `Program.cs` y vuelve a ejecutar.

<details>
<summary>Comprueba tu respuesta</summary>

Debe aparecer `Mi consola funciona`. Si no se encuentra un proyecto, comprueba que tu terminal está dentro de `PrimerCSharp`, junto al archivo `.csproj`.

</details>

[Continúa al capítulo 02 →](02-guarda-datos-y-calcula-un-resultado.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
- **24 h:** resuelve el reto fácil con datos nuevos, sin mirar notas.
- **7 días:** combina el reto intermedio con la operación del capítulo anterior (en el primero, repite desde preparación).
- **30 días:** plantea un caso diferente que requiera la misma regla; justifica por qué es adecuada y qué no resuelve.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

[Fuente técnica: crear una aplicación de consola .NET](https://learn.microsoft.com/es-es/dotnet/core/tutorials/create-console-app).
