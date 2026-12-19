# 03 · Toma decisiones y repite operaciones

[Anterior](02-guarda-texto-y-numeros.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](04-divide-tareas-en-funciones-y-usa-referencias.md)

Un club quiere marcar como larga cada sesión de lectura que dura 20 minutos o más.

## Antes de seguir

`for` repite el recorrido; `if` elige un mensaje en cada vuelta. `*` multiplica y `>=` significa «mayor o igual». Si la segunda vuelta da 20 minutos, predice si se imprimirá «larga» o «corta». Después comprueba que la primera y la tercera usan la misma regla, no tres reglas diferentes.

## ¿Por qué?

El bucle repite la tarea y el `if` clasifica el dato actual. Son decisiones distintas.

## ¿Para qué?

Sirve para repetir una regla sin redactarla de nuevo para cada sesión.

## ¿Cómo?

El `for` elige la sesión que se está leyendo. Dentro, el `if` compara su duración con el umbral. La sesión de 20 entra en el caso largo porque la regla usa `>=`.

![Recorrido de ejemplo: 10, 20, 30 min; Compara cada valor con 20; Corta · Larga · Larga.](../assets/03-recorrido.svg)

Guárdalo como `main.cpp`. En la misma carpeta, compila con `g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o ejemplo` y ejecuta `./ejemplo`.

```cpp
#include <iostream>

int main() {
    const int sesiones = 3;
    for (int sesion = 1; sesion <= sesiones; ++sesion) {
        const int minutos = 10 * sesion;
        std::cout << minutos << " min: ";
        if (minutos >= 20) {
            std::cout << "larga\n";
        } else {
            std::cout << "corta\n";
        }
    }
}
```

## ¿Cuándo usarlo?

Úsalo cuando varias operaciones comparten la misma regla. El ejemplo simula duraciones crecientes; una colección real se estudia más adelante.

## Pruébalo tú

Prueba con 0 y 3 sesiones. Después cambia el umbral de 20 a 21 y predice qué línea cambia.

**Comprueba:** Con 0 no imprime nada. Con 3: `10 min: corta`, `20 min: larga`, `30 min: larga`; con umbral 21, solo la sesión de 20 cambia.

## Un paso más

Identifica la condición que termina el bucle y la que clasifica el dato. Cambiar una no debería modificar la responsabilidad de la otra.

**Para consultar:** [Guía de C++: sentencias](https://learn.microsoft.com/es-es/cpp/cpp/statements-cpp)
