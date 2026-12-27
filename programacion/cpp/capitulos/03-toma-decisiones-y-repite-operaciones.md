# 03 · Toma decisiones y repite operaciones

[Anterior](02-guarda-texto-y-numeros.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](04-divide-tareas-en-funciones-y-usa-referencias.md)

Un club quiere marcar como larga cada sesión de lectura que dura 20 minutos o más.

## Prepara el terreno

**Antes de comenzar:** Capítulo 02, números y salida. Las sesiones son cantidades pequeñas.

**Recupera sin mirar:** Predice resto 20-5 y qué significa comparar con 15. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** const fija valor; for tiene inicialización, condición y avance separados por ;, `++` suma uno; if y else eligen; `>=` incluye igualdad y `<=` limita recorrido; * multiplica; llaves delimitan cuerpos.

## Antes de seguir

`for` repite el recorrido; `if` elige un mensaje en cada vuelta. `*` multiplica y `>=` significa «mayor o igual». Si la segunda vuelta da 20 minutos, predice si se imprimirá «larga» o «corta». Después comprueba que la primera y la tercera usan la misma regla, no tres reglas diferentes.

## ¿Por qué?

El bucle repite la tarea y el `if` clasifica el dato actual. Son decisiones distintas.

## ¿Para qué?

Sirve para repetir una regla sin redactarla de nuevo para cada sesión.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

El `for` elige la sesión que se está leyendo. Dentro, el `if` compara su duración con el umbral. La sesión de 20 entra en el caso largo porque la regla usa `>=`.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Recorrido de ejemplo: 10, 20, 30 min; Compara cada valor con 20; Corta · Larga · Larga.](../assets/03-recorrido.svg)

</details>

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

## Modificación guiada

Prueba con 0 y 3 sesiones. Después cambia el umbral de 20 a 21 y predice qué línea cambia.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba:** Con 0 no imprime nada. Con 3: `10 min: corta`, `20 min: larga`, `30 min: larga`; con umbral 21, solo la sesión de 20 cambia.

</details>

## Un paso más

Identifica la condición que termina el bucle y la que clasifica el dato. Cambiar una no debería modificar la responsabilidad de la otra.

**Para consultar:** [Guía de C++: sentencias](https://learn.microsoft.com/es-es/cpp/cpp/statements-cpp)

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Marca temperatura ficticia mayor o igual a 25 como alta.

**Entregable, restricciones y aceptación:** entrega decisiones para 24,25,26. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Numera cinco sesiones, marca las que tengan múltiplo de 5 en minutos con umbral 15.

**Entregable, restricciones y aceptación:** durations=5*i, prueba 0 y 5 sesiones. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Suma 2 minutos por cada sesión de una lista simulada de n=0,1,4.

**Entregable, restricciones y aceptación:** imprime total solo después del bucle y señala si alcanza 6. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una etiqueta se clasifica mal: registra contador, valor comparado y resultado de condición. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Marca temperaturas 19,20,21 con umbral 20 incluido.
- En 7 días: Numera tres sesiones de 4 minutos y marca las que alcanzan 8; prueba 0.
- En 30 días: Acumula 5 minutos por turno para 0,1,3; clasifica una sola vez si alcanza 10.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 04](04-divide-tareas-en-funciones-y-usa-referencias.md) después de intentar las prácticas.
