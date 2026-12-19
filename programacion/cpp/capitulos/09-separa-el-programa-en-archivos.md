# 09 · Separa el programa en archivos y comprueba que compila

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-cuida-la-duracion-de-tus-objetos-con-raii.md) · [Siguiente →](10-lee-archivos-y-trata-errores.md)

## Antes de seguir

El encabezado `.hpp` comunica cómo llamar a una función, la implementación `.cpp` dice qué hace y `main.cpp` la utiliza. Es como anunciar primero «recibo una lista y devuelvo un conteo», antes de ver la cuenta. Sigue esa promesa en los tres archivos e identifica cuál cambiarías si cambian los títulos de ejemplo, no la forma de contarlos.

## ¿Por qué?

Es fácil entender un programa pequeño en un archivo. Cuando crece, cuesta encontrar dónde se calcula cada resultado.

## ¿Para qué?

Para distinguir el contrato de una función, cómo se implementa y quién la usa.

## ¿Cómo?

`catalogo.hpp` declara la función; `catalogo.cpp` la implementa; `main.cpp` la llama. La lista se pasa por referencia constante: no se copia ni se puede modificar desde la función.

![catalogo.hpp: qué ofrece → catalogo.cpp: cómo cuenta → main.cpp: quién lo usa → G++: compila y enlaza](../assets/09-recorrido.svg)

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

Resultado esperado:

```text
Lecturas: 2
```

## ¿Cuándo usarlo?

Cuando una regla se hace reutilizable o quieres cambiarla sin tocar el programa principal.

## Ponlo en práctica

Cambia `lecturas{...}` por `lecturas{}`. Compila de nuevo sin cambiar la función.

**Comprueba tu resultado:** Debes ver `Lecturas: 0`. Si omites `catalogo.cpp` del comando, el compilador puede leer la declaración, pero el enlace no encontrará la función.

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).
