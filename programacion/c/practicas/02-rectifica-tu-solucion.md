# 02 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/02-guarda-numeros-y-muestra-un-total.md) · [Pistas](02-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

`int paquetes=5, piezas=3; int total=paquetes*piezas; printf("%d\n",total);` Resultado 15; con paquetes=0, 0.

**Si tu intento falla:** 5*3 da 15, no 8: sumar factores no cuenta todas las piezas; cambia a 0 y espera 0.

## Intermedia

`int filas=4, sillas=8; printf("%d filas, %d sillas\n",filas,filas*sillas);` 4 filas y 32 sillas; con una, 1 y 8.

**Si tu intento falla:** Si los dos marcadores muestran valores intercambiados, revisa el orden de los argumentos de printf; prueba una fila para detectar total fijo.

## Difícil

La cuenta correcta da 30,18,0. Usa el mismo cálculo para cada caso y conserva capturas; no basta cambiar una frase literal.

**Si tu intento falla:** Si 20 aparece para 5*6, sustituye la constante o suma por el producto; 2*9=18 impide una solución memorizada.

**Un intento nuevo sin consultar:** Calcula 6 cajas de 4 unidades y prueba 0 cajas. Conserva tu predicción y registra qué ocurrió.

~~~c
#include <stdio.h>
int main(void) {
    int paquetes = 5, piezas = 6;
    printf("%d\n", paquetes*piezas);
    paquetes = 2;
    piezas = 9;
    printf("%d\n", paquetes*piezas);
    paquetes = 0;
    printf("%d\n", paquetes*piezas);
    return 0;
}
~~~
Salidas 30,18,0. Repetimos aquí la misma expresión para conservar el alcance del capítulo (todavía no se exigen funciones ni bucles). Si corriges el texto fijo pero los otros casos fallan, revisa factores y operador.
