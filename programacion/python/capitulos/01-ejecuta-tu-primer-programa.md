# 01 · Ejecuta tu primer programa en Python

[← Portada](../README.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Meta:** guardar un archivo de instrucciones, pedirle a Python que lo lea y comprobar que salió tu mensaje.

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

Guárdalo dentro de esa carpeta como `hola.py`, en texto plano UTF-8. En el Bloc de notas, si la opción aparece, elige «Todos los archivos» al guardar para evitar que se añada `.txt`. Si usas TextEdit, cambia el documento a texto sin formato antes de guardar. Las dos comillas delimitan el texto; `print` lo muestra sin imprimir esas comillas.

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

Fuentes: [Python en Windows](https://docs.python.org/3.14/using/windows.html), [Python en Linux y otros sistemas Unix](https://docs.python.org/3.14/using/unix.html), [descargas oficiales](https://www.python.org/downloads/).

**Sigue:** [02 · Guarda datos y calcula un resultado](02-guarda-datos-y-calcula-un-resultado.md)
