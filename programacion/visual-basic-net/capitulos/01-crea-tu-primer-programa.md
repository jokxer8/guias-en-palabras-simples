# 01 · Crea tu primer programa

[← Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** Crear un proyecto de consola, mostrar un saludo y corregir un error de escritura.


### Antes de continuar

**Requisitos y dos formas de avanzar:** Puedes empezar en papel y predecir resultados. Si tienes un SDK de .NET disponible y autorizado, podrás crear un proyecto de consola en VB.NET siguiendo los pasos de esta lección. Sin él, deja compilación y ejecución pendientes. No necesitas .NET Framework ni comprar un editor.

**Explora antes de empezar:** Imagina que escribes «Bienvenido» en un documento, pero deseas que aparezca al iniciar una aplicación. Qué diferencias hay entre guardar y ejecutar? No necesitas haber programado.

## Antes de escribir: un saludo en una línea

Vamos a trabajar con **un único mensaje de salida**. Visual Basic .NET es el lenguaje en que escribiremos instrucciones; .NET es la plataforma que proporciona las herramientas para comprobarlas y ejecutarlas. En una aplicación de consola el resultado aparece como texto.

### 1 · Reconoce la acción

`System.Console.WriteLine("Bienvenido")` es una instrucción que muestra la palabra Bienvenido y pasa a la línea siguiente.

- `WriteLine` es el nombre de la acción. Los paréntesis rodean el dato que le entregamos y las comillas rectas señalan dónde empieza y termina el texto; las comillas no se imprimen.
- Los puntos de `System.Console` permiten localizar una acción de la biblioteca de .NET. `System` agrupa elementos por nombre (espacio de nombres); `Console` es la clase de la biblioteca que ofrece acciones de consola. Por ahora basta reconocer este camino; más adelante construirás tus propias clases y métodos.

Predice en papel: si sustituyes Bienvenido por Aula abierta dentro de las comillas, qué se mostraría? Y si deseas otra línea, cuántas instrucciones de salida necesitas?

### 2 · Prepara el entorno (apoyo)

El editor es la herramienta donde escribes. El archivo de instrucciones de este proyecto se llama `Program.vb`. La terminal es una ventana que recibe órdenes de texto; escribe una orden y presiona Enter, pero no pegues allí el código VB. **SDK** significa conjunto de herramientas para desarrollar; incluye el compilador que comprueba el código y prepara el programa para ejecutar. Visual Studio es un entorno de edición/desarrollo, no el lenguaje. La configuración del proyecto se conserva en un archivo `.vbproj` generado por el SDK; no debes editarlo en esta práctica.

### ¿Por qué?

Si el saludo no aparece, una práctica mínima permite distinguir error de compilación, carpeta incorrecta y un mensaje distinto al esperado.

### ¿Para qué?

Para comprobar que el editor, el compilador y la consola cumplen tareas diferentes.

## Del ejemplo a una hipótesis

**Predice primero:** Escribe qué esperas de `System.Console.WriteLine` con un texto entre comillas. Guarda tu hipótesis antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: ejecutar u observar, investigar y modificar</summary>


**1. Comprueba tu entorno.** Abre PowerShell en Windows o Terminal en Linux/macOS. La terminal recibe órdenes de texto; escribe y presiona Enter. `dotnet` es el comando del SDK, `--list-sdks` una opción para listar las versiones instaladas (los dos guiones marcan la opción). Escribe `dotnet --list-sdks`. Si aparece una lista de versiones, puedes continuar. Si no, consulta la [descarga oficial de .NET](https://dotnet.microsoft.com/download) y selecciona un SDK compatible que puedas instalar con permiso. No basta el entorno de ejecución (runtime).

**2. Crea un proyecto.** Usa el explorador de archivos para abrir una carpeta nueva llamada `Aprendo-VB` destinada solo a ejercicios. Abre la terminal dentro de ella; por ejemplo, en Windows puedes escribir `powershell` en la barra de dirección del explorador y presionar Enter. En Linux/macOS puedes abrir una terminal en la carpeta con la opción correspondiente del explorador; si no existe, usa `cd "ruta de tu carpeta"` con la ruta real. `cd` cambia la carpeta de trabajo. `dotnet new console` solicita la plantilla de consola; `-lang VB` elige Visual Basic y `-o Saludo` crea la carpeta de salida. Los guiones preceden opciones y los espacios separan cada parte. `cd` cambia la carpeta de trabajo y `Saludo` es la carpeta recién creada. Escribe:

~~~text
dotnet new console -lang VB -o Saludo
cd Saludo
~~~

Si ya existe, usa una carpeta nueva; no sobrescribas otro proyecto.

**3. Escribe las instrucciones.** Abre `Program.vb` dentro de Saludo con el editor. La acción central que vimos necesita una estructura que indique al programa dónde empezar; por ahora la tratamos como una plantilla de apoyo:

- `Module Program` abre un módulo, grupo de elementos del programa cuyo nombre aquí es Program. `End Module` lo cierra.
- `Sub Main()` abre el procedimiento de inicio. `Sub` indica un bloque de instrucciones que no devuelve un valor, Main es su nombre y los paréntesis vacíos indican que aquí no declaramos datos de entrada. `End Sub` lo cierra. Los espacios al comienzo de las líneas (sangría) muestran la pertenencia de cada instrucción a ese bloque.

Sustituye el contenido por el bloque siguiente. Solo cambia el texto de la línea central en tu primer ensayo; conserva la estructura. Guarda y predice qué aparecerá.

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

- Ahora: Distingue guardar, compilar y ejecutar; explica el diagnóstico de texto sin comilla de cierre. Explica tu decisión antes de mirar la respuesta.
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
