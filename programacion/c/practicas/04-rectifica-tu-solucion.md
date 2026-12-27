# 04 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/04-repite-tareas-y-revisa-sus-limites.md) · [Pistas](04-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Usa printf("Asiento %d\n",i) dentro del for y puts("Fin") fuera. Tres líneas o ninguna, luego Fin.

**Si tu intento falla:** Si el índice empieza en cero, la salida numerada no corresponde a asientos; inicia en 1 y no incluyas el aviso final dentro del for.

## Intermedia

Con 2 ninguna especial; con 5 tres especiales (3,4,5). Usa 3 <= i si prefieres comparar de izquierda a derecha.

**Si tu intento falla:** Marca especial con i>=3 dentro del recorrido; no compares el número total de cajas, que clasificaría todas igual.

## Difícil

`int total=0; for(int i=1;i<=n;++i) total=total+2; printf("%d\n",total);` 0,2,8; impresión después del bucle.

**Si tu intento falla:** Total inicializado dentro del bucle vuelve a 0 cada vuelta: muévelo fuera y prueba cuatro jornadas para detectar que 8 no se reduce a 2.

**Un intento nuevo sin consultar:** Numera 4 mesas de 1 a 4 y repite con 0; conserva el aviso final. Conserva tu predicción y registra qué ocurrió.

~~~c
#include <stdio.h>
int main(void) {
    int jornadas = 4;
    int total = 0;
    for (int i = 1; i <= jornadas; ++i) {
        total = total + 2;
    }
    printf("%d\n", total);
    return 0;
}
~~~
Edita jornadas a 0 y 1 en dos ejecuciones. Espera 0,2,8 para 0,1,4. La variable total se inicializa una vez; el printf queda fuera para no generar una línea por cada jornada.
