# 06 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/06-guarda-datos-con-arreglos-y-cadenas.md) · [Pistas](06-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

int a[]={1,5,2}; size_t n=sizeof a/sizeof a[0]; suma inicia 0 y termina 8; muestra Este: 8.

**Si tu intento falla:** No accedas a índice 3 en tres elementos; calcula longitud antes de recorrer y comprueba 8.

## Intermedia

Da 2 y luego 0; usa el mismo número de elementos determinado por sizeof.

**Si tu intento falla:** Un contador sube una unidad, no el stock; los valores 4 y 7 cuentan como dos, no once.

## Difícil

Primera suma 6 con 3 elementos; segunda 10 con 4. No traslades la fórmula a un argumento puntero.

**Si tu intento falla:** sizeof funciona sobre el arreglo real local: si lo pasas como puntero, no calcula elementos; mantén longitud y bucle en el mismo ámbito.

**Un intento nuevo sin consultar:** Suma [2,4,0] y etiqueta «Oeste». Conserva tu predicción y registra qué ocurrió.

~~~c
#include <stdio.h>
int main(void) {
    int cantidades[] = {1,2,3};
    size_t n = sizeof cantidades / sizeof cantidades[0];
    int suma = 0;
    for (size_t i = 0; i < n; ++i) {
        suma = suma + cantidades[i];
        printf("Parcial: %d\n", suma);
    }
    return 0;
}
~~~
Parciales 1,3,6. Sustituye solo inicializador por {1,2,3,4}; añade parcial 10 sin cambiar n ni el bucle. sizeof del arreglo completo entre sizeof de un elemento produce su cantidad en este ámbito.
