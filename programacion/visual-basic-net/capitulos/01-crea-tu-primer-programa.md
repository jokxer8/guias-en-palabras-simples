# 01 · Crea tu primer programa

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Guarda datos y protege sus tipos

**Meta:** Crear un proyecto de consola, mostrar un saludo y corregir un error de escritura.

## Antes de escribir

Imagina que quieres mostrar un aviso al iniciar tu programa. Antes de construir ventanas o bases de datos, vamos a comprobar qué ocurre entre escribir una instrucción y verla ejecutada.

**Visual Basic .NET** es un lenguaje de programación. **.NET** es la plataforma que proporciona herramientas y bibliotecas para que nuestros programas puedan funcionar. El **SDK** incluye el compilador y otras herramientas; el compilador comprueba cómo escribiste las instrucciones y prepara el programa para ejecutarse. Visual Studio es un entorno de edición y desarrollo, no el lenguaje. En esta práctica usaremos una consola en .NET moderno; .NET Framework tiene su propia guía.

### Las piezas que vas a usar

- `Module Program` comienza un módulo, un grupo de instrucciones. `Program` es su nombre; `End Module` indica dónde termina.
- `Sub Main()` abre el procedimiento de entrada: las instrucciones que empezarán a trabajar cuando ejecutemos el programa. `Sub` no devuelve un valor; `Main` es su nombre y los paréntesis vacíos indican que aquí no declaramos datos de entrada. `End Sub` cierra el procedimiento. Las líneas dentro se sangran para ver su pertenencia.
- `System.Console.WriteLine("Bienvenido")` llama a un método preparado por .NET. Los puntos separan nombres: `System` es un espacio de nombres, `Console` es una clase de la biblioteca y `WriteLine` escribe una línea. Los paréntesis rodean el texto que le entregas; las comillas rectas marcan sus límites y no se imprimen.
- `Program.vb` es el archivo de instrucciones (extensión `.vb`). `.vbproj` identifica la configuración del proyecto que crea el SDK. El código se escribe en el archivo, no en la terminal.

### ¿Por qué?

Si el saludo no aparece, una práctica mínima permite distinguir error de compilación, carpeta incorrecta y un mensaje distinto al esperado.

### ¿Para qué?

Para comprobar que el editor, el compilador y la consola cumplen tareas diferentes.

![Editor: Program.vb → Compilador .NET → Consola → Mensaje](../assets/mapa-01.svg)

### ¿Cómo?

**1. Comprueba tu entorno.** Abre PowerShell en Windows o Terminal en Linux/macOS. La terminal recibe órdenes de texto; escribe y presiona Enter. `dotnet` es el comando del SDK, `--list-sdks` una opción para listar las versiones instaladas (los dos guiones marcan la opción). Escribe `dotnet --list-sdks`. Si aparece una lista de versiones, puedes continuar. Si no, consulta la [descarga oficial de .NET](https://dotnet.microsoft.com/download) y selecciona un SDK compatible que puedas instalar con permiso. No basta el entorno de ejecución (runtime).

**2. Crea un proyecto.** Usa el explorador de archivos para abrir una carpeta nueva llamada `Aprendo-VB` destinada solo a ejercicios. Abre la terminal dentro de ella; por ejemplo, en Windows puedes escribir `powershell` en la barra de dirección del explorador. `dotnet new console` solicita la plantilla de consola; `-lang VB` elige Visual Basic y `-o Saludo` crea la carpeta de salida. Los guiones preceden opciones y los espacios separan cada parte. `cd` cambia la carpeta de trabajo y `Saludo` es la carpeta recién creada. Escribe:

~~~text
dotnet new console -lang VB -o Saludo
cd Saludo
~~~

Si ya existe, usa una carpeta nueva; no sobrescribas otro proyecto.

**3. Escribe las instrucciones.** Abre `Program.vb` dentro de Saludo con el editor, sustituye su contenido por el bloque de abajo y guarda. Primero están los límites del módulo y de Main; después una sola acción entre ellos. Predice qué texto saldrá.

~~~vb
Module Program
    Sub Main()
        System.Console.WriteLine("Bienvenido al laboratorio")
    End Sub
End Module
~~~

**4. Ejecuta.** `dotnet run` compila y ejecuta el proyecto de la carpeta actual. Escríbelo en la terminal, no en el archivo. La línea de salida de nuestro programa debe ser:

~~~text
Bienvenido al laboratorio
~~~

Si hay mensajes de restauración o compilación, busca al final el saludo. Si falta el proyecto, verifica que estás dentro de Saludo. Quita temporalmente el último paréntesis de WriteLine, guarda y ejecuta: el compilador indicará un problema con el cierre y mostrará archivo y línea. Corrige y ejecuta de nuevo. No interpretes un error de sintaxis como falta de instalación.

Si prefieres Visual Studio, crea un proyecto del tipo Console App en Visual Basic, no el de .NET Framework. El editor abre Program.vb; puedes ejecutar desde el menú Depurar. Consulta los requisitos de la edición que ya tengas.

### ¿Cuándo usarlo?

Cada vez que quieras comprobar una idea pequeña sin desarrollar todavía toda una interfaz.

### Práctica

En el mismo proyecto cambia el saludo para que diga `Revisión de inventario`. Predice la línea, ejecuta y verifica. Luego introduce un error de comillas, lee la ubicación y corrígelo.

- [Pistas](../practicas/01-pistas.md)
- [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

Fuentes: [Visual Basic](https://learn.microsoft.com/en-us/dotnet/visual-basic/) · [dotnet new](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-new) · [proyecto de consola](https://learn.microsoft.com/en-us/dotnet/core/tutorials/create-console-app?pivots=vs). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 02 · Guarda datos y protege sus tipos
