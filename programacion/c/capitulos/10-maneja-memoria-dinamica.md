# 10 · Maneja memoria dinámica sin perderla

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-agrupa-datos-y-separa-archivos.md) · [Siguiente →](11-lee-y-escribe-archivos-y-comprueba-errores.md)

## Antes de seguir

`malloc` pide al sistema memoria durante la ejecución. Primero decides cuántos enteros necesitas; después multiplicas por el tamaño de uno. `free` devuelve el espacio al terminar. Con tres datos, dibuja tres casillas y escribe quién conserva su dirección; si `malloc` devuelve `NULL`, no hay ninguna casilla que rellenar.

## ¿Por qué?

Si la cantidad de registros se conoce al ejecutar el programa, un arreglo de tamaño fijo puede quedar corto o desperdiciar espacio.

## ¿Para qué?

Para reservar justo lo que necesitas y liberarlo cuando termina su uso.

## ¿Cómo?

La práctica acepta entre 1 y 100 registros para mantener un límite simple. `malloc` devuelve `NULL` si no logra reservar. Inicializa cada dato antes de leerlo y no vuelvas a usar el puntero después de `free`. `sizeof *cantidades` mantiene el tamaño ligado al tipo.

![Valida la cantidad → Reserva y comprueba → Inicializa y usa → Libera una sola vez](../assets/10-recorrido.svg)

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos.

**[main.c](../ejemplos/10/main.c)**

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t n = 3;
    if (n < 1 || n > 100) {
        fputs("Cantidad fuera de rango\n", stderr);
        return EXIT_FAILURE;
    }
    int *cantidades = malloc(n * sizeof *cantidades);
    if (cantidades == NULL) {
        fputs("No se pudo reservar memoria\n", stderr);
        return EXIT_FAILURE;
    }
    for (size_t i = 0; i < n; ++i) {
        cantidades[i] = (int)(i + 1) * 10;
    }
    printf("Última cantidad: %d\n", cantidades[n - 1]);
    free(cantidades);
    return EXIT_SUCCESS;
}
```

Ejecuta:

```bash
gcc -std=c17 -Wall -Wextra -Wpedantic main.c -o ejemplo && ./ejemplo
```

Resultado esperado:

```text
Última cantidad: 30
```

## ¿Cuándo usarlo?

Cuando una cantidad válida se conoce al ejecutar. Si el tamaño es pequeño y fijo, un arreglo ordinario suele ser más sencillo.

## Ponlo en práctica

Prueba primero con `n = 1` y después con `n = 0`. Observa que en el segundo caso ni siquiera se intenta reservar memoria.

**Comprueba tu resultado:** Con 1 aparece `Última cantidad: 10`. Con 0 aparece `Cantidad fuera de rango` y el programa termina con estado distinto de cero.

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).
