# 01 · Crea tu primer programa

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Crear un proyecto de consola, mostrar un saludo y corregir un error de escritura.


### Antes de continuar

**Requisitos:** Un proyecto de consola VB.NET como se explica en esta lección; si no puedes crearlo, comienza con predicciones en papel.

**Dos formas de avanzar:** Puedes predecir resultados en papel. Para validar compilación y ejecución necesitas un proyecto de consola VB.NET en .NET moderno y SDK compatible ya autorizado, como explica el capítulo 01. No necesitas .NET Framework ni comprar IDE; sin SDK anota ejecución pendiente.

**Explora antes de empezar:** Imagina que escribes «Bienvenido» en un documento, pero deseas que aparezca al iniciar una aplicación. Qué diferencias hay entre guardar y ejecutar? No necesitas haber programado.

**La regla que vamos a investigar:** `Sub Main` es entrada; `WriteLine` muestra una línea y comillas delimitan texto.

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

## Del ejemplo a una hipótesis

**Predice primero:** Escribe qué esperas de `Console.WriteLine` con un texto entre comillas. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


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


![Editor: Program.vb → Compilador .NET → Consola → Mensaje](../assets/mapa-01.svg)



</details>

**Investiga:** identifica la instrucción que controla el resultado, la que lo muestra y la condición que podría fallar. **Modifica:** cambia solo uno de los datos del ejemplo; predice, compara y conserva ambas observaciones.

### ¿Cuándo usarlo?

Cada vez que quieras comprobar una idea pequeña sin desarrollar todavía toda una interfaz.

### Prácticas independientes

Trabaja en archivos/copias nuevas con los datos ficticios indicados. No copies el ejemplo completo. Antes de abrir pistas escribe tu predicción y cómo comprobarás el resultado. Si no dispones del entorno, entrega razonamiento y marca ejecución pendiente.

#### 1 · Fácil — comprensión

En nuevo programa muestra «Turno abierto» y registra la línea antes y después de ejecutar.

**Aceptación:** Entrega código con una instrucción de consola válida y registro escrito de la línea observada.

#### 2 · Intermedia — transferencia

En el mismo proyecto cambia el saludo para que diga `Revisión de inventario`. Predice la línea, ejecuta y verifica. Luego introduce un error de comillas, lee la ubicación y corrígelo.

**Aceptación:** Compara el mensaje previsto y ejecutado, registra el error de comillas y la compilación tras restaurarlas.

#### 3 · Difícil — creación y diagnóstico

Crea dos mensajes de recepción y cierre; invierte el orden, localiza una comilla ausente y corrige sin alterar los textos.

**Incidencia sin causa revelada:** El programa viejo sigue apareciendo. Antes de consultar las pistas, escribe una hipótesis, el mensaje observado (si existe), un cambio aislado y una forma de comprobar que la corrección conserva los otros casos.

**Aceptación:** Registra ambos órdenes de mensajes y el diagnóstico de literal incompleto; confirma proyecto de inicio y compilación tras corregir.

### Comprueba lo aprendido y vuelve a practicar

- Ahora: comprueba distingue guardar/compilar/ejecutar, detecta literal incompleto. Explica tu decisión antes de mirar la respuesta.
- En 24 h: Muestra «Aula abierta» en programa nuevo.
- En 7 días: Cambia aviso a «Revisión lista», quita temporalmente una comilla y corrige antes de ejecutar.
- En 30 días: Muestra primero «Recibido» y luego «Entregado», invierte; verifica proyecto de inicio y evita ejecutar programa viejo.
- Registra ayuda: ninguna, pista 1–4 o solución consultada. Si consultaste la solución, repite con datos nuevos antes de reclamar autonomía.

- [Pistas](../practicas/01-pistas.md)
- [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Comprobación:** revisión documental con las fuentes oficiales; ejecución en el entorno indicado pendiente. Los resultados mostrados son esperados, no mediciones.

**Revisión educativa 3.0:** retos y respuestas revisados editorialmente; nuevas prácticas no ejecutadas en su entorno específico y validación de aprendizaje pendiente. Se conservan las comprobaciones históricas indicadas arriba.

Fuentes: [Visual Basic](https://learn.microsoft.com/en-us/dotnet/visual-basic/) · [dotnet new](https://learn.microsoft.com/en-us/dotnet/core/tools/dotnet-new) · [proyecto de consola](https://learn.microsoft.com/en-us/dotnet/core/tutorials/create-console-app?pivots=vs). Se consultó el [índice de GoalKicker](https://goalkicker.com/VisualBasic_NETBook/) como orientación editorial; los ejemplos y diagramas son originales.

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 02](02-guarda-datos-y-protege-sus-tipos.md) después de intentar las prácticas.
