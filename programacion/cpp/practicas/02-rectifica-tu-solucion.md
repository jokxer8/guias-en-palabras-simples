# 02 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/02-guarda-texto-y-numeros.md) · [Pistas](02-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Resultado 36 y, con 0, 48. Muestra título, texto y resto con cout.

**Si tu intento falla:** La resta debe ser total-leídas, no inversa: 48-12=36.

## Intermedia

50 y 0 pendientes. Usa la misma fórmula para ambos casos, no dos textos fijos.

**Si tu intento falla:** Si editas solo el texto, no cambias la variable que calcula: conserva la fórmula con 40/90 y 90/90.

## Difícil

-2 revela entrada incoherente, 0 completa y 1 restante. No rechaza automáticamente; eso requiere condición del capítulo siguiente.

**Si tu intento falla:** Una resta negativa indica dato incoherente, todavía no un rechazo automático; 80/80=0 es dato válido.

**Un intento nuevo sin consultar:** Con título «Papel», total 30 y leídas 10 imprime restantes; prueba 0. Conserva tu predicción y registra qué ocurrió.

~~~cpp
#include <iostream>
int main() {
    int total=80, leidas=82;
    std::cout << total-leidas << '\n';
    leidas=80;
    std::cout << total-leidas << '\n';
    leidas=79;
    std::cout << total-leidas << '\n';
}
~~~
-2,0,1. El -2 indica una lectura incoherente; sin if no se rechaza aún. Cero significa libro completo y uno significa una página restante, no un error.
