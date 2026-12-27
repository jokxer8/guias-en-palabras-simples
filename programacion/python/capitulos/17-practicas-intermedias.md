# 17 · Prácticas intermedias

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Ya sabes que un programa puede trabajar con varios datos, no solo con uno. En este capítulo vas a revisar listas de minutos de lectura, agrupar materiales por categoría y revisar un archivo de pedidos de práctica. La diferencia con las prácticas fáciles es que cada solución debe separar una regla del resto del programa mediante una función, y seguir trabajando cuando un dato individual no sea válido.

**Antes de empezar:** Capítulos 05–09 y 12: explica qué conserva una lista, qué representa una clave de diccionario y cuándo usar una función. Antes de resolver, distingue un dato inválido dentro de una lista de un error de lectura que impide recorrerla.

## Las piezas que vas a usar

- Una lista, escrita entre corchetes `[]`, guarda valores en orden. Sus elementos se separan con comas. Una lista vacía no es un error. Recupera el [capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md).
- `def resumir(datos):` define una función. Los paréntesis delimitan los parámetros; los dos puntos abren el bloque y la sangría delimita su contenido. `return total, invalidos` devuelve una tupla de dos valores; `total, invalidos = resumir(datos)` los recoge en el mismo orden. `=` asigna; `+=` suma al valor anterior. Recuerda el [capítulo 06](06-divide-el-trabajo-en-funciones.md).
- `for texto in datos:` recorre una lista. `int(texto)` convierte texto a entero; `try:` intenta la conversión y `except ValueError:` se ejecuta si el texto no representa un entero. `continue` salta a la siguiente vuelta del ciclo, sin ejecutar lo que queda de la actual. Mantén el `try` dentro del ciclo para poder continuar con otros datos. `<` compara «menor que» y `<=` «menor o igual»; `==` compara igualdad.
- Un diccionario usa llaves `{}`, una clave y un valor separados por dos puntos. `grupos[clave]` consulta o guarda el valor asociado a una clave. `grupos.get(clave, 0)` devuelve el valor de la clave, o cero si aún no existe; esa consulta no crea la clave. `for clave in grupos:` recorre las claves. `strip()` quita espacios de los extremos del texto; `lower()` produce una versión en minúsculas. El punto permite acceder a estos métodos.
- `with open("pedidos.txt", "r", encoding="utf-8") as archivo:` abre en lectura y cierra al salir del bloque, como en el [capítulo 08](08-lee-y-escribe-archivos-de-texto.md). El nombre es relativo a la carpeta de ejecución; `"r"` indica lectura y `encoding` establece la codificación. `except (OSError, UnicodeError):` captura errores de acceso o lectura de caracteres por separado de los datos inválidos.
- `print("Total:", total)` recibe argumentos separados por coma y muestra sus valores separados por espacio. Las comillas delimitan texto. El bloque `else:` inmediatamente después de `except` se ejecuta solo si el bloque `try` termina sin error; no lo confundas con el `else` de una condición. No necesitas usar módulos de terceros.

![Tres entradas, una función para cada regla y una salida comprobable.](../assets/mapa-17.svg)

### ¿Por qué?

Para que puedas cambiar los datos sin reescribir tu regla y comprobar por separado si la función calcula lo que debería.

### ¿Para qué?

Para combinar decisiones, ciclos, estructuras de datos y manejo de errores en pequeños programas de uso cotidiano.

### ¿Cómo?

Prepara una carpeta nueva de práctica. Guarda cada reto en su propio archivo `reto1.py`, `reto2.py` o `reto3.py`. Anota los resultados esperados antes de ejecutar. Escribe en el editor y ejecuta desde la terminal de esa carpeta con `python3 -B reto1.py` en Linux/macOS o `py -B reto1.py` en Windows con iniciador configurado; cambia el nombre para los demás. La opción `-B` evita crear archivos de código compilado.

#### Fácil · Reto 1 · Minutos de lectura

Una lista contiene textos que representan minutos diarios. Suma únicamente enteros mayores que cero y cuenta como inválido todo texto no convertible, cero o negativo. Devuelve ambos totales desde una función; no pidas una entrada interactiva. Cambia los datos de prueba, no la regla.

| Datos | Mi predicción | Resultado observado | Explicación |
|---|---|---|---|
| `["20", "15", "tres", "-5", "0"]` | | | |
| `["10", "5"]` | | | |
| `[]` | | | |
| `["mal", "7"]` | | | |

