# 04 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/04-divide-tareas-en-funciones-y-usa-referencias.md) · [Pistas](04-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

int triple(int n){return n*3;} devuelve 12 y 0.

**Si tu intento falla:** No imprimas dentro de triple si el llamador necesita su valor; retorna 12 o 0.

## Intermedia

total += cantidad dentro de función; desde 7 da 9 con 2 y 7 con 0 en pruebas separadas.

**Si tu intento falla:** Si olvidas &, solo aumenta copia de total; verifica contador real después de la llamada.

## Difícil

Copia mantiene original 5; referencia deja 8. Explica por qué elige una u otra.

**Si tu intento falla:** Usa dos variables inicialmente 5, no una misma modificada en orden; compara tras cada función y explica el alcance.

**Un intento nuevo sin consultar:** Define una función cuádruple y prueba 2 y 0. Conserva tu predicción y registra qué ocurrió.

~~~cpp
#include <iostream>
void copia(int n) { n += 3; std::cout << n << '\n'; }
void cambia(int& n) { n += 3; }
int main() {
    int a=5,b=5;
    copia(a);
    cambia(b);
    std::cout << a << ' ' << b << '\n';
}
~~~
8 dentro de copia; a=5 y b=8 después. Pasa por referencia cuando quieres cambiar estado de llamador, por valor cuando solo necesitas una copia.
