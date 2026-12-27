# 02 · Guarda datos y calcula un resultado

[← Portada](../README.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Punto de partida

Comprueba que puedes guardar y ejecutar un archivo con `print()` según el [capítulo 01](01-ejecuta-tu-primer-programa.md).

**Recupera lo aprendido:** Qué función muestra un mensaje? Qué diferencia hay entre código y salida? Explica sin mirar la lección anterior.

**Meta:** calcular el precio de varios cuadernos y detectar qué pasa si escribes un número como texto.

## De una compra a una cuenta

Vas a comprar tres cuadernos. Cada uno cuesta cuatro pesos. Antes de abrir el editor ya puedes calcular el total: 4 + 4 + 4 = 12. El programa hará esa misma cuenta. Si luego compras cinco, podrás cambiar la cantidad sin volver a escribir la fórmula.

### Las piezas que vas a usar

- **Valores y variables.** `3` es un valor entero: un número sin parte decimal. `cantidad` es el nombre que le damos a ese valor en el programa. A un nombre así lo llamamos **variable**. `precio_por_cuaderno` es otra variable; los guiones bajos unen las palabras del nombre.
- **Asignación (`=`).** Lee `cantidad = 3` como «asigna el valor 3 a `cantidad`». No es una pregunta ni una comparación: le indica a Python que use ese nombre para referirse al valor de la derecha.
- **Operaciones.** Python usa `+` para sumar, `-` para restar, `*` para multiplicar y `/` para dividir. Para esta compra basta `*`: en vez de sumar 4 tres veces, multiplicamos 3 por 4. Escribe un asterisco, no la letra `x`.
- **Salida (`print()`).** En el capítulo 01 mostraste un saludo con `print()`. Recuerda: los paréntesis rodean lo que le das a la función y las comillas indican qué es texto. Así, en `"Total:"` los dos puntos son parte del mensaje; no son una orden. `total`, sin comillas, indica que quieres mostrar el valor de esa variable.
- **Coma (`,`).** Dentro de `print()`, una coma **fuera de las comillas** separa una cosa de la siguiente. A cada cosa que le das a la función se le llama *argumento*. En `print("Cuadernos:", 3)`, el primer argumento es el texto `"Cuadernos:"` y el segundo es el número `3`. Sale `Cuadernos: 3`: Python pone un espacio por defecto entre los argumentos, no imprime la coma que los separa. Una coma **dentro de las comillas**, como la de `print("Hola, Ana")`, es parte del mensaje y sí aparece.
- **El nombre del archivo.** El final `.py` identifica el archivo de Python. Como en el capítulo 01, el código va en el editor; el nombre del archivo va después de `py`, `python` o `python3` en la terminal para indicar qué archivo ejecutar.

### ¿Por qué?

Porque una cuenta escrita como `3 * 4` da 12, pero no dice qué representa cada número. Al ponerle nombre a la cantidad y al precio, puedes entender la fórmula y cambiar un dato sin tocar la operación.

### ¿Para qué?

Para tomar dos datos, calcular un resultado y mostrarlo. Aquí los datos son cantidad y precio; en otra práctica podrían ser las filas de un salón y los asientos por fila.

### ¿Cómo?

En tu editor, abre un archivo nuevo llamado `cuadernos.py`. Constrúyelo en tres pasos. Cada bloque continúa el anterior; no borres las líneas que ya escribiste.

**1. Ponle nombre a cada dato.** Escribe estas dos líneas. Python registra los valores, pero todavía no muestra nada porque no le has pedido imprimir.

~~~python
cantidad = 3
precio_por_cuaderno = 4
~~~

**2. Escribe la cuenta.** Debajo, agrega la siguiente línea. Python primero busca los valores de los dos nombres a la derecha, los multiplica y asigna el resultado al nombre `total`. Antes de seguir, anota cuánto esperas y explica esa secuencia con tus palabras.

~~~python
total = cantidad * precio_por_cuaderno
~~~

**3. Muestra el resultado.** Agrega una última línea. Antes de escribirla, señala los tres argumentos: la etiqueta, el número guardado en `total` y la palabra `pesos`. Hay dos comas que los separan. Predice cuáles signos sí se verán en pantalla.

~~~python
print("Total:", total, "pesos")
~~~

Guarda el archivo. Ahora sí pasa del editor a la terminal, en la misma carpeta del capítulo 01. En Windows usa `py cuadernos.py` (o `python cuadernos.py` si fue el comando que comprobaste); en Linux o macOS, `python3 cuadernos.py`. Compara la salida con tu cuenta a mano:

<details><summary>Contrasta el resultado después de predecir</summary>

~~~text
Total: 12 pesos
~~~

![Cantidad 3 multiplicada por el precio 4 da un total de 12 pesos.](../assets/mapa-02.svg)

</details>

**Un programa puede correr y aun así dar un resultado incorrecto.** Antes de probarlo, piensa qué cambiaría si escribieras `cantidad = "3"`. Las comillas convierten ese dato en texto, aunque por fuera parezca un número. En Python, `"3" * 4` repite el texto cuatro veces: el resultado sería `Total: 3333 pesos`, no 12. Si quieres comprobarlo, prueba el cambio y luego quita las comillas. La cuenta a mano te ayudó a descubrir un error que Python no señaló.

### ¿Cuándo usarlo?

Usa variables cuando una cantidad o un precio pueda cambiar. Usa enteros para contar cuadernos; usa texto para nombres o etiquetas que no participan en la cuenta. En este ejemplo ponemos nosotros los datos: en el capítulo siguiente aprenderás a pedirlos.

### Modifica y comprueba

Cambia la cantidad de cuadernos a cinco y conserva la fórmula. Predice antes la cantidad total y compara después.

**Límite:** No estamos validando cantidades ni representando pagos reales. Una operación puede ejecutarse sin errores y dar un valor incorrecto si un dato es texto.

## Prácticas independientes

Trabaja en archivos de práctica nuevos, con datos ficticios. Antes de ejecutar, registra tu predicción; después anota lo observado y explica cualquier diferencia. No consultes la solución hasta haber intentado cada reto. Usa las instrucciones de ejecución de este capítulo y del capítulo 01.

### Fácil · Entradas de evento

Vendes seis entradas a cinco pesos cada una. Escribe un programa nuevo con nombres para cantidad y precio; cambia la cantidad a cero y ejecuta de nuevo.

**Entrega y aceptación:** Guarda `entradas.py`, registra predicciones, salidas y por qué la fórmula sigue funcionando. El total debe coincidir con la multiplicación manual.

### Intermedia · Inventario de sillas

Hay cuatro filas de siete sillas. Se retiran tres sillas para repararlas. Calcula cuántas quedan; repite retirando cero.

**Entrega y aceptación:** Un programa con variables y operaciones; la salida debe coincidir con el conteo manual para ambos casos, sin modificar los datos de filas.

### Difícil · Factura equivocada

Un programa de práctica muestra `Total: 444 pesos` cuando debe mostrar el costo real de tres artículos de cuatro pesos. Recibiste este código:

~~~python
precio = "4"
articulos = 3
total = precio * articulos
print("Total:", total, "pesos")
~~~
Diagnostica el síntoma y comprueba la corrección con tres artículos y con cero.

**Entrega y aceptación:** Entrega predicciones, salidas y código corregido. Debe hacer una cuenta numérica, no repetir texto.


[Abre pistas progresivas](../practicas/02-pistas.md) cuando lo necesites. [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md) solo después de intentar resolver. Los resultados y el código completo están separados.

### Autoevaluación y repaso

- Sin mirar, explica la regla aplicada, cómo la comprobaste y cuándo no sirve.
- Registra por cada reto tu nivel de ayuda: sin ayuda / una pista / varias pistas / consulté solución / repetí después de consultar. No es una nota, sino una evidencia para elegir qué reforzar.
- **24 h:** Calcula 4 libros a 350 pesos con cantidad y precio como enteros.
- **7 días:** Un presupuesto de 2,000 pesos paga 3 libros de 350 y 2 cuadernos de 125. Guarda ambos importes y calcula el saldo.
- **30 días:** Un informe de tres artículos de precio 350 muestra 350350350. En una copia de práctica identifica si el precio es texto; corrige para 3 y 0 artículos, cotejando la multiplicación.

Los plazos son orientativos; cambia de contexto y revisa la solución solo después de probar.

**Validación 3.0 (27/12/2026):** 6 comprobaciones de proceso correctas con Python 3.12.16 en Linux a partir de los archivos de solución en carpetas temporales; se contrastaron las salidas y, cuando correspondía, errores deliberados o archivos. No certifica todas las variantes ni Windows/macOS. Observación pedagógica pendiente.

Fuentes: [Tutorial oficial de Python: números y texto](https://docs.python.org/3.14/tutorial/introduction.html) y [referencia de `print()`](https://docs.python.org/3/library/functions.html#print). Se consultó el índice de *Python Notes for Professionals* (GoalKicker) como referencia editorial. Los ejemplos y diagramas son originales.

[← 01 · Ejecuta tu primer programa en Python](01-ejecuta-tu-primer-programa.md).

**Autonomía formativa:** 0 todavía no puedo resolverlo; 1 consulté la solución; 2 usé pistas; 3 sin ayuda; 4 además puedo explicar y adaptar. Registra ejecución pendiente aparte si no dispones del entorno.

[Continúa con el capítulo 03](03-pide-un-dato-y-conviertelo.md) · [Encargo acumulativo de este tramo (al finalizarlo)](../EVALUACIONES-ACUMULATIVAS.md#evaluacion-a).
