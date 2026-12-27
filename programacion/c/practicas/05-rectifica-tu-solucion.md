# 05 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/05-divide-el-programa-en-funciones.md) · [Pistas](05-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

int doble(int n){return n*2;} y printf para 3 y 0: 6,0.

**Si tu intento falla:** Si doble imprime en vez de devolver, no puedes combinar su resultado; conserva return para que main pueda mostrar 6 y 0.

## Intermedia

int alerta(int n){if(n<=2)return 1;else return 0;} devuelve 1,1,0.

**Si tu intento falla:** La igualdad 2 debe activar alerta; usa return en ambos caminos, no solo en el if.

## Difícil

int total(int n,int capacidad){return n*capacidad;} 8+15=23; con primer lote cero, 15. No imprimas dentro de total.

**Si tu intento falla:** Si total devuelve una constante, el lote cero descubre el problema; suma los retornos y conserva 23 para los lotes iniciales.

**Un intento nuevo sin consultar:** Escribe una función triple y prueba 5 y 0. Conserva tu predicción y registra qué ocurrió.

~~~c
#include <stdio.h>
int total(int cajas, int capacidad) {
    return cajas*capacidad;
}
int main(void) {
    int loteA = total(2,4);
    int loteB = total(3,5);
    printf("%d\n", loteA+loteB);
    loteA = total(0,4);
    printf("%d\n", loteA+loteB);
    return 0;
}
~~~
23 y 15. La función solo calcula un lote y devuelve; main usa ambos resultados. Cambiar cajas sin cambiar capacidad demuestra que no se codificó una suma fija.
