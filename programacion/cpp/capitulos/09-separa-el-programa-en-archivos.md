# 09 · Separa el programa en archivos y comprueba que compila

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-cuida-la-duracion-de-tus-objetos-con-raii.md)

## Prepara el terreno

**Antes de comenzar:** Capítulos 04,05 y 08; tres archivos independientes.

**Recupera sin mirar:** Distingue firma, implementación, llamada. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** #ifndef/#define/#endif protege declaración repetida; std::`size_t` es tipo tamaño de <cstddef>; const std::vector<...>& consulta por referencia sin cambiar; encabezado se incluye y ambos .cpp se compilan/enlazan.

## Antes de seguir

El encabezado `.hpp` comunica cómo llamar a una función, la implementación `.cpp` dice qué hace y `main.cpp` la utiliza. Es como anunciar primero «recibo una lista y devuelvo un conteo», antes de ver la cuenta. Sigue esa promesa en los tres archivos e identifica cuál cambiarías si cambian los títulos de ejemplo, no la forma de contarlos.

## ¿Por qué?

Es fácil entender un programa pequeño en un archivo. Cuando crece, cuesta encontrar dónde se calcula cada resultado.

## ¿Para qué?

Para distinguir el contrato de una función, cómo se implementa y quién la usa.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

`catalogo.hpp` declara la función; `catalogo.cpp` la implementa; `main.cpp` la llama. La lista se pasa por referencia constante: no se copia ni se puede modificar desde la función.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![catalogo.hpp: qué ofrece → catalogo.cpp: cómo cuenta → main.cpp: quién lo usa → G++: compila y enlaza](../assets/09-recorrido.svg)

</details>

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos.

**[catalogo.hpp](../ejemplos/09/catalogo.hpp)**

```cpp
#ifndef CATALOGO_HPP
#define CATALOGO_HPP
#include <cstddef>
#include <string>
#include <vector>
std::size_t contar(const std::vector<std::string>& titulos);
#endif
```

**[catalogo.cpp](../ejemplos/09/catalogo.cpp)**

```cpp
#include "catalogo.hpp"
std::size_t contar(const std::vector<std::string>& titulos) {
    return titulos.size();
}
```

**[main.cpp](../ejemplos/09/main.cpp)**

```cpp
#include <iostream>
#include "catalogo.hpp"
int main() {
    const std::vector<std::string> lecturas{"El Caribe", "Aprender C++"};
    std::cout << "Lecturas: " << contar(lecturas) << '\n';
}
```

Ejecuta:

```bash
g++ -std=c++17 -Wall -Wextra -Wpedantic main.cpp catalogo.cpp -o ejemplo && ./ejemplo
```

<details>
<summary>Resultado del ejemplo guiado</summary>

Resultado esperado:

```text
Lecturas: 2
```

</details>

## ¿Cuándo usarlo?

Cuando una regla se hace reutilizable o quieres cambiarla sin tocar el programa principal.

## Modificación guiada

Cambia `lecturas{...}` por `lecturas{}`. Compila de nuevo sin cambiar la función.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba tu resultado:** Debes ver `Lecturas: 0`. Si omites `catalogo.cpp` del comando, el compilador puede leer la declaración, pero el enlace no encontrará la función.

</details>

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Usa conteo del ejemplo con tres títulos "Sol","Norte","Mar" y con vector vacío.

**Entregable, restricciones y aceptación:** entrega fuentes y resultados. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Añade función que compruebe si la lista está vacía via bool, con firma en encabezado y cuerpo en implementación.

**Entregable, restricciones y aceptación:** prueba 1 y 0 elementos. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Crea función de conteo con nombre distinto y dos llamadas desde main con colecciones de dos y cuatro títulos ficticios.

**Entregable, restricciones y aceptación:** conserva los archivos del ejercicio anterior y registra una compilación incompleta y su reparación. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Ante símbolo no encontrado, contrasta firma y comando sin modificar varios sitios a la vez. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Usa función conteo con cuatro títulos y vacío, conserva los dos .cpp.
- En 7 días: Crea bool vacia para lista de 2 y 0 elementos, con declaración y cuerpo separados.
- En 30 días: Usa nombre cuentaLecturas y vector [«A»] y [«A»,«B»]; documenta orden que falla por omitir implementación y corrección.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 10](10-lee-archivos-y-trata-errores.md) después de intentar las prácticas.
