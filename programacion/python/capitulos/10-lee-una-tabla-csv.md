# 10 · Lee una tabla CSV

[← Capítulo 09](09-entiende-los-errores-y-valida-entradas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Una lista de pedidos puede guardarse en una hoja de cálculo y exportarse a un archivo CSV. A veces faltan datos: una fila tiene el producto, pero no la cantidad. Antes de calcular o importar los pedidos conviene saber cuántas filas contienen los campos previstos. Hoy leerás ese archivo como tabla y separarás las filas completas de las incompletas sin cambiar la información original.

## Antes de avanzar

[Capítulo 07](07-organiza-datos-con-listas-y-diccionarios.md), [08](08-lee-y-escribe-archivos-de-texto.md) y [09](09-entiende-los-errores-y-valida-entradas.md): explica cómo comprobar que una posición existe antes de consultarla; cómo leer un archivo sin modificarlo y cómo reconocer una ausencia.

Intenta responder sin mirar la solución. Si no puedes, vuelve a la referencia y practica otro ejemplo.

## Las piezas que vas a usar

- CSV significa «valores separados por comas» en este ejemplo. En los datos sencillos de esta práctica cada línea contiene un registro; la coma separa campos. Esta tabla de práctica no tiene encabezado: la primera línea ya es un dato. Si un campo contiene una coma propia, como «Tinta, azul», se encierra en comillas dobles. Hay variantes con punto y coma u otros separadores; aquí usaremos coma.
- `import csv` incorpora un módulo de la biblioteca estándar de Python: un conjunto de herramientas que ya está disponible sin instalar paquetes adicionales.
- `with open("pedidos.csv", "r", encoding="utf-8", newline="") as archivo:` recupera la apertura de archivos del capítulo 08. La opción nueva `newline=""` deja que el lector CSV interprete los saltos de línea; las comillas sin contenido representan una cadena vacía. Las comas separan argumentos y el igual de las dos opciones indica sus nombres. No se escribe ni se altera el archivo con el modo `"r"`.
- `lector = csv.reader(archivo)` crea un lector de filas; el punto accede a la herramienta `reader` dentro de `csv` y los paréntesis reciben el archivo. El signo `=` asigna el lector a un nombre.
- `for fila in lector:` recorre las filas una a una. Cada `fila` es una lista de textos. `len(fila)` obtiene cuántos campos tiene; `==` compara igualdad, a diferencia de `=`, que asigna.
- `fila[0]` y `fila[1]` consultan el primer y segundo campo mediante corchetes. Los índices comienzan en cero (capítulo 07). `!=` significa «distinto de». Comparamos con `""` para comprobar que un campo no esté vacío.
- `and` une condiciones: cada una tiene que ser verdadera. Python evalúa de izquierda a derecha y se detiene si una resulta falsa. Por eso primero verificamos que existen dos campos y solo después consultamos sus posiciones, evitando un error al intentar acceder a un campo inexistente.
- `if` y `else` eligen un grupo. Los dos puntos abren cada bloque y sus líneas añaden cuatro espacios de sangría. `correctas = correctas + 1` toma el contador actual, suma uno y guarda el nuevo valor. `print("Correctas:", correctas)` muestra etiqueta y contador, separados por un espacio; la coma separa argumentos de la función, no concatena texto.

- Un CSV puede contener saltos de línea dentro de campos entre comillas: el lector entrega registros lógicos, no necesariamente cada línea física. `strip()` devuelve texto sin espacios al inicio y al final; úsalo solo cuando tu regla considere blancos como vacío. `int()` y `ValueError` permiten revisar cantidades cuando sea requisito, más allá de la estructura. `or` exige al menos una condición verdadera. `!=` compara desigualdad, `+= 1` incrementa y `return estructura, invalidas, validas` devuelve tres valores juntos, mostrados entre paréntesis.

![Una fila entra al lector CSV, se valida su cantidad de campos y se suma al contador correspondiente.](../assets/mapa-10.svg)

Para validar una fila, conviene comprobar su longitud antes de consultar posiciones. `not texto.strip()` pregunta si quedó vacío después de retirar espacios periféricos; `not` invierte el resultado lógico. Con `or`, el segundo término no se consulta si el primero ya es verdadero. Anticipa qué sucede con `["R1"]`, `[" ", "4"]` y `["R2", "4"]` en este ejemplo de papel y luego ejecútalo:

~~~python
for fila in [["R1"], [" ", "4"], ["R2", "4"]]:
    if len(fila) != 2 or not fila[0].strip():
        print("Revisar")
    else:
        print("Forma válida")
~~~

La forma válida todavía no certifica la cantidad. `csv.Error` representa un problema que el lector CSV puede detectar; en la lectura real no se debe emitir un informe de éxito si ese error interrumpió la revisión.

### ¿Por qué?

Si divides una fila simplemente por cada coma, puedes romper un nombre que contiene una coma entre comillas. El módulo CSV interpreta esta estructura correctamente.

### ¿Para qué?

Separar registros completos de los que requieren revisión antes de utilizarlos. «Completa» significa aquí exactamente dos campos no vacíos. No significa que la cantidad sea un entero válido ni que esté dentro de un rango. El ejemplo básico solo comprueba dos campos no vacíos. El puente anterior y las prácticas intermedia y difícil extienden esa regla a blancos y cantidades numéricas; no abordamos todos los formatos CSV posibles ni encabezados en estas actividades.

### ¿Cómo?

Crea una carpeta nueva de práctica y, en el editor, guarda este contenido como `pedidos.csv` en UTF-8, sin encabezados. Asegúrate de no guardarlo como `pedidos.csv.txt`.

~~~csv
Cuaderno,3
Lápiz,
Goma,2
Regla
~~~

Antes de programar, mira las cuatro filas. Sin consultar el resultado siguiente, escribe cuáles cumplen la regla y cuáles requieren revisión. Después ejecuta el programa y compara.

Guarda `revisa_pedidos.py` en tu editor dentro de la misma carpeta. Los contadores comienzan en cero. El lector entrega una fila, se evalúan sus condiciones y se incrementa exactamente un contador. Ejecuta desde la terminal `py revisa_pedidos.py` (Windows con iniciador de Python) o `python3 revisa_pedidos.py` (Linux/macOS).

~~~python
import csv

correctas = 0
incompletas = 0

with open("pedidos.csv", "r", encoding="utf-8", newline="") as archivo:
    lector = csv.reader(archivo)
    for fila in lector:
        if len(fila) == 2 and fila[0] != "" and fila[1] != "":
            correctas = correctas + 1
        else:
            incompletas = incompletas + 1

print("Correctas:", correctas)
print("Incompletas:", incompletas)
~~~

<details><summary>Contrasta el resultado después de predecir</summary>

~~~text
Correctas: 2
Incompletas: 2
~~~

</details>

Añade una fila `"Tinta, azul",2` al archivo de práctica, anota tu predicción y ejecuta otra vez. Compara con tres completas y dos incompletas. La coma dentro de las comillas pertenece al nombre. Después prueba con un CSV vacío: ambos contadores deben permanecer en cero. No necesitas modificar el programa para cada fila.

Si aparece `FileNotFoundError`, revisa el nombre y la carpeta actual como en el capítulo 09. Si obtienes más incompletas de lo esperado, abre el archivo como texto para revisar el separador. Una fila con tres campos también pertenece al grupo incompleto según nuestra regla. No borres ninguna fila: solo estamos informando.

### ¿Cuándo usarlo?

Al revisar exportaciones sencillas de las que conozcas la estructura, antes de importarlas a una aplicación. Para archivos con encabezados, otros separadores o registros con reglas adicionales habrá que adaptar la lectura y la validación.

### Prácticas independientes

Realiza cada reto en una carpeta de práctica nueva. Antes de ejecutar, escribe tu predicción; guarda el código y una tabla con caso, predicción, salida observada y decisión. Las soluciones y pistas están aparte: no las abras hasta intentar resolver.

#### Fácil · Revisa préstamos

Crea `prestamos.csv`, sin encabezado: `Atlas,1`, `Mapa,`, `Libro,5`. Cada fila válida tiene dos campos no vacíos. Cuenta filas válidas e incompletas. No alteres el CSV.

**Criterio de aceptación:** Registra una tabla con tu predicción y la salida, luego añade `Diccionario,3,otra` y una fila con nombre que contenga coma entre comillas.

#### Intermedia · Suma cantidades

Un comedor tiene `comedor.csv` con `Pan,4`, `Agua,2`, `,1`, `Jugo,cero`, `Fruta,-1`, `Sal`. Acepta un nombre no vacío y cantidad entera mayor que cero. Suma cantidades de filas aceptadas y cuenta rechazadas.

**Criterio de aceptación:** Entrega reporte con total, rechazadas y prueba de archivo vacío; no escribas en el CSV.

#### Difícil · Conserva un registro de revisión

Una biblioteca te entrega `libros.csv`: `"Ciencia, nivel 1",2`, `Arte,0`, `Mapa,mal`, `Atlas`, `Historia,3`. El encargo distingue tres grupos: estructura incorrecta (no exactamente dos campos o nombre en blanco), cantidad inválida (no entero o negativo), cantidad válida (cero permitido). Devuelve el número de cada grupo desde una función que recibe el nombre del archivo.

**Criterio de aceptación:** Entrega función, reporte, prueba original y prueba con una fila de tres campos más; los contadores deben sumar todas las filas e informar archivo ausente sin inventar totales.

[Pistas progresivas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

### Comprueba tu aprendizaje

¿Puedes explicar la regla, anticipar una salida, modificar un dato, corregir un error y justificar por qué el resultado cumple el encargo? Registra si lo resolviste sin ayuda, con una pista conceptual, varias pistas, solución o después de repetir. Si no coincide, observa el síntoma, formula dos causas posibles, revisa la línea o dato correspondiente, cambia una cosa y prueba de nuevo. Si necesitas copiar el procedimiento, vuelve a practicar con otros datos.

**Repaso posterior:**

- **24 h:** Clasifica estas filas CSV sin encabezado: `Regla,2`, `Goma`, `Lápiz,3`; cuenta forma válida e inválida.
- **7 días:** Lee `Borrador,2`, `"Tinta, azul",3`, `Cinta,mal`, `Cuaderno`; suma enteros positivos y distingue formato de valor.
- **30 días:** Un reporte de pedidos `A,2`, `B,-1`, `C`, `D,4`, `"E, grande",3` marca todo correcto. Define revisión estructural y numérica; entrega totales sin tocar el archivo.

**Validación 3.0 (27/12/2026):** 8 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente. Se conserva la comprobación histórica separada.

**Verificación:** cinco comprobaciones en Linux con Python 3.12.16 del lector CSV usando archivos simulados en memoria: ejemplo, coma entre comillas, archivo vacío, campos extra o ausentes y práctica. No certifica otros dialectos ni ejecución en Windows/macOS.

Fuente: [Biblioteca estándar de Python: lector CSV](https://docs.python.org/3/library/csv.html#csv.reader).

[← Capítulo 09](09-entiende-los-errores-y-valida-entradas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 11](11-guarda-datos-en-json.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-c).

**Comprobación del puente 3.1:** se ejecutó el nuevo ejemplo Python incluido en esta lección en Python 3.12.16/Linux, mediante [verificador de evaluaciones y puentes](../practicas/verificar_evaluaciones_3_1.py); las otras variantes nuevas de repaso no se certifican por este resultado.
