# 03 · Toma decisiones con if y else

[Anterior](02-guarda-numeros-y-muestra-un-total.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](04-repite-tareas-y-revisa-sus-limites.md)

El inventario necesita avisar al llegar a tres unidades, no solo después de bajar a dos.

## Antes de seguir

`if` pregunta si la condición es verdadera. `else` ofrece el otro camino sin volver a comparar. Las llaves `{ }` delimitan cada bloque. Antes de compilar, predice qué mensaje darán dos, tres y cuatro unidades; decir por qué tres activa el aviso demuestra que entendiste `<=`.

## ¿Por qué?

Una condición deja escrita la regla exacta y evita decidir a mano cada vez.

## ¿Para qué?

Sirve para mostrar un aviso solo si se cumple una regla de existencias.

## ¿Cómo?

`if` abre el bloque que se ejecuta si la comparación es verdadera; `else` cubre los demás casos. `<=` significa «menor o igual», de modo que incluye exactamente tres.

![Recorrido de ejemplo: 3 unidades; 3 ≤ 3: verdadero; Reponer.](../assets/03-recorrido.svg)

Guárdalo como `main.c`. En la misma carpeta, compila con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo`.

```c
#include <stdio.h>

int main(void) {
    const int unidades = 3;
    const int minimo = 3;

    if (unidades <= minimo) {
        puts("Reponer");
    } else {
        puts("Existencias suficientes");
    }
    return 0;
}
```

## ¿Cuándo usarlo?

Úsalo para elegir entre dos caminos a partir de un dato. Aquí probamos valores escritos en el código; la lectura de texto llega más adelante.

## Pruébalo tú

Cambia `unidades` a 2, 3 y 4. Compila de nuevo antes de cada prueba.

**Comprueba:** Con 2 o 3 imprime `Reponer`; con 4 imprime `Existencias suficientes`.

## Un paso más

Si cambias `<=` por `<`, el 3 cae en el otro camino. Probar el límite detecta esa diferencia.

**Para consultar:** [Borrador público del estándar C, §6.8.4](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)
