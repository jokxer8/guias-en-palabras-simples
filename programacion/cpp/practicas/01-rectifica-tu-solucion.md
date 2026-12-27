# 01 · Rectifica tus prácticas independientes

[Capítulo](../capitulos/01-compila-y-ejecuta-tu-primer-programa.md) · [Pistas](01-pistas.md)

Compara tu entrega solo después de intentar el problema. No copies: identifica el primer punto de diferencia, corrige y repite cada caso. Las propuestas son referencias de revisión, no ejecuciones certificadas.

## Fácil

Dentro de main coloca std::cout << "Abierto" << '\n';. Compila; ambas salidas contienen una línea Abierto.

**Si tu intento falla:** Si falta #include <iostream>, cout no está declarado: no ejecutes el binario anterior tras fallo de compilación.

## Intermedia

`std::cout << "Hoy\nLectura\n";` Dos líneas exactas, no texto pegado.

**Si tu intento falla:** La secuencia y los saltos controlan las líneas: no concatenes HoyLectura sin separación.

## Difícil

Ejecuta ./a y ./b; cada uno conserva su versión compilada hasta recompilar. No es necesario borrar nada.

**Si tu intento falla:** Guardar A.cpp no cambia ./a; compila a otro binario y registra cuál ejecutaste.

**Un intento nuevo sin consultar:** Crea un aviso «Lectura iniciada» y ejecútalo dos veces. Conserva tu predicción y registra qué ocurrió.

En A.cpp usa:
~~~cpp
#include <iostream>
int main() {
    std::cout << "Antes" << '\n';
}
~~~
En B.cpp usa "Después" en lugar de Antes. Compila con `g++ -std=c++17 -Wall A.cpp -o a` y análogo para B.cpp, salida b. Edita A.cpp a "Editado" sin recompilar: a sigue mostrando Antes. Recompila y ejecuta a de nuevo; ahora muestra Editado. Nunca tomes el binario viejo como resultado de la compilación fallida.
