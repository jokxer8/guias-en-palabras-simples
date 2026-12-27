# 06 · Busca y ordena con la biblioteca estándar

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-guarda-una-coleccion-con-vector.md)

Organizas un catálogo pequeño y quieres saber si ya hay una entrada llamada Luna antes de ordenar los títulos.

## Prepara el terreno

**Antes de comenzar:** Capítulo 05, vector y orden de inserción.

**Recupera sin mirar:** Distingue búsqueda y modificación de colección. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** <algorithm> declara find/sort; `begin/end` delimitan intervalo, end no es elemento; `!=` compara; `bool` vale true/false; `?:` escoge según condición; `const auto&` consulta sin copiar ni modificar.

## Antes de seguir

Sobre el vector del capítulo anterior harás dos trabajos distintos. `std::find` devuelve una posición si hay coincidencia; `end()` representa el punto después de la última y aquí sirve para decir que no encontró el texto. `std::sort` sí cambia el orden del vector. Predice primero si «Luna» existe y después cómo queda el catálogo.

## ¿Por qué?

La biblioteca ya ofrece herramientas de búsqueda y orden: puedes concentrarte en qué resultado esperas.

## ¿Para qué?

std::find busca una coincidencia exacta y std::sort reordena la colección.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

begin marca el comienzo. end marca el punto después del último elemento: si find devuelve end, no hubo coincidencia. sort modifica el vector en el sitio.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Ejemplo: Sol | Luna | Atlas; find: Luna está · sort: reordena; Atlas · Luna · Sol.](../assets/06-recorrido.svg)

</details>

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

## Modificación guiada

Busca «luna» en vez de «Luna». Repite con el vector vacío.

<details>
<summary>Comprueba tu resultado</summary>

La comparación del ejemplo distingue mayúsculas. La búsqueda con «luna» falla y el orden sigue Atlas, Luna, Sol. Vacío: solo «No encontrado».

</details>

## Un paso más

Para conservar el orden original, ordena una copia. Este ejemplo usa palabras sin tildes y no aplica reglas de orden alfabético del español.

**Fuente de consulta:** [Microsoft Learn: algoritmos de C++](https://learn.microsoft.com/es-es/cpp/standard-library/algorithm-functions).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Busca "Mar" y "mar" en {"Mar","Sol"}.

**Entregable, restricciones y aceptación:** entrega ambos estados. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Ordena {"Zeta","Alfa","Beta"} y un vector vacío.

**Entregable, restricciones y aceptación:** entrega orden final y número de elementos. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Busca "B" en {"C","B","A","B"}, ordena copia y conserva original.

**Entregable, restricciones y aceptación:** entrega ambos órdenes y estado buscado. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una búsqueda muestra fallo inesperado, contrasta texto exacto y rango antes de ordenar. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Busca «Luz» y «luz» en [«Luz»,«Mar»].
- En 7 días: Ordena [«B»,«C»,«A»] y lista vacía; comprueba longitud.
- En 30 días: Busca «N» en [«N»,«A»,«N»], ordena copia y comprueba el original y duplicado.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 07](07-modela-una-ficha-con-struct-y-class.md) después de intentar las prácticas.
