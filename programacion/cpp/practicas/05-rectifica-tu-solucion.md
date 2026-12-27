# 05 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/05-guarda-una-coleccion-con-vector.md) · [Pistas](05-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

{3,4,7} tamaño 3, suma 14; vacío 0 y 0.

**Si tu intento falla:** size() cuenta casillas, no suma: para [3,4,7] devuelve 3, no 14.

## Intermedia

2 inicialmente y 3 después. No sumes duraciones.

**Si tu intento falla:** No sumes minutos; >=10 incluye los dos diez tras añadir; cuenta 2 y 3.

## Difícil

Totales 5,6,0; tamaños 2,3,0. La copia por valor es válida para este tamaño; referencia constante se amplía después.

**Si tu intento falla:** Una función no debe depender del tamaño anterior; recorre cada vector nuevo, el vacío devuelve conteo y total cero.

**Un intento nuevo sin consultar:** Añade 2 a [4,0] y muestra tamaño y suma; compara vacío. Conserva tu predicción y registra qué ocurrió.

~~~cpp
#include <iostream>
#include <vector>
int total(std::vector<int> datos) {
    int suma=0;
    for (int v : datos) suma += v;
    return suma;
}
int main() {
    std::vector<int> a{2,3}, b{5,0,1}, c{};
    std::cout << a.size() << ' ' << total(a) << '\n';
    std::cout << b.size() << ' ' << total(b) << '\n';
    std::cout << c.size() << ' ' << total(c) << '\n';
}
~~~
2 5; 3 6; 0 0. Cada llamada calcula desde su colección y suma comienza en cero para no arrastrar resultados.
