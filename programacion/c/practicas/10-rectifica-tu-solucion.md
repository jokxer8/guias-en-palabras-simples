# 10 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/10-maneja-memoria-dinamica.md) · [Pistas](10-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

int *p=malloc(2*sizeof *p); comprueba p; p[0]=3;p[1]=7; suma 10; free(p). Maneja fallo con EXIT_FAILURE.

**Si tu intento falla:** Comprueba p antes de inicializar; la reserva no garantiza valores 3 y 7 en memoria: asígnalos explícitamente.

## Intermedia

Para 1 y 4 obtienes último 10 y 40 con la regla del ejemplo; 0,101 se rechazan sin malloc.

**Si tu intento falla:** Si validas n después de malloc, intentas reservar para 0 y 101 indebidamente; rechaza esos tamaños primero.

## Difícil

Resultados 2,12,10100; 0 rechazado. Conserva el único free posterior al uso, no afirmes probar fallo malloc si no lo provocaste.

**Si tu intento falla:** El valor depende de i+1, no i; prueba 1 para detectar 0 inicial incorrecto. Libera después de recorrer, nunca uses p tras free.

**Un intento nuevo sin consultar:** Reserva 2 enteros con valores 4 y 9, suma y libera. Conserva tu predicción y registra qué ocurrió.

~~~c
#include <stdio.h>
#include <stdlib.h>
int main(void) {
    int n = 3;
    if (n < 1 || n > 100) {
        puts("Tamano rechazado");
        return EXIT_FAILURE;
    }
    int *p = malloc((size_t)n * sizeof *p);
    if (p == NULL) return EXIT_FAILURE;
    int total = 0;
    for (int i = 0; i < n; ++i) {
        p[i] = 2*(i+1);
        total += p[i];
    }
    printf("%d\n", total);
    free(p);
    return EXIT_SUCCESS;
}
~~~
Edita n a 1,3,100,0; valores esperados 2,12,10100 y rechazo. La condición valida antes de reservar; malloc puede fallar por causas ajenas al caso normal, por eso revisamos NULL antes de uso. Free se ejecuta una vez después de usar el último elemento.
