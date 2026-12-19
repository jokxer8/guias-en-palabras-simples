# 01 · Ejecuta tu primer programa en Python

[← Portada](../README.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** guardar un archivo de instrucciones, pedirle a Python que lo lea y comprobar que salió tu mensaje.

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

**3. Pide a Python que lea el archivo.** Primero, en la terminal, entra en tu carpeta de práctica:

| Equipo | Comando para entrar a la carpeta personal de práctica |
|---|---|
| Windows PowerShell | `cd "$HOME\Aprendo-Python"` |
| Linux o macOS | `cd "$HOME/Aprendo-Python"` |

Ejecuta ahora el comando de tu equipo de la primera tabla. En pantalla debe salir esto:

~~~text
¡Hola, Python!
~~~

**Si algo no coincide:** si aparece `>>>`, estás dentro del intérprete interactivo; escribe `exit()` para volver a la terminal. Si Python dice que no encuentra el archivo, comprueba que estés en la carpeta correcta y que el nombre no sea `hola.py.txt`. Si la línea se copió desde un procesador de textos, comprueba que las comillas sean rectas y no curvas. No repitas la instalación por un problema de nombre o carpeta.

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

### Práctica

Cambia solo el mensaje a `Este es mi primer programa`. Predice lo que aparecerá, guarda y repite el comando.

<details><summary>Pista</summary>

Cambia el texto entre comillas. No borres los paréntesis ni escribas la instrucción en la terminal.

</details>

<details><summary>Solución y comprobación</summary>

La línea debe quedar como `print("Este es mi primer programa")`. Al ejecutar, debe aparecer una sola línea, sin comillas. Si ves el mensaje anterior, verifica que guardaste y que estás ejecutando el archivo de la carpeta de práctica.

</details>

Fuentes: [`print()`](https://docs.python.org/3/library/functions.html#print), [errores y excepciones](https://docs.python.org/3/tutorial/errors.html), [Python en Windows](https://docs.python.org/3.14/using/windows.html), [Python en Linux y otros sistemas Unix](https://docs.python.org/3.14/using/unix.html), [descargas oficiales](https://www.python.org/downloads/).

**Sigue:** [02 · Guarda datos y calcula un resultado](02-guarda-datos-y-calcula-un-resultado.md)
