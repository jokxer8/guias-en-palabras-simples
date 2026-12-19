# 05 · Guarda una colección con std::vector

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-divide-tareas-en-funciones-y-usa-referencias.md) · [Siguiente](06-busca-y-ordena-con-la-biblioteca-estandar.md)

Un club necesita guardar los minutos de lectura de hoy. Al cierre no sabe cuántas personas entregarán su dato.

## Antes de seguir

`std::vector<int>` es una colección de enteros que puede crecer. `push_back` agrega al final; `size()` cuenta los elementos. En `for (int valor : minutos)`, `valor` toma un dato de la colección cada vez. Predice el orden del recorrido y escribe la suma parcial después de cada vuelta.

## ¿Por qué?

Un número fijo de variables no se adapta bien a una colección que crece.

## ¿Para qué?

std::vector guarda elementos ordenados del mismo tipo y puede ampliarse con push_back.

## ¿Cómo?

Crea un vector de enteros, añade datos y recorre los valores con for de rango. El orden del recorrido es el orden de inserción.

![Ejemplo: 10 | 25; push_back(15); 3 registros · 50 min.](../assets/05-recorrido.svg)

Guarda el ejemplo como `main.cpp`, compílalo con `g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o ejemplo` y ejecuta `./ejemplo` en Bash.

```cpp
#include <iostream>
#include <vector>

int main() {
    std::vector<int> minutos{10, 25};
    minutos.push_back(15);

    int total = 0;
    for (int valor : minutos) {
        total += valor;
    }
    std::cout << minutos.size() << " registros; " << total << " minutos\n";
}
```

## ¿Cuándo usarlo?

Úsalo para catálogos, sesiones y registros que pueden crecer mientras corre el programa.

## Práctica: comprueba qué cambió

Añade otros 5 minutos; luego prueba un vector vacío sin llamadas a push_back.

<details>
<summary>Comprueba tu resultado</summary>

El ejemplo da 3 registros y 50 minutos. Con 5 añadido, 4 y 55. Vacío, 0 y 0.

</details>

## Un paso más

Crecer puede mover el almacenamiento del vector: no conserves una referencia a un elemento si después vas a agregar datos sin verificar su validez.

**Fuente de consulta:** [Microsoft Learn: std::vector](https://learn.microsoft.com/es-es/cpp/standard-library/vector-class).