En el último caso, explica qué ocurre con el dato posterior al error y por qué el ciclo puede continuar.

#### Intermedia · Reto 2 · Materiales por categoría

Recibes esta lista de categorías de materiales: `[" Papel ", "tinta", "papel", "", "TINTA"]`. Normaliza texto con espacios y mayúsculas; cuenta categorías en un diccionario, y cuenta textos vacíos por separado. Devuelve ambos resultados desde una función, sin modificar la lista inicial.

| Datos | Mi predicción | Resultado observado | Explicación |
|---|---|---|---|
| Lista indicada | | | |
| `["grapas", "GRAPAS"]` | | | |
| `[" ", ""]` | | | |
| `[]` | | | |

Antes de ejecutar, anota qué clave representa las dos formas de escribir una misma categoría. La salida de cada grupo debe mostrar su nombre y cantidad.

#### Difícil · Reto 3 · Pedidos de una actividad

Crea un archivo `pedidos.txt` en la misma carpeta. Cada línea contiene la cantidad de materiales solicitados. Construye una función con este objetivo: recibe un grupo de líneas, acepta solo enteros mayores que cero y devuelve el número de pedidos válidos, el total de materiales y las líneas inválidas. La función principal debe distinguir archivo ausente o no legible, sin inventar resultados.

~~~text
3
cinco
2
0
~~~

| Archivo de práctica | Mi predicción | Resultado observado | Explicación |
|---|---|---|---|
| Ejemplo indicado | | | |
| Dos líneas: 1 y 4 | | | |
| Archivo vacío | | | |
| No existe | | | |

No uses documentos reales. Si el archivo existe pero está vacío, eso es distinto de no poder abrirlo. Escribe una regla que permita demostrarlo.

### ¿Cuándo usarlo?

Cuando los datos llegan en grupos y necesitas revisar todos, incluso si ocurre un error en uno de ellos. Si una operación necesita ser indivisible, como un pago, no debes aplicar automáticamente esta regla de continuar.

### Entregables y criterios de aceptación

Para cada reto entrega el archivo Python, las entradas de la tabla (y un caso nuevo), la predicción y las salidas observadas, con una explicación. No copies la solución ni uses datos reales. Se acepta si reproduce la regla indicada, contempla el límite y no trata una entrada inválida como válida. Completa una actividad antes de pasar a la siguiente.

Los tres retos constituyen la práctica. Guarda tu código y una tabla de casos con el resultado esperado, observado y su explicación. Añade al menos un caso propio por reto. Si no coinciden, modifica una sola regla, vuelve a ejecutar y explica por qué cambió.

**Autoevaluación:** indica si resolviste sin ayuda, con una pista, con varias, consultando solución o después de repetir. Explica qué regla te costó y a qué aprendizaje volverás.

**Repaso posterior:**

- **24 h:** Suma minutos positivos de ["10","0","-1","5"], contando los inválidos.
- **7 días:** Agrupa los nombres de categoría [Papel, papel, espacios, Vidrio, papel] tras retirar espacios y pasar a minúsculas.
- **30 días:** Lee pedidos.txt con 3, mal, 0 y 2 (una cantidad por línea) y exige enteros positivos; genera resumen y comprueba qué hace ante ausencia y archivo vacío.

[Pistas por reto](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

**Verificación (27 de diciembre):** 12 de 12 ejecuciones desde archivos de práctica físicos con Python 3.12.16 en Linux; cuatro casos por reto, incluida ausencia de archivo. En Windows y macOS la ejecución sigue pendiente.

**Validación pedagógica:** pendiente de observación con estudiantes. Las comprobaciones técnicas conservadas corresponden al código de la solución, que no fue modificado en esta revisión.

**Nueva comprobación reproducible (27 de diciembre):** 13 casos, incluyendo las pruebas unitarias correspondientes cuando aplican, comprobados en Linux. [Verificador 13–18](../../../herramientas/verificar_python_13_18.py). No se certifica aprendizaje ni otros sistemas.

Fuentes: [Control de flujo](https://docs.python.org/3/tutorial/controlflow.html) · [Estructuras de datos](https://docs.python.org/3/tutorial/datastructures.html) · [Errores y excepciones](https://docs.python.org/3/tutorial/errors.html).

[← Capítulo 16](16-practicas-faciles.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 18](18-practicas-avanzadas.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-d).
