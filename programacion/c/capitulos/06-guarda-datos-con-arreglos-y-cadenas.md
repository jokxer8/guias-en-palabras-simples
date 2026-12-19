# 06 · Guarda varios datos con arreglos y cadenas

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-divide-el-programa-en-funciones.md) · [Siguiente →](07-lee-y-valida-texto-con-fgets.md)

Hay tres estantes con cantidades anotadas y quieres imprimir un total con su nombre de zona.

## Antes de seguir

`existencias[0]` es el primer dato, no el segundo. `total += existencias[i]` vuelve a guardar en `total` su valor anterior más el del estante actual. `sizeof` mide espacio en bytes, no cantidad de estantes; por eso la cuenta divide por lo que ocupa un elemento. Sigue la suma 0 → 4 → 11 → 11 antes de ejecutar.

## ¿Por qué?

Una variable por estante obliga a cambiar muchas líneas cuando crece el ejemplo.

## ¿Para qué?

Un arreglo guarda varios valores del mismo tipo. Una cadena en C es una secuencia de caracteres que termina en `\0`.

## ¿Cómo?

Recorre el arreglo con un índice desde 0 hasta n − 1. sizeof aplicado al arreglo en main mide sus bytes; divide por los bytes de un elemento. La cadena zona reserva también espacio para su terminador.

![Ejemplo: 4 | 7 | 0; Recorre índices 0, 1 y 2; Norte: 11.](../assets/06-recorrido.svg)

Guarda el ejemplo como `main.c`, compílalo con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo` en Bash.

```c
#include <stdio.h>

int main(void) {
    const int existencias[] = {4, 7, 0};
    const char zona[] = "Norte";
    const size_t n = sizeof existencias / sizeof existencias[0];
    int total = 0;
    for (size_t i = 0; i < n; ++i) {
        total += existencias[i];
    }
    printf("%s: %d\n", zona, total);
    return 0;
}
```

## ¿Cuándo usarlo?

Usa un arreglo si conoces la cantidad de elementos y todos comparten tipo. Usa una cadena cuando necesites texto.

## Práctica: comprueba qué cambió

Añade 2 al arreglo y cambia la zona a Sur. Compila y ejecuta de nuevo.

<details>
<summary>Comprueba tu resultado</summary>

La salida pasa de «Norte: 11» a «Sur: 13», sin cambiar el bucle.

</details>

## Un paso más

La fórmula con sizeof funciona donde existencias es el arreglo real. No la copies a una función que recibe el arreglo como puntero.

**Fuente de consulta:** [WG14: arreglos y cadenas, §6.7.6.2 y §7.1.1](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).
