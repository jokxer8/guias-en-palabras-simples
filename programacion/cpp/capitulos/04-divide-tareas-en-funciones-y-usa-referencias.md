# 04 · Divide tareas en funciones y usa referencias

[Anterior](03-toma-decisiones-y-repite-operaciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](05-guarda-una-coleccion-con-vector.md)

Tu registro de lectura calcula minutos y acumula páginas. Separar ambas tareas deja claro cuál devuelve un dato y cuál cambia el original.

## Prepara el terreno

**Antes de comenzar:** Capítulo 03 y cálculo entero sencillo.

**Recupera sin mirar:** Distingue parámetro y argumento, y dos caminos de if. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** Función declara tipo de retorno, nombre y parámetros; & en `int&` declara referencia, no una copia; `void` no retorna valor; `+=` acumula (x=x+n).

## Antes de seguir

Una función es una tarea con nombre y datos de entrada llamados **parámetros**. En una llamada normal, el entero se copia; en `int& total`, el parámetro es una referencia al dato original. Si empiezas con 10 páginas y registras 4, predice por separado lo que devuelve el cálculo de minutos y lo que cambia en la variable original.

## ¿Por qué?

Una función con nombre explica una acción. Una referencia indica que la función puede trabajar sobre la variable de quien la llamó.

## ¿Para qué?

Sirve para aislar cálculos y hacer que una modificación sea intencional y fácil de probar.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

`minutosPara` recibe un valor y devuelve otro con `return`. `registraPaginas` usa `int& total`: dentro de esa función, `total` es otro nombre para la variable que se pasó desde `main`. `void` indica que la función no devuelve un valor.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Recorrido de ejemplo: Total 10, entradas 4; La función recibe total por referencia; El total pasa a 14.](../assets/04-recorrido.svg)

</details>

Guárdalo como `main.cpp`. En la misma carpeta, compila con `g++ -std=c++17 -Wall -Wextra -pedantic main.cpp -o ejemplo` y ejecuta `./ejemplo`.

```cpp
#include <iostream>

int minutosPara(int paginas) {
    return paginas * 2;
}

void registraPaginas(int& total, int paginas) {
    total += paginas;
}

int main() {
    int total = 10;
    const int paginasNuevas = 4;
    std::cout << "Minutos: " << minutosPara(paginasNuevas) << '\n';
    registraPaginas(total, paginasNuevas);
    std::cout << "Paginas acumuladas: " << total << '\n';
}
```

## ¿Cuándo usarlo?

Usa un valor de retorno para obtener un resultado nuevo. Usa una referencia no constante cuando cambiar la variable original sea parte del contrato.

## Modificación guiada

Prueba con 4 y con 0 páginas nuevas. Luego quita temporalmente `&` y repite el caso de 4.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba:** Con 4: `Minutos: 8` y `Paginas acumuladas: 14`. Con 0: 0 y 10. Sin `&`, el total original sigue siendo 10.

</details>

## Un paso más

Si todo lo que necesitas es devolver una suma, un valor de retorno suele hacer más visible el cambio: `total = nuevoTotal(total, paginasNuevas);`.

**Para consultar:** [C++ Core Guidelines: parámetros de entrada y salida](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#f17-for-in-out-parameters-pass-by-reference-to-non-const)

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Define una función que calcule triple de páginas.

**Entregable, restricciones y aceptación:** entrega pruebas con 4 y 0, imprime fuera. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Aumenta contador de libros de 7 en 2 mediante referencia.

**Entregable, restricciones y aceptación:** prueba también 0 incrementos. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Compara dos funciones para suma de 3 a una variable 5, una por valor y una por referencia.

**Entregable, restricciones y aceptación:** entrega tabla antes/después. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** El acumulador no cambia, inspecciona firma de función, llamadas y valores antes/después. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Define una función cuádruple y prueba 2 y 0.
- En 7 días: Suma por referencia 4 a contador 6; luego prueba incremento 0 con contador inicial igual.
- En 30 días: Compara función que resta 2 a valor 9 por copia y otra por referencia; registra originales después.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Verifica binarios con textos distintos; Resta datos sin codificar resultado y reconoce negativo anómalo; Prueba umbral exacto y bucle vacío; Distingue copia de modificación por referencia.

[Evaluación del módulo 1](../EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](01-compila-y-ejecuta-tu-primer-programa.md) · [Rectificación después de intentar](../practicas/evaluaciones-acumulativas-rectificacion.md#modulo-1). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 05](05-guarda-una-coleccion-con-vector.md) después de intentar las prácticas.
