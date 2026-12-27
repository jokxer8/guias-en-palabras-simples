# 06 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/06-busca-y-ordena-con-la-biblioteca-estandar.md) · [Pistas](06-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Mar encontrado, mar no. No convierte mayúsculas automáticamente.

**Si tu intento falla:** find devuelve end si no existe; distingue mayúsculas y no desreferencies end.

## Intermedia

Alfa,Beta,Zeta; vacío permanece vacío. Ningún elemento se pierde.

**Si tu intento falla:** Ordenar no añade ni elimina: conserva cantidad 3 y lista vacía 0.

## Difícil

Encontrado; original C,B,A,B; copia A,B,B,C. find comprueba presencia, no cantidad.

**Si tu intento falla:** Sort sobre original viola la práctica; copia antes y comprueba que los dos B siguen presentes.

**Un intento nuevo sin consultar:** Busca «Luz» y «luz» en [«Luz»,«Mar»]. Conserva tu predicción y registra qué ocurrió.

~~~cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>
int main() {
    std::vector<std::string> original{"C","B","A","B"};
    auto encontrado = std::find(original.begin(),original.end(),"B");
    if (encontrado != original.end()) std::cout << "Encontrado\n";
    auto copia = original;
    std::sort(copia.begin(),copia.end());
    for (const auto& v : copia) std::cout << v << ' ';
    std::cout << '\n';
    for (const auto& v : original) std::cout << v << ' ';
    std::cout << '\n';
}
~~~
Encontrado; orden A B B C y original C B A B. Buscar no elimina duplicados ni cambia el vector. Si pierdes el segundo B, comprueba si otro paso convirtió datos a conjunto.
