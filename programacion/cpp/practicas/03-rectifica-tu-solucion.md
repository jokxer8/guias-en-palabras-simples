# 03 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/03-toma-decisiones-y-repite-operaciones.md) · [Pistas](03-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Alta solo para 25 y 26; 24 no. Cout una línea por caso.

**Si tu intento falla:** Si usas > 25, excluyes el propio umbral; 25 debe clasificarse alta.

## Intermedia

Cero no imprime sesiones; cinco producen 5,10 cortas; 15,20,25 largas. El límite se incluye.

**Si tu intento falla:** Usa 5*i, no i; cinco sesiones dan duraciones 5 a 25 y desde 15 son largas.

## Difícil

0,2,8; solo 8 alcanza 6. Evita imprimir cuatro totales en el caso de 4.

**Si tu intento falla:** Acumular fuera pero imprimir dentro produce múltiples informes; prueba n=4 y verifica solo 8 al final.

**Un intento nuevo sin consultar:** Marca temperaturas 19,20,21 con umbral 20 incluido. Conserva tu predicción y registra qué ocurrió.

~~~cpp
#include <iostream>
int main() {
    int sesiones=4, total=0;
    for(int i=1;i<=sesiones;++i) {
        total=total+2;
    }
    std::cout << total << '\n';
    if(total>=6) std::cout << "Alcanza\n";
    else std::cout << "No alcanza\n";
}
~~~
Prueba 0,1,4 sesiones cambiando solo sesiones. Resultados 0,2,8; solo 8 alcanza. No muestres dentro del bucle porque el enunciado exige decisión final.
