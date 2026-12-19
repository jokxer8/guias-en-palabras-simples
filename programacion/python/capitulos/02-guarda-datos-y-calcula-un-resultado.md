# 02 · Guarda datos y calcula un resultado

[← Portada](../README.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

**Antes de empezar:** usa la misma carpeta y el mismo comando de ejecución del capítulo 01, cambiando el nombre del archivo a `cuadernos.py`.

**Meta:** calcular el precio de varios cuadernos y detectar qué pasa si escribes un número como texto.

## De una compra a una cuenta

Si cada cuaderno cuesta 4 pesos y llevas 3, puedes hacer la cuenta de cabeza: deben salir 12 pesos. El programa hará lo mismo para cualquier cantidad que pongas. Antes de escribirlo, mira las tres piezas: `=` guarda un valor con un nombre (por ejemplo, `cantidad = 3`), `*` multiplica y `print()` enseña el total en la terminal.

La diferencia clave de hoy: `3` se puede usar para calcular; `"3"` es un texto. Python puede aceptar ambos y dar resultados distintos. Por eso, además de mirar si hay un aviso, vas a comparar la salida con la cuenta que esperabas.

### ¿Por qué?

Si cambian las cantidades, puedes volver a calcular el total sin reescribir la operación. Y si el resultado no coincide con lo que esperabas, puedes revisar los datos antes de cambiar el resto del programa.

### ¿Para qué?

Para usar **variables**, que aquí son nombres para referirte a valores, y distinguir dos tipos básicos: un **entero** es un número sin parte decimal, como `3`; una **cadena de texto** es una secuencia de caracteres, como `"3"`. Pueden verse iguales cuando aparecen solos en pantalla, pero Python no los trata igual.

![Cantidad 3 multiplicada por el precio 4 da un total de 12 pesos.](../assets/mapa-02.svg)

### ¿Cómo?

Guarda estas instrucciones en un archivo nuevo llamado `cuadernos.py`:

~~~python
cantidad = 3
precio_por_cuaderno = 4
total = cantidad * precio_por_cuaderno
print("Total:", total, "pesos")
~~~

1. Con `=` le das un nombre a un valor: `cantidad` se refiere al número 3.
2. Con `*` multiplicas la cantidad de cuadernos por el precio de uno.
3. Con `print` muestras el resultado entre dos textos. Las comas separan las tres partes; en pantalla quedan separadas por espacios.

En Windows usa `py cuadernos.py` (o `python cuadernos.py` si esa fue tu opción comprobada). En Linux o macOS usa `python3 cuadernos.py`. Debe aparecer:

~~~text
Total: 12 pesos
~~~

**Prueba un cambio y deshazlo:** escribe `cantidad = "3"`, guarda y vuelve a ejecutar. Verás `Total: 3333 pesos`. Python interpretó `"3" * 4` como «repite el texto cuatro veces». Quita las comillas, guarda y verifica que reaparece `12`. No todo error da un aviso: por eso conviene predecir el resultado.

### ¿Cuándo usarlo?

Cuando una cuenta depende de datos que cambian, como cantidades o precios. Conserva como texto lo que no se usa para calcular, como una etiqueta; en esta primera práctica usa números enteros para la cuenta. No estamos construyendo todavía un sistema de cobros.

### Práctica

Deja el precio en 4. Antes de ejecutar, anota qué saldría si compras **5 cuadernos** y qué saldría si compras **0**. Cambia solo la cantidad y verifica cada caso. Todavía no estamos validando datos negativos ni pidiendo que otra persona escriba los datos.

<details><summary>Pista</summary>

Solo cambia el número a la derecha de `cantidad =`. Deja que `total` se vuelva a calcular.

</details>

<details><summary>Solución y comprobación</summary>

Con `cantidad = 5` debe salir `Total: 20 pesos`; con `cantidad = 0`, `Total: 0 pesos`. Si el resultado es texto repetido, revisa que la cantidad y el precio no estén entre comillas. Si no cambió, comprueba que guardaste el archivo antes de ejecutarlo.

</details>

Fuente: [Tutorial oficial de Python: números y texto](https://docs.python.org/3.14/tutorial/introduction.html). Se consultó el índice de *Python Notes for Professionals* (GoalKicker) como referencia editorial. Los ejemplos y diagramas son originales.

[← 01 · Ejecuta tu primer programa en Python](01-ejecuta-tu-primer-programa.md) · **Siguiente (pendiente):** Pide un dato y conviértelo.
