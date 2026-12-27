# 08 · Lee y escribe archivos de texto

[← Capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Hasta ahora el resultado se mostraba en la terminal. Si cierras la ventana, puedes perderlo. Hoy guardarás una nota con acentos y comprobarás que puedes recuperar su contenido. Crea una carpeta nueva de práctica y conserva allí el programa y su archivo de prueba; no utilices documentos reales.

## Antes de avanzar

[Capítulo 01](01-ejecuta-tu-primer-programa.md) (editor y terminal), [02](02-guarda-datos-y-calcula-un-resultado.md) (valores) y [06](06-divide-el-trabajo-en-funciones.md): predice qué queda al cerrar una terminal y qué diferencia hay entre mostrar una cadena y devolverla.

Intenta responder sin mirar la solución. Si no puedes, vuelve a la referencia y practica otro ejemplo.

## Las piezas que vas a usar

- `open("nota-practica.txt", "w", encoding="utf-8")` abre un archivo. Las comas separan nombre, modo y codificación. El punto en `.txt` forma parte del nombre del archivo. Sin ruta completa, Python busca desde la carpeta actual de la terminal.
- `"w"` es el modo de escritura: crea el archivo si no existe y **reemplaza su contenido anterior** si existe. `"r"` abre para leer un archivo existente.
- `encoding="utf-8"` indica por nombre la opción de codificación; aquí el signo igual no está asignando una variable. UTF-8 permite conservar letras como «á».
- `with ... as archivo:` da al archivo abierto el nombre temporal `archivo` y lo cierra automáticamente al terminar el bloque. Los puntos suspensivos son una explicación abreviada; en el programa los sustituiremos por la llamada a `open()`. Los dos puntos abren el bloque y sus instrucciones llevan cuatro espacios.
- El punto en `archivo.write()` o `archivo.read()` permite acceder a una acción del archivo. `write()` recibe el texto que va a guardar; `read()` no requiere argumentos y devuelve el contenido. `=` guarda ese resultado en una variable y `print()` lo muestra.

- Una carpeta es un contenedor de archivos; la ruta señala dónde está guardado cada uno y la extensión `.txt` identifica normalmente texto. `\n` en una cadena representa un salto de línea, no dos caracteres visibles. `+` entre cadenas une textos. Para comparar texto puedes usar `==` y para convertir un número en texto, `str(numero)`. El modo `w` no agrega al final: siempre reemplaza. Crea una carpeta vacía distinta por reto.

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

<details><summary>Contrasta el resultado después de predecir</summary>

~~~text
Lápices: 4
~~~

</details>

Abre la nota también en tu editor y compara el texto. Si aparece `FileNotFoundError`, comprueba el nombre y la carpeta actual. Si aparece `IndentationError`, verifica que cada instrucción del bloque lleve cuatro espacios. La última línea no pertenece al segundo bloque.

### Construye primero el texto y luego guárdalo

`str(3)` devuelve el texto "3"; sumar textos con `+` los une en vez de realizar una suma numérica. `"Grupos: " + str(3) + "\nTotal: " + str(12)` construye exactamente dos líneas. Predice qué guardaría `write()` antes de ejecutarlo en una carpeta vacía.

~~~python
grupos = 3
total = grupos * 4
texto = "Grupos: " + str(grupos) + "\nTotal: " + str(total)
with open("informe-prueba.txt", "w", encoding="utf-8") as archivo:
    archivo.write(texto)
~~~

Abre el archivo en el editor y cambia el número de grupos a 0. El modo `w` reemplaza el contenido, por eso deben mantenerse solo dos líneas. No uses esta prueba con documentos existentes que quieras conservar.

### ¿Cuándo usarlo?

Para conservar notas o informes pequeños. Nunca uses el modo `w` sobre un archivo original que quieras conservar.

### Prácticas independientes

Realiza cada reto en una carpeta de práctica nueva. Antes de ejecutar, escribe tu predicción; guarda el código y una tabla con caso, predicción, salida observada y decisión. Las soluciones y pistas están aparte: no las abras hasta intentar resolver.

#### Fácil · Guarda una nota

Escribe y recupera una nota nueva `visita.txt` con «Visita: miércoles». Entrega el archivo, el programa y la salida. Usa solo datos ficticios y una carpeta vacía.

**Criterio de aceptación:** Comprueba la coincidencia exacta y que los acentos se conservan al abrir la nota en el editor.

#### Intermedia · Guarda un informe de dos líneas

Una actividad recibió 3 grupos de 4 personas. Calcula el total, guarda en `actividad.txt` dos líneas con número de grupos y total, y relee. Cambia solo el número de grupos a 2 y vuelve a ejecutar en la carpeta de prueba.

**Criterio de aceptación:** Entrega dos observaciones, demuestra que no se duplican líneas y que el informe refleja el nuevo total.

#### Difícil · Comprueba una entrega

Un cliente ficticio pide conservar el texto «Ruta A: revisión» en `entrega.txt`. Crea una función que lo escriba, lea y compruebe la coincidencia exacta, devolviendo un resultado lógico. Ensaya «Ruta B: acción» con el mismo archivo de práctica.

**Criterio de aceptación:** Entrega código y evidencia de dos comprobaciones, y explica por qué no reutilizarías este nombre en una carpeta de documentos reales.

[Pistas progresivas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

### Comprueba tu aprendizaje

¿Puedes explicar la regla, anticipar una salida, modificar un dato, corregir un error y justificar por qué el resultado cumple el encargo? Registra si lo resolviste sin ayuda, con una pista conceptual, varias pistas, solución o después de repetir. Si no coincide, observa el síntoma, formula dos causas posibles, revisa la línea o dato correspondiente, cambia una cosa y prueba de nuevo. Si necesitas copiar el procedimiento, vuelve a practicar con otros datos.

**Repaso posterior:**

- **24 h:** Guarda «Reunión: sábado» en aviso.txt en carpeta vacía; abre y compara tildes.
- **7 días:** Guarda dos líneas con el número de cajas (2) y piezas (6 por caja); cambia cajas a 0 y reabre para confirmar que no duplicó líneas.
- **30 días:** Una nota ficticia «Cita: jueves» termina con dos líneas iguales tras agregarla dos veces. Usa una copia de práctica y decide si necesitas reemplazar o agregar; documenta cómo conservas el original.

**Validación 3.0 (27/12/2026):** 4 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente. Se conserva la comprobación histórica separada.

**Verificación:** cinco comprobaciones de salida y contenido UTF-8, incluida la sustitución, ejecutadas en Linux con Python 3.12.16.

Fuente: [Tutorial oficial de Python: lectura y escritura de archivos](https://docs.python.org/3/tutorial/inputoutput.html#reading-and-writing-files).

[← Capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.


## Antes del siguiente módulo · evaluación acumulativa

Ya trabajaste contadores independientes, retorno de dos valores y texto persistente. Demuestra estas capacidades sin mirar la rectificación antes de continuar: [resuelve la evaluación de los capítulos 05–08](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-b). Usa la [rúbrica general](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Puedes utilizar apuntes de lecciones, pero anota toda ayuda; consultar la solución no cuenta como intento autónomo. Si no logras resolver, [refuerza el capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md) y vuelve a intentar. No necesitas bloquear la navegación.

Cuando estés listo, [continúa con el capítulo 09](09-entiende-los-errores-y-valida-entradas.md).

**Comprobación del puente 3.1:** se ejecutó el nuevo ejemplo Python incluido en esta lección en Python 3.12.16/Linux, mediante [verificador de evaluaciones y puentes](../practicas/verificar_evaluaciones_3_1.py); las otras variantes nuevas de repaso no se certifican por este resultado.
