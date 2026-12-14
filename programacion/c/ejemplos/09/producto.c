#include <stdio.h>
#include "producto.h"
void mostrar(const Producto *producto) {
    printf("%s: %d\n", producto->nombre, producto->cantidad);
}
