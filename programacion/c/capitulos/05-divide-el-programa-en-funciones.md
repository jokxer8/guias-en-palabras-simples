# 05 · Divide el programa en funciones

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-repite-tareas-y-revisa-sus-limites.md) · [Siguiente](06-guarda-datos-con-arreglos-y-cadenas.md)

Un inventario necesita calcular cuántas unidades hay dentro de varias cajas.

## Antes de seguir

`total_unidades` es una **función**, una tarea con nombre. Sus parámetros son los nombres locales que reciben los datos de la llamada. `return` entrega el resultado al lugar que llamó; no lo imprime. Predice qué número recibe el `printf` que rodea `total_unidades(3, 6)`.

## ¿Por qué?

Si el cálculo queda mezclado con la impresión, es más difícil probarlo solo.

## ¿Para qué?

Una función puede recibir la cantidad de cajas y las unidades por caja y devolver el total.

## ¿Cómo?

La función se define antes de main para que C conozca su nombre y sus tipos al llamarla. return devuelve el entero y main decide cómo mostrarlo.

![Ejemplo: 3 cajas · 6 por caja; total_unidades(3, 6); 18 unidades.](../assets/05-recorrido.svg)

Guarda el ejemplo como `main.c`, compílalo con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo` en Bash.

```c
#include <stdio.h>

int total_unidades(int cajas, int unidades_por_caja) {
    return cajas * unidades_por_caja;
}

int main(void) {
    printf("%d\n", total_unidades(3, 6));
    printf("%d\n", total_unidades(0, 6));
    return 0;
}
```

## ¿Cuándo usarlo?

Úsala para darle nombre a una regla y reutilizarla. Mantén pequeñas las cantidades de este ejemplo: no se comprueba desbordamiento.

## Práctica: comprueba qué cambió

Cambia la primera llamada a total_unidades(4, 7) y recompila.

<details>
<summary>Comprueba tu resultado</summary>

La primera línea cambia de 18 a 28; la segunda sigue en 0.

</details>

## Un paso más

Si cambias cómo se imprime el total, la multiplicación no necesita cambiar.

**Fuente de consulta:** [WG14: funciones, §6.9.1](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).
