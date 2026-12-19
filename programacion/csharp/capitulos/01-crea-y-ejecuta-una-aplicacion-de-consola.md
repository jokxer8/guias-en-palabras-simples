# 01 · Crea y ejecuta tu primera aplicación en C#

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-guarda-datos-y-calcula-un-resultado.md)

## De qué trata este capítulo

El primer programa no necesita ventanas. La herramienta `dotnet` prepara y ejecuta el proyecto; el texto que tú escribes va en `Program.cs`. Usarás `Console.WriteLine(...)` para mostrar una frase y pasar a la línea siguiente. Cuando veas esa frase, sabrás que guardaste el archivo correcto y ejecutaste el proyecto.

**Al terminar:** Crear un proyecto con .NET y reconocer el archivo donde escribes tus instrucciones.

![Crea el proyecto → Edita Program.cs → Ejecuta dotnet run](../assets/01-recorrido.svg)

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

**Comprueba el resultado.** Al final de la ejecución debe aparecer `Mi primera aplicacion en C#`. La primera vez, el SDK puede añadir avisos de bienvenida antes de esa línea.

## ¿Cuándo usarlo?
Cuando empiezas con C# o necesitas comprobar que el SDK funciona.

## Ponlo en práctica
Cambia la frase por `Mi consola funciona`. Guarda `Program.cs` y vuelve a ejecutar.

<details>
<summary>Comprueba tu respuesta</summary>

Debe aparecer `Mi consola funciona`. Si no se encuentra un proyecto, comprueba que tu terminal está dentro de `PrimerCSharp`, junto al archivo `.csproj`.

</details>

[Continúa al capítulo 02 →](02-guarda-datos-y-calcula-un-resultado.md)
