# 02 · Guarda datos y calcula un resultado

[← Portada](../README.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** usa la misma carpeta y el mismo comando de ejecución del capítulo 01, cambiando el nombre del archivo a `cuadernos.py`.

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

![Cantidad 3 multiplicada por el precio 4 da un total de 12 pesos.](../assets/mapa-02.svg)

### ¿Cómo?

En tu editor, abre un archivo nuevo llamado `cuadernos.py`. Constrúyelo en tres pasos. Cada bloque continúa el anterior; no borres las líneas que ya escribiste.

**1. Ponle nombre a cada dato.** Escribe estas dos líneas. Python registra los valores, pero todavía no muestra nada porque no le has pedido imprimir.

~~~python
cantidad = 3
precio_por_cuaderno = 4
~~~

**2. Escribe la cuenta.** Debajo, agrega la siguiente línea. Python primero busca los valores de los dos nombres a la derecha, multiplica `3 * 4` y luego asigna `12` al nombre `total`. Antes de seguir, intenta decir esa secuencia con tus palabras.

~~~python
total = cantidad * precio_por_cuaderno
~~~

**3. Muestra el resultado.** Agrega una última línea. Antes de escribirla, señala los tres argumentos: la etiqueta, el número guardado en `total` y la palabra `pesos`. Hay dos comas que los separan. Predice cuáles signos sí se verán en pantalla.

~~~python
print("Total:", total, "pesos")
~~~

Guarda el archivo. Ahora sí pasa del editor a la terminal, en la misma carpeta del capítulo 01. En Windows usa `py cuadernos.py` (o `python cuadernos.py` si fue el comando que comprobaste); en Linux o macOS, `python3 cuadernos.py`. Compara la salida con tu cuenta a mano:

~~~text
Total: 12 pesos
~~~

**Un programa puede correr y aun así dar un resultado incorrecto.** Antes de probarlo, piensa qué cambiaría si escribieras `cantidad = "3"`. Las comillas convierten ese dato en texto, aunque por fuera parezca un número. En Python, `"3" * 4` repite el texto cuatro veces: el resultado sería `Total: 3333 pesos`, no 12. Si quieres comprobarlo, prueba el cambio y luego quita las comillas. La cuenta a mano te ayudó a descubrir un error que Python no señaló.

### ¿Cuándo usarlo?

Usa variables cuando una cantidad o un precio pueda cambiar. Usa enteros para contar cuadernos; usa texto para nombres o etiquetas que no participan en la cuenta. En este ejemplo ponemos nosotros los datos: en el capítulo siguiente aprenderás a pedirlos.

### Práctica

Imagina que ahora vendes entradas: tienes **6 entradas** y cada una cuesta **5 pesos**. Sin mirar la solución, calcula el total a mano y escribe un programa nuevo en `entradas.py`. Elige tus propios nombres, escribe la operación y usa `print()` para que el mensaje diga cuánto cuestan las entradas. Luego prueba con **0 entradas**. Explica por qué no tuviste que cambiar la fórmula.

<details><summary>Pista</summary>

Identifica los dos datos que ya sabes y ponle un nombre a cada uno. Para el tercer nombre, combina los dos primeros con el operador que expresa «tantas entradas a tantos pesos cada una». Si ves el nombre de la variable en pantalla en vez del número, mira si lo pusiste entre comillas.

</details>

<details><summary>Solución y comprobación</summary>

~~~python
entradas = 6
precio_por_entrada = 5
total = entradas * precio_por_entrada
print("Total de las entradas:", total, "pesos")
~~~

Debe salir `Total de las entradas: 30 pesos`. Si cambias `entradas` a `0`, debe salir `Total de las entradas: 0 pesos`. La fórmula no cambió: siempre multiplica la cantidad por el precio de una entrada.

</details>

Fuentes: [Tutorial oficial de Python: números y texto](https://docs.python.org/3.14/tutorial/introduction.html) y [referencia de `print()`](https://docs.python.org/3/library/functions.html#print). Se consultó el índice de *Python Notes for Professionals* (GoalKicker) como referencia editorial. Los ejemplos y diagramas son originales.

[← 01 · Ejecuta tu primer programa en Python](01-ejecuta-tu-primer-programa.md) · [Siguiente: 03 · Pide un dato y conviértelo](03-pide-un-dato-y-conviertelo.md).
