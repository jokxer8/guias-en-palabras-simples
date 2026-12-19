# 06 · Busca y ordena con la biblioteca estándar

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-guarda-una-coleccion-con-vector.md) · [Siguiente →](07-modela-una-ficha-con-struct-y-class.md)

Organizas un catálogo pequeño y quieres saber si ya hay una entrada llamada Luna antes de ordenar los títulos.

## Antes de seguir

Sobre el vector del capítulo anterior harás dos trabajos distintos. `std::find` devuelve una posición si hay coincidencia; `end()` representa el punto después de la última y aquí sirve para decir que no encontró el texto. `std::sort` sí cambia el orden del vector. Predice primero si «Luna» existe y después cómo queda el catálogo.

## ¿Por qué?

La biblioteca ya ofrece herramientas de búsqueda y orden: puedes concentrarte en qué resultado esperas.

## ¿Para qué?

std::find busca una coincidencia exacta y std::sort reordena la colección.

## ¿Cómo?

begin marca el comienzo. end marca el punto después del último elemento: si find devuelve end, no hubo coincidencia. sort modifica el vector en el sitio.

![Ejemplo: Sol | Luna | Atlas; find: Luna está · sort: reordena; Atlas · Luna · Sol.](../assets/06-recorrido.svg)

Guarda el ejemplo como `main.cpp`, compílalo con `g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o ejemplo` y ejecuta `./ejemplo` en Bash.

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> titulos{"Sol", "Luna", "Atlas"};
    const std::string objetivo = "Luna";
    const bool encontrado =
        std::find(titulos.begin(), titulos.end(), objetivo) != titulos.end();
    std::cout << (encontrado ? "Encontrado" : "No encontrado") << '\n';

    std::sort(titulos.begin(), titulos.end());
    for (const auto& titulo : titulos) {
        std::cout << titulo << '\n';
    }
}
```

## ¿Cuándo usarlo?

Usa find para comprobar presencia sin exigir orden previo. Usa sort cuando necesites presentar los elementos ordenados.

## Práctica: comprueba qué cambió

Busca «luna» en vez de «Luna». Repite con el vector vacío.

<details>
<summary>Comprueba tu resultado</summary>

La comparación del ejemplo distingue mayúsculas. La búsqueda con «luna» falla y el orden sigue Atlas, Luna, Sol. Vacío: solo «No encontrado».

</details>

## Un paso más

Para conservar el orden original, ordena una copia. Este ejemplo usa palabras sin tildes y no aplica reglas de orden alfabético del español.

**Fuente de consulta:** [Microsoft Learn: algoritmos de C++](https://learn.microsoft.com/es-es/cpp/standard-library/algorithm-functions).
