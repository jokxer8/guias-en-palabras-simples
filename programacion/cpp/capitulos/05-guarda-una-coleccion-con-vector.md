# 05 · Guarda una colección con std::vector

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-divide-tareas-en-funciones-y-usa-referencias.md) · [Siguiente](06-busca-y-ordena-con-la-biblioteca-estandar.md)

Un club necesita guardar los minutos de lectura de hoy. Al cierre no sabe cuántas personas entregarán su dato.

## Prepara el terreno

**Antes de comenzar:** Capítulo 04, variables, bucles y funciones.

**Recupera sin mirar:** Recuerda cómo sumar iteraciones y qué sucede sin ninguna. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** vector<int> almacena enteros y puede crecer; <vector> declara tipo; {} con comas inicializa; . llama método; `push_back` añade final; `size()` cuenta; : en for de rango toma cada elemento; `+=` acumula.

## Antes de seguir

`std::vector<int>` es una colección de enteros que puede crecer. `push_back` agrega al final; `size()` cuenta los elementos. En `for (int valor : minutos)`, `valor` toma un dato de la colección cada vez. Predice el orden del recorrido y escribe la suma parcial después de cada vuelta.

## ¿Por qué?

Un número fijo de variables no se adapta bien a una colección que crece.

## ¿Para qué?

std::vector guarda elementos ordenados del mismo tipo y puede ampliarse con push_back.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

Crea un vector de enteros, añade datos y recorre los valores con for de rango. El orden del recorrido es el orden de inserción.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Ejemplo: 10 | 25; push_back(15); 3 registros · 50 min.](../assets/05-recorrido.svg)

</details>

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

## Modificación guiada

Añade otros 5 minutos; luego prueba un vector vacío sin llamadas a push_back.

<details>
<summary>Comprueba tu resultado</summary>

El ejemplo da 3 registros y 50 minutos. Con 5 añadido, 4 y 55. Vacío, 0 y 0.

</details>

## Un paso más

Crecer puede mover el almacenamiento del vector: no conserves una referencia a un elemento si después vas a agregar datos sin verificar su validez.

**Fuente de consulta:** [Microsoft Learn: std::vector](https://learn.microsoft.com/es-es/cpp/standard-library/vector-class).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Añade 7 a vector {3,4}.

**Entregable, restricciones y aceptación:** entrega tamaño y suma, prueba vector sin datos. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Cuenta cuántos minutos son >=10 en {0,10,20,5}.

**Entregable, restricciones y aceptación:** después añade 10; entrega dos conteos. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Guarda dos lotes independientes {2,3} y {5,0,1}.

**Entregable, restricciones y aceptación:** entrega conteo y total de cada uno y función reusable. Prueba un lote vacío. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Un total no coincide con el conteo: sigue orden de inserción y suma de cada vuelta. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Añade 2 a [4,0] y muestra tamaño y suma; compara vacío.
- En 7 días: Cuenta duraciones >=8 en [0,8,6,12] y añade 8.
- En 30 días: Dos lotes [3,2,0] y [7] se resumen con una función; compara tamaño y total con lote vacío.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 06](06-busca-y-ordena-con-la-biblioteca-estandar.md) después de intentar las prácticas.
