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
