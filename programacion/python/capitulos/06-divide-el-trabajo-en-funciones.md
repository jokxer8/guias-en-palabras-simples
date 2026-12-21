# 06 · Divide el trabajo en funciones

[← Capítulo 05](05-repite-instrucciones-con-for.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Organiza datos con listas y diccionarios.

Ya sabes repetir la cuenta para todos los pedidos juntos. Ahora imagina que primero quieres mostrar el precio de tres cuadernos y más tarde usar el precio de cinco para otro informe. Una función te permite guardar la regla del precio, pedirle el resultado cuando lo necesites y decidir después si lo muestras.

## Las piezas que vas a usar

- **Definición (`def`).** Escribe `def costo_pedido(cantidad):` para crear una función llamada `costo_pedido`. El guion bajo forma parte del nombre y separa sus dos palabras. Los paréntesis en esa línea rodean el dato que la función espera. `cantidad` es un parámetro: el nombre que ese dato tiene dentro de la función.
- **Bloque.** `:` anuncia las instrucciones de la función. Van con cuatro espacios iniciales. Definir la función no ejecuta todavía la cuenta.
- **Resultado (`return`).** `return cantidad * 4` multiplica el dato por cuatro y entrega el resultado al lugar que llamó a la función. No lo muestra: aquí `print()` sigue siendo quien escribe en la pantalla.
- **Llamada y argumento.** En `costo_pedido(3)` los paréntesis ya no anuncian un dato esperado: contienen el valor concreto 3, llamado argumento. `primero = costo_pedido(3)` guarda el número devuelto usando el `=` que ya conoces.

![Llama con una cantidad; luego Calcula en la función; luego Devuelve el total.](../assets/mapa-06.svg)

### ¿Por qué?

Si la tarifa cambia, basta corregir la regla donde la definiste. No necesitas buscar todas las cuentas duplicadas.

### ¿Para qué?

Reusar una cuenta con dos entradas y distinguir claramente devolver un valor de mostrarlo.

### ¿Cómo?

1. Define la función con un parámetro. En su bloque, devuelve el precio calculado con `return`.
2. Llama la función con 3 y con 5. Guarda cada resultado con un nombre distinto.
3. Muestra los dos valores al final. Antes de ejecutar, predice qué se vería si dejaras las llamadas pero quitaras las líneas con `print()`.

Guarda el archivo `costo_pedido.py` en tu editor. En la terminal, desde la carpeta donde lo guardaste, ejecuta `py costo_pedido.py` si usas Windows con el iniciador de Python, o `python3 costo_pedido.py` en Linux o macOS. Después del comando va un espacio y el nombre del archivo; no escribas el comando dentro del programa. Si no recuerdas cómo abrir la terminal, vuelve al [capítulo 01](01-ejecuta-tu-primer-programa.md).

~~~python
def costo_pedido(cantidad):
    return cantidad * 4

primero = costo_pedido(3)
segundo = costo_pedido(5)
print("Primer pedido:", primero, "pesos")
print("Segundo pedido:", segundo, "pesos")
~~~

Salida esperada:

~~~text
Primer pedido: 12 pesos
Segundo pedido: 20 pesos
~~~

Cambia 5 por 0: el segundo precio debe ser 0. Sin `print()` no verás nada, aunque las llamadas calculen. Si aparece `None` (la forma en que Python representa la ausencia de un resultado útil aquí), revisa que el cálculo esté detrás de `return` y no solo dentro de un `print()` en la función.

### ¿Cuándo usarlo?

Cuando la misma regla se necesita en distintos lugares o cuando quieres usar el valor que calcula sin mezclarlo con el mensaje en pantalla. Aquí usamos cantidades ya válidas; no añadimos validación nueva.

### Práctica

Una caja lleva 6 lápices. Escribe una función que reciba cuántas cajas hay y devuelva la cantidad de lápices. Comprueba 2 cajas y 7 cajas, y luego 0. Elige un nombre que indique lo que devuelve. Deja los mensajes fuera de la función.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Verificación:** 4 casos ejecutados en Linux con Python 3.12.16.

Fuente: [tutorial oficial de Python](https://docs.python.org/3/tutorial/controlflow.html#defining-functions).

[← Capítulo 05](05-repite-instrucciones-con-for.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 07 · Organiza datos con listas y diccionarios.
