# 04 · Repite tareas con bucles y revisa sus límites

[Anterior](03-toma-decisiones-con-if-y-else.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](05-divide-el-programa-en-funciones.md)

Un almacén imprime una etiqueta por caja. Para tres cajas necesita las etiquetas 1, 2 y 3, sin una cuarta.

## Antes de seguir

Lee `for` como «empieza aquí; sigue si esto se cumple; avanza al terminar». Igual que el `if` anterior, la condición decide qué bloque se ejecuta; la diferencia es que aquí se vuelve a preguntar. `++caja` suma uno. Dibuja la vuelta de la caja 3 y la comprobación que evita imprimir la 4.

## ¿Por qué?

Un bucle reúne el inicio, el límite y el avance; puedes comprobarlos por separado.

## ¿Para qué?

Sirve para recorrer una cantidad conocida sin duplicar instrucciones.

## ¿Cómo?

Lee `for` de izquierda a derecha: inicia `caja` en 1, repite mientras `caja <= cajas` y suma uno al acabar la vuelta. `Fin` está fuera del bloque, así que también aparece con cero cajas.

![Recorrido de ejemplo: 3 cajas; Etiqueta 1 → 2 → 3; Fin.](../assets/04-recorrido.svg)

Guárdalo como `main.c`. En la misma carpeta, compila con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo`.

```c
#include <stdio.h>

int main(void) {
    const int cajas = 3;
    for (int caja = 1; caja <= cajas; ++caja) {
        printf("Etiqueta %d\n", caja);
    }
    puts("Fin");
    return 0;
}
```

## ¿Cuándo usarlo?

Úsalo cuando conoces el número de repeticiones. Aquí `cajas` se mantiene pequeño y no negativo para concentrar la práctica en los límites.

## Pruébalo tú

Prueba `cajas` con 0, 1 y 3. Cuenta las líneas de etiquetas sin contar `Fin`.

**Comprueba:** Deben salir 0, 1 y 3 etiquetas respectivamente. `Fin` aparece una vez en todos los casos.

## Un paso más

Un código de etiqueta puede comenzar en 1. Los índices de arreglos, en cambio, empiezan en 0: no reutilices el mismo límite por costumbre.

**Para consultar:** [Borrador público del estándar C, §6.8.5](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)
