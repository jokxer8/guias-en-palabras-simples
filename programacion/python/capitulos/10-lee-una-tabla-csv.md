# 10 · Lee una tabla CSV

[← Capítulo 09](09-entiende-los-errores-y-valida-entradas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 11 · Guarda datos en JSON.

Una lista de pedidos puede guardarse en una hoja de cálculo y exportarse a un archivo CSV. A veces faltan datos: una fila tiene el producto, pero no la cantidad. Antes de calcular o importar los pedidos conviene saber cuántas filas contienen los campos previstos. Hoy leerás ese archivo como tabla y separarás las filas completas de las incompletas sin cambiar la información original.

## Las piezas que vas a usar

- CSV significa «valores separados por comas» en este ejemplo. Cada línea representa una fila; la coma separa campos. Esta tabla de práctica no tiene encabezado: la primera línea ya es un dato. Si un campo contiene una coma propia, como «Tinta, azul», se encierra en comillas dobles. Hay variantes con punto y coma u otros separadores; aquí usaremos coma.
- `import csv` incorpora un módulo de la biblioteca estándar de Python: un conjunto de herramientas que ya está disponible sin instalar paquetes adicionales.
- `with open("pedidos.csv", "r", encoding="utf-8", newline="") as archivo:` recupera la apertura de archivos del capítulo 08. La opción nueva `newline=""` deja que el lector CSV interprete los saltos de línea; las comillas sin contenido representan una cadena vacía. Las comas separan argumentos y el igual de las dos opciones indica sus nombres. No se escribe ni se altera el archivo con el modo `"r"`.
- `lector = csv.reader(archivo)` crea un lector de filas; el punto accede a la herramienta `reader` dentro de `csv` y los paréntesis reciben el archivo. El signo `=` asigna el lector a un nombre.
- `for fila in lector:` recorre las filas una a una. Cada `fila` es una lista de textos. `len(fila)` obtiene cuántos campos tiene; `==` compara igualdad, a diferencia de `=`, que asigna.
- `fila[0]` y `fila[1]` consultan el primer y segundo campo mediante corchetes. Los índices comienzan en cero (capítulo 07). `!=` significa «distinto de». Comparamos con `""` para comprobar que un campo no esté vacío.
- `and` une condiciones: cada una tiene que ser verdadera. Python evalúa de izquierda a derecha y se detiene si una resulta falsa. Por eso primero verificamos que existen dos campos y solo después consultamos sus posiciones, evitando un error al intentar acceder a un campo inexistente.
- `if` y `else` eligen un grupo. Los dos puntos abren cada bloque y sus líneas añaden cuatro espacios de sangría. `correctas = correctas + 1` toma el contador actual, suma uno y guarda el nuevo valor. `print("Correctas:", correctas)` muestra etiqueta y contador, separados por un espacio; la coma separa argumentos de la función, no concatena texto.

![Una fila entra al lector CSV, se valida su cantidad de campos y se suma al contador correspondiente.](../assets/mapa-10.svg)

### ¿Por qué?

Si divides una fila simplemente por cada coma, puedes romper un nombre que contiene una coma entre comillas. El módulo CSV interpreta esta estructura correctamente.

### ¿Para qué?

Separar registros completos de los que requieren revisión antes de utilizarlos. «Completa» significa aquí exactamente dos campos no vacíos. No significa que la cantidad sea un entero válido ni que esté dentro de un rango. En este capítulo no comprobamos cantidades numéricas, espacios en blanco, encabezados ni todos los formatos CSV posibles.

### ¿Cómo?

Crea una carpeta nueva de práctica y, en el editor, guarda este contenido como `pedidos.csv` en UTF-8, sin encabezados. Asegúrate de no guardarlo como `pedidos.csv.txt`.

~~~csv
Cuaderno,3
Lápiz,
Goma,2
Regla
~~~

Antes de programar, mira las cuatro filas. Cuaderno y Goma tienen dos campos poblados. Lápiz tiene dos campos, pero el segundo está vacío. Regla tiene solo uno. Por tanto, anticipa dos filas completas y dos incompletas.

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

Salida esperada:

~~~text
Correctas: 2
Incompletas: 2
~~~

Añade una fila `"Tinta, azul",2` al archivo de práctica y predice el cambio: debería haber tres completas y dos incompletas. La coma dentro de las comillas pertenece al nombre. Después prueba con un CSV vacío: ambos contadores deben permanecer en cero. No necesitas modificar el programa para cada fila.

Si aparece `FileNotFoundError`, revisa el nombre y la carpeta actual como en el capítulo 09. Si obtienes más incompletas de lo esperado, abre el archivo como texto para revisar el separador. Una fila con tres campos también pertenece al grupo incompleto según nuestra regla. No borres ninguna fila: solo estamos informando.

### ¿Cuándo usarlo?

Al revisar exportaciones sencillas de las que conozcas la estructura, antes de importarlas a una aplicación. Para archivos con encabezados, otros separadores o registros con reglas adicionales habrá que adaptar la lectura y la validación.

### Práctica

Ahora revisa préstamos de una biblioteca. Crea `prestamos.csv` con tres filas: Atlas con 1 préstamo, Mapa sin número y Libro con 5. Diseña un programa para contar los registros completos e incompletos y comprueba que la suma coincide con sus tres filas. Crea una cuarta fila con tres campos y anticipa cuál contador aumentará. Explica por qué no basta con contar comas.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Verificación:** cinco comprobaciones en Linux con Python 3.12.16 del lector CSV usando archivos simulados en memoria: ejemplo, coma entre comillas, archivo vacío, campos extra o ausentes y práctica. No certifica otros dialectos ni ejecución en Windows/macOS.

Fuente: [Biblioteca estándar de Python: lector CSV](https://docs.python.org/3/library/csv.html#csv.reader).

[← Capítulo 09](09-entiende-los-errores-y-valida-entradas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 11 · Guarda datos en JSON.
