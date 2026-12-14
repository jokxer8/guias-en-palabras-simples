# 09 · Agrupa datos con estructuras y separa archivos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-entiende-direcciones-punteros-y-duracion.md) · Siguiente: capítulo 10 (pendiente en el Plan Maestro)

## ¿Por qué?

Si guardas nombre y cantidad en arreglos distintos, puedes cambiar uno y dejar el otro desfasado.

## ¿Para qué?

Para mantener juntos los datos de cada producto y reutilizar su definición en varios archivos.

## ¿Cómo?

Declara la estructura y la función en `producto.h`. Pon la implementación en `producto.c` y el ejemplo en `main.c`. Compila los dos `.c` juntos: el encabezado se incluye, no se agrega como tercer archivo a compilar.

![producto.h: contrato → producto.c: función → main.c: ejemplo → GCC: une los dos .c](../assets/09-recorrido.svg)

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos.

**[producto.h](../ejemplos/09/producto.h)**

```c
#ifndef PRODUCTO_H
#define PRODUCTO_H
typedef struct {
    char nombre[40];
    int cantidad;
} Producto;
void mostrar(const Producto *producto);
#endif
```

**[producto.c](../ejemplos/09/producto.c)**

```c
#include <stdio.h>
#include "producto.h"
void mostrar(const Producto *producto) {
    printf("%s: %d\n", producto->nombre, producto->cantidad);
}
```

**[main.c](../ejemplos/09/main.c)**

```c
#include "producto.h"
int main(void) {
    Producto ficha = {"Cuaderno", 3};
    mostrar(&ficha);
    return 0;
}
```

Ejecuta:

```bash
gcc -std=c17 -Wall -Wextra -Wpedantic main.c producto.c -o ejemplo && ./ejemplo
```

Resultado esperado:

```text
Cuaderno: 3
```

## ¿Cuándo usarlo?

Cuando varios valores describen algo y más de una parte del programa necesita el mismo tipo.

## Ponlo en práctica

Agrega una segunda ficha `{"Borrador", 0}`, llévala a `mostrar` y confirma que las cantidades no se mezclan.

**Comprueba tu resultado:** Aparecen `Cuaderno: 3` y `Borrador: 0`. Si omites `producto.c` en el comando, el enlace falla porque no encuentra la definición de `mostrar`.

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).
