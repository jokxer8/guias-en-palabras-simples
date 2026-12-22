# 08 · Lee y escribe archivos de texto

[← Capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Entiende los errores y valida entradas.

Hasta ahora el resultado se mostraba en la terminal. Si cierras la ventana, puedes perderlo. Hoy guardarás una nota con acentos y comprobarás que puedes recuperar su contenido. Crea una carpeta nueva de práctica y conserva allí el programa y su archivo de prueba; no utilices documentos reales.

## Las piezas que vas a usar

- `open("nota-practica.txt", "w", encoding="utf-8")` abre un archivo. Las comas separan nombre, modo y codificación. El punto en `.txt` forma parte del nombre del archivo. Sin ruta completa, Python busca desde la carpeta actual de la terminal.
- `"w"` es el modo de escritura: crea el archivo si no existe y **reemplaza su contenido anterior** si existe. `"r"` abre para leer un archivo existente.
- `encoding="utf-8"` indica por nombre la opción de codificación; aquí el signo igual no está asignando una variable. UTF-8 permite conservar letras como «á».
- `with ... as archivo:` da al archivo abierto el nombre temporal `archivo` y lo cierra automáticamente al terminar el bloque. Los puntos suspensivos son una explicación abreviada; en el programa los sustituiremos por la llamada a `open()`. Los dos puntos abren el bloque y sus instrucciones llevan cuatro espacios.
- El punto en `archivo.write()` o `archivo.read()` permite acceder a una acción del archivo. `write()` recibe el texto que va a guardar; `read()` no requiere argumentos y devuelve el contenido. `=` guarda ese resultado en una variable y `print()` lo muestra.

![Escribe texto UTF-8 en una nota de prueba, cierra y vuelve a leer para comparar.](../assets/mapa-08.svg)

### ¿Por qué?

Guardar una nota permite recuperarla sin tener que calcularla otra vez.

### ¿Para qué?

Escribir, cerrar y reabrir un archivo para comprobar qué información quedó guardada.

### ¿Cómo?

1. Abre un archivo con el modo de escritura y guarda la nota. El archivo se cierra al terminar ese bloque.
2. Abre ese mismo archivo en modo de lectura; guarda su contenido en una variable.
3. Muestra el resultado fuera del bloque y compara con el texto que esperabas. Predice si se conservará la tilde.

Guarda `guarda_nota.py` en tu editor, dentro de la carpeta nueva de práctica. Desde la terminal abierta en esa misma carpeta, ejecuta `py guarda_nota.py` en Windows con el iniciador de Python o `python3 guarda_nota.py` en Linux/macOS.

~~~python
with open("nota-practica.txt", "w", encoding="utf-8") as archivo:
    archivo.write("Lápices: 4")

with open("nota-practica.txt", "r", encoding="utf-8") as archivo:
    contenido = archivo.read()

print(contenido)
~~~

Salida esperada:

~~~text
Lápices: 4
~~~

Abre la nota también en tu editor y compara el texto. Si aparece `FileNotFoundError`, comprueba el nombre y la carpeta actual. Si aparece `IndentationError`, verifica que cada instrucción del bloque lleve cuatro espacios. La última línea no pertenece al segundo bloque.

### ¿Cuándo usarlo?

Para conservar notas o informes pequeños. Nunca uses el modo `w` sobre un archivo original que quieras conservar.

### Práctica

Guarda y recupera la frase «Préstamos: 7» en un archivo nuevo llamado `prestamos-practica.txt`. Abre la nota en tu editor y predice qué ocurrirá al cambiar 7 por 3 y ejecutar nuevamente en la misma carpeta. Compara con lo que contiene el archivo. Explica la diferencia entre reemplazar y agregar texto.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Verificación:** cinco comprobaciones de salida y contenido UTF-8, incluida la sustitución, ejecutadas en Linux con Python 3.12.16.

Fuente: [Tutorial oficial de Python: lectura y escritura de archivos](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files).

[← Capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Entiende los errores y valida entradas.
