#ifndef PRODUCTO_H
#define PRODUCTO_H
typedef struct {
    char nombre[40];
    int cantidad;
} Producto;
void mostrar(const Producto *producto);
#endif
