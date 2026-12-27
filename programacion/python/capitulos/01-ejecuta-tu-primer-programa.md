# 01 · Ejecuta tu primer programa en Python

[← Portada](../README.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** guardar un archivo de instrucciones, pedirle a Python que lo lea y comprobar que salió tu mensaje.

## Punto de partida

No necesitas programación previa. Localiza el editor, una carpeta personal y la terminal. Un archivo es información guardada con un nombre; la extensión `.py` identifica aquí el archivo de instrucciones. Si aún no tienes Python, sigue el paso 1 de este capítulo.

**Recupera lo aprendido:** Antes de abrir el editor, explica qué diferencia hay entre escribir una instrucción y ver su resultado. Si no lo sabes todavía, intenta distinguirlo después de la primera ejecución.

## Antes de escribir: cómo se muestra un mensaje

Imagina que quieres que la computadora te salude al abrir tu programa. Hoy vas a escribir una sola instrucción y a comprobar que el saludo que ves es exactamente el que escribiste.

Python incluye `print()`, una **función**: una instrucción preparada para hacer un trabajo. Esta muestra información en pantalla. Lee `print("¡Hola, Python!")` como «muestra este mensaje». Los **paréntesis** rodean lo que le pasas a la función y las **comillas rectas** indican dónde empieza y termina el texto. Python muestra el mensaje, no las comillas.

Vas a usar dos lugares distintos: escribe `print(...)` en el **archivo** `hola.py` con un editor; escribe `py hola.py` (Windows) o `python3 hola.py` (Linux o macOS) en la **terminal** para pedirle a Python que ejecute el archivo.

### ¿Por qué?

Cuando empiezas, el problema a veces no está en tu código: puede que hayas guardado el archivo en otra carpeta o que estés escribiendo en el lugar equivocado. En esta práctica solo hay una instrucción; así puedes reconocer las piezas sin resolver todo a la vez.

### ¿Para qué?

Para distinguir tres cosas: el **editor** es donde escribes y guardas instrucciones; la **terminal** es donde escribes el comando para arrancar un programa; **Python** es quien lee y ejecuta las instrucciones de tu archivo.

![Guarda hola.py en el editor, ejecuta el comando en la terminal y verifica el mensaje que muestra Python.](../assets/mapa-01.svg)

### ¿Cómo?

**1. Comprueba si tienes Python 3.** En Windows, busca «PowerShell» en Inicio. En Linux o macOS, abre la aplicación «Terminal». Escribe un comando y presiona Enter. No escribas delante el símbolo de la terminal ni copies lo que aparezca como salida.

| Equipo | Comando de comprobación | Comando para ejecutar después |
|---|---|---|
| Windows | `py --version` | `py hola.py` |
| Linux o macOS | `python3 --version` | `python3 hola.py` |

Debe aparecer `Python 3.x.y` con números en lugar de las letras. Si en Windows `py` no funciona pero `python --version` sí muestra Python 3, usa `python hola.py`. Si no tienes Python 3, en Windows abre la [página oficial](https://www.python.org/downloads/), descarga el administrador de instalación de Python y abre el archivo descargado. Sigue el instalador. En macOS, en esa página elige la versión para macOS y abre su instalador. En Linux, si no viene instalado, sigue la documentación de tu distribución para instalar el paquete `python3`; no reemplaces el Python del sistema. Cierra y vuelve a abrir la terminal después de instalar y repite la comprobación. No necesitas instalar módulos ni usar redes o servidores para esta práctica.

**2. Crea la carpeta.** Dentro de tu carpeta personal, crea una carpeta nueva llamada `Aprendo-Python`. No uses documentos de trabajo. En un editor de texto simple escribe:

~~~python
print("¡Hola, Python!")
~~~

Guárdalo dentro de esa carpeta como `hola.py`, en texto plano UTF-8. En el Bloc de notas, si la opción aparece, elige «Todos los archivos» al guardar para evitar que se añada `.txt`. Si usas TextEdit, cambia el documento a texto sin formato antes de guardar. No añadas los símbolos de la terminal al archivo: por ahora contiene una sola línea.

**3. Pide a Python que lea el archivo.** Una ruta indica la ubicación de una carpeta o archivo. `cd` significa cambiar de carpeta. `$HOME` representa tu carpeta personal; las barras separan carpetas y las comillas delimitan la ruta completa. Si creaste la carpeta en otro sitio, adapta la ruta. Primero, en la terminal, entra en tu carpeta de práctica:

| Equipo | Comando para entrar a la carpeta personal de práctica |
|---|---|
| Windows PowerShell | `cd "$HOME\Aprendo-Python"` |
| Linux o macOS | `cd "$HOME/Aprendo-Python"` |

Antes de ejecutar, anota qué texto esperas ver y si aparecerán comillas o paréntesis. Ejecuta ahora el comando de tu equipo de la primera tabla. Compara después:

<details><summary>Resultado esperado</summary>

~~~text
¡Hola, Python!
~~~

</details>

**Si algo no coincide:** si aparece `>>>`, estás dentro del intérprete interactivo; escribe `exit()` (la instrucción de salida del intérprete interactivo) para volver a la terminal. Si Python dice que no encuentra el archivo, comprueba que estés en la carpeta correcta y que el nombre no sea `hola.py.txt`. Si la línea se copió desde un procesador de textos, comprueba que las comillas sean rectas y no curvas. No repitas la instalación por un problema de nombre o carpeta.

## Si escribes algo mal, Python te da pistas

No necesitas otro programa para ver el primer error. **Python lo muestra en la terminal.** Para aprender a leerlo, quita durante un momento el último `)` de `hola.py`. Guarda y ejecuta de nuevo. En Python reciente verás un aviso parecido a este (la ruta puede ser más larga):

~~~text
  File "hola.py", line 1
    print("¡Hola, Python!"
         ^
SyntaxError: '(' was never closed
~~~

1. Lee la **última línea**: `SyntaxError` significa que Python no pudo entender cómo estaba escrita la instrucción. Aquí dice que quedó un paréntesis sin cerrar.
2. Busca el **archivo y el número de línea**: `hola.py`, línea 1. El símbolo `^` señala dónde Python detectó el problema; a veces hay que mirar justo antes o al final de esa misma línea.
3. Vuelve al editor, repón el `)`, guarda y ejecuta. Si vuelve el saludo, corregiste el error. Si no aparece ningún error, pero el saludo es distinto del esperado, también hay algo que revisar: compara el resultado con tu predicción.

**Prefieres una ventana de edición?** Si tu instalación trae [IDLE, el editor de Python](https://docs.python.org/3/library/idle.html), puedes abrir allí `hola.py` y elegir **Run → Run Module (F5)** para ver el resultado o el error. Es opcional: puedes terminar con el Bloc de notas y PowerShell. En el [capítulo 09 del recorrido](../PLAN-MAESTRO.md) verás cómo distinguir y manejar errores cuando el programa ya está en marcha.

### ¿Cuándo usarlo?

Cada vez que quieras probar un programa pequeño en Python sin construir todavía una aplicación completa. La versión y el mensaje son dos comprobaciones distintas: que Python esté instalado no significa que esté leyendo el archivo correcto.

### Modifica y comprueba

Cambia solo el saludo por otro mensaje de tu elección. Antes de ejecutar, predice si las comillas y los paréntesis se verán.

**Límite:** Todavía no podemos pedir datos ni tomar decisiones. Una línea de salida demuestra que Python ejecutó el archivo, no que cualquier programa funcione.

## Prácticas independientes

Trabaja en archivos de práctica nuevos, con datos ficticios. Antes de ejecutar, registra tu predicción; después anota lo observado y explica cualquier diferencia. No consultes la solución hasta haber intentado cada reto. Usa las instrucciones de ejecución de este capítulo y del capítulo 01.

### Fácil · Cartel de bienvenida

Una biblioteca quiere un mensaje fijo de apertura: `Bienvenido a la biblioteca`. Crea un archivo nuevo y ejecútalo, sin modificar el saludo guiado.

**Entrega y aceptación:** Un archivo `.py` y una captura o copia de la salida; se debe ver exactamente el texto solicitado en una línea.

### Intermedia · Dos avisos

Una sala de estudio debe mostrar dos avisos: `Sala abierta` y `Respeta el silencio`, cada uno en una línea. Diseña el archivo desde cero usando únicamente lo aprendido.

**Entrega y aceptación:** Dos líneas en el orden indicado, sin comillas impresas. Explica qué instrucción produce cada línea.

### Difícil · Diagnóstico de cartel

Un archivo de práctica de otra persona contiene lo siguiente. Al ejecutarlo no se ve el mensaje solicitado. Identifica la causa usando el mensaje del intérprete y corrige únicamente lo necesario.

~~~python
print(Sala cerrada)
~~~

**Entrega y aceptación:** Entrega el código corregido, la salida `Sala cerrada` en una línea y la explicación del síntoma, causa y corrección. No reinstales Python.


[Abre pistas progresivas](../practicas/01-pistas.md) cuando lo necesites. [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md) solo después de intentar resolver. Los resultados y el código completo están separados.

### Autoevaluación y repaso

- Sin mirar, explica la regla aplicada, cómo la comprobaste y cuándo no sirve.
- Registra por cada reto tu nivel de ayuda: sin ayuda / una pista / varias pistas / consulté solución / repetí después de consultar. No es una nota, sino una evidencia para elegir qué reforzar.
- **24 h:** Escribe un archivo cartel.py que muestre exactamente «Puerta cerrada» en una línea. Guarda y ejecuta.
- **7 días:** Crea aula.py con «Aula 2» y salida.py con «Hasta mañana». Ejecuta ambos en su propia carpeta y comprueba que el mensaje corresponde al nombre del archivo.
- **30 días:** Recibes `print(Puerta abierta)` y el intérprete marca SyntaxError. Explica qué carácter falta, corrige solo el mensaje y confirma la salida «Puerta abierta».

Los plazos son orientativos; cambia de contexto y revisa la solución solo después de probar.

**Validación 3.0 (27/12/2026):** 4 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente.

Fuentes: [`print()`](https://docs.python.org/3/library/functions.html#print), [errores y excepciones](https://docs.python.org/3/tutorial/errors.html), [Python en Windows](https://docs.python.org/3.14/using/windows.html), [Python en Linux y otros sistemas Unix](https://docs.python.org/3.14/using/unix.html), [descargas oficiales](https://www.python.org/downloads/).

**Sigue:** [02 · Guarda datos y calcula un resultado](02-guarda-datos-y-calcula-un-resultado.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 02](02-guarda-datos-y-calcula-un-resultado.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-a).
