# 03 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/03-toma-decisiones-con-if-y-else.md) · [Pistas](03-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

`if (temperatura <= 18) puts("Aviso"); else puts("Normal");` Aviso, aviso, normal.

**Si tu intento falla:** El operador < excluye 18 por error; el aviso requiere <=, así que 18 y 17 entran en la misma rama.

## Intermedia

`if (ocupadas < 12) puts("Hay espacio"); else puts("Sin espacio");` Sí, no, no.

**Si tu intento falla:** No uses <= para decidir si cabe más: 12 ya llena la caja; prueba 12 antes de aceptar.

## Difícil

`if (40 < compra) puts("Descuento"); else puts("Sin descuento");` Solo 41 recibe descuento; la tabla confirma frontera.

**Si tu intento falla:** Con >= 40 el descuento aparecería en 40 indebidamente; compara con > y repite 39,40,41.

**Un intento nuevo sin consultar:** Decide si 9, 10 y 11 cumplen un mínimo 10. Conserva tu predicción y registra qué ocurrió.

~~~c
#include <stdio.h>
int main(void) {
    int compra = 39;
    if (compra > 40) puts("Descuento");
    else puts("Sin descuento");
    return 0;
}
~~~
Recompila con 40 y 41 conservando la condición. Salidas Sin descuento, Sin descuento, Descuento. En una reposición que se activa al llegar a un mínimo se usaría >=; este anuncio dice superar y no incluye 40.
