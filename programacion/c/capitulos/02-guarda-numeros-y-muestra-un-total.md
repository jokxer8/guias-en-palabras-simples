# 02 · Guarda números y muestra un total en C

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-compila-y-ejecuta-tu-primer-programa.md)

**Al terminar:** Usar `int` para números enteros, multiplicar y mostrar resultados con `printf`.

![4 cajas → 4 × 6 → 24 unidades](../assets/02-recorrido.svg)

## Antes de empezar

Si tienes 4 cajas de 6 unidades, esperas contar 24 sin hacer el inventario a mano. En `inventario.c` guardarás cada cantidad en una **variable**, un nombre con un valor que puedes cambiar. `int` indica que ese valor es un número entero, `*` hace la multiplicación y `printf` muestra una frase con el resultado. En `printf`, `%d` deja el espacio donde aparecerá el número. La cuenta va en el archivo; `gcc` va en la terminal.

Una declaración da tipo y nombre: `int cajas = 4;` introduce la variable `cajas` y con `=` le pone el valor inicial 4. Luego `int total = cajas * unidades_por_caja;` guarda la multiplicación, no la frase que mostrarás. Como `puts` en el capítulo 01, `printf` escribe en la terminal, pero además rellena `%d` con un entero; `\n` pasa a la línea siguiente. Predice el número y la línea exacta antes de abrir el bloque.

## ¿Por qué?
Un mensaje fijo no cambia con tus datos. Guardar cantidades con nombres permite volver a calcular sin reescribir toda la instrucción.

## ¿Para qué?
Usar `int` para números enteros, multiplicar y mostrar resultados con `printf`.

## ¿Cómo?
Guarda `inventario.c` en la carpeta de práctica. Una variable es un dato con nombre. El ejemplo usa valores pequeños y no lee datos del teclado; eso vendrá después.

Archivo: `inventario.c`.

```c
#include <stdio.h>

int main(void)
{
    int cajas = 4;
    int unidades_por_caja = 6;
    int total = cajas * unidades_por_caja;

    printf("Total: %d unidades\n", total);
    return 0;
}
```

```bash
gcc -std=c17 -Wall -Wextra -pedantic inventario.c -o inventario && ./inventario
```

**Comprueba el resultado.** La terminal muestra `Total: 24 unidades`. `%d` se reemplaza por el entero `total`; `\n` termina la línea.

## ¿Cuándo usarlo?
Cuando las entradas son cantidades enteras pequeñas, por ejemplo cajas y unidades por caja.

## Ponlo en práctica
Prueba con 7 cajas de 6 unidades y luego con 0 cajas. Anota el total antes de ejecutar.

<details>
<summary>Comprueba tu respuesta</summary>

Debe salir 42 y luego 0. Si no ves el cambio, guarda y vuelve a compilar. Si usaste otro formato, vuelve a `%d` para este `int`.

</details>

Siguiente capítulo: [Toma decisiones con if y else](03-toma-decisiones-con-if-y-else.md).
