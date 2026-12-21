# 05 · Repite instrucciones con for

[← Capítulo 04](04-toma-decisiones-con-if.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 06 →](06-divide-el-trabajo-en-funciones.md)

Ayer calculaste la compra de una persona. Hoy tienes tres pedidos y el precio sigue siendo cuatro pesos por cuaderno. No necesitas escribir tres veces la misma cuenta: puedes guardar las cantidades juntas y pedirle a Python que repita la operación una vez por pedido.

## Las piezas que vas a usar

- **Lista (`[` y `]`).** Los corchetes rodean un grupo de valores en orden. En `[3, 0, 5]`, las comas separan tres cantidades: 3, 0 y 5. `[]` es una lista vacía; `[0]` contiene un pedido de cero cuadernos. No son lo mismo.
- **Repetición (`for` e `in`).** Lee `for cantidad in pedidos:` como «para cada cantidad en pedidos». `pedidos` es el nombre de toda la lista; `cantidad` recibe un solo valor, primero 3, después 0 y por último 5.
- **Dos puntos y cuatro espacios.** Como en el capítulo 04, `:` al final de la instrucción anuncia un bloque. Las líneas con cuatro espacios son las que se repiten. La primera línea alineada a la izquierda después de ese bloque se ejecuta una sola vez al terminar.
- **Lo que ya conoces.** `=` guarda un valor con nombre, `*` multiplica y `print()` muestra lo que va entre paréntesis. Las comillas marcan texto y las comas dentro de `print()` separan sus argumentos; no añaden comas a la salida.

![Lista de pedidos; luego Una cuenta por pedido; luego Un solo cierre.](../assets/mapa-05.svg)

### ¿Por qué?

La regla de la cuenta no cambia. Si la escribes una vez, puedes añadir pedidos sin añadir instrucciones.

### ¿Para qué?

Mostrar el total por pedido y confirmar que una lista vacía no produce cobros.

### ¿Cómo?

1. Guarda las tres cantidades en una lista. Usamos pedidos ya anotados, no datos escritos con `input()`.
2. Recorre la lista. Por cada valor, calcula el total y muéstralo dentro del bloque.
3. Pon el mensaje de cierre fuera del bloque. Antes de ejecutar, predice cuántos totales salen con `[3, 0, 5]` y con `[]`.

Guarda el archivo `pedidos.py` en tu editor. En la terminal, desde la carpeta donde lo guardaste, ejecuta `py pedidos.py` si usas Windows con el iniciador de Python, o `python3 pedidos.py` en Linux o macOS. Después del comando va un espacio y el nombre del archivo; no escribas el comando dentro del programa. Si no recuerdas cómo abrir la terminal, vuelve al [capítulo 01](01-ejecuta-tu-primer-programa.md).

~~~python
pedidos = [3, 0, 5]
for cantidad in pedidos:
    total = cantidad * 4
    print("Total:", total, "pesos")
print("Fin de la lista")
~~~

Salida esperada:

~~~text
Total: 12 pesos
Total: 0 pesos
Total: 20 pesos
Fin de la lista
~~~

Cambia la lista a `[]`: ahora debe aparecer solo `Fin de la lista`. Con `[0]` debe aparecer un total de cero y el cierre. Si el cierre aparece varias veces, quita sus espacios iniciales. Si sale `IndentationError`, comprueba que las dos líneas de la cuenta sí tengan cuatro espacios.

### ¿Cuándo usarlo?

Cuando debes aplicar la misma acción a cada elemento de una colección y quieres respetar el orden original.

### Práctica

Un taller preparó tres bolsas de 2, 5 y 1 kits. Cada kit necesita 3 etiquetas. Muestra cuántas etiquetas necesita cada bolsa y anuncia el fin del conteo. Después prueba una lista vacía: decide qué mensaje debe seguir apareciendo.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Verificación:** 5 casos ejecutados en Linux con Python 3.12.16.

Fuente: [tutorial oficial de Python](https://docs.python.org/3/tutorial/controlflow.html#for-statements).

[← Capítulo 04](04-toma-decisiones-con-if.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 06 →](06-divide-el-trabajo-en-funciones.md)
