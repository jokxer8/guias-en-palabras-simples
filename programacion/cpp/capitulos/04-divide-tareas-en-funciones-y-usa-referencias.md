# 04 · Divide tareas en funciones y usa referencias

[Anterior](03-toma-decisiones-y-repite-operaciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](05-guarda-una-coleccion-con-vector.md)

Tu registro de lectura calcula minutos y acumula páginas. Separar ambas tareas deja claro cuál devuelve un dato y cuál cambia el original.

## Antes de seguir

Una función es una tarea con nombre y datos de entrada llamados **parámetros**. En una llamada normal, el entero se copia; en `int& total`, el parámetro es una referencia al dato original. Si empiezas con 10 páginas y registras 4, predice por separado lo que devuelve el cálculo de minutos y lo que cambia en la variable original.

## ¿Por qué?

Una función con nombre explica una acción. Una referencia indica que la función puede trabajar sobre la variable de quien la llamó.

## ¿Para qué?

Sirve para aislar cálculos y hacer que una modificación sea intencional y fácil de probar.

## ¿Cómo?

`minutosPara` recibe un valor y devuelve otro con `return`. `registraPaginas` usa `int& total`: dentro de esa función, `total` es otro nombre para la variable que se pasó desde `main`. `void` indica que la función no devuelve un valor.

![Recorrido de ejemplo: Total 10, entradas 4; La función recibe total por referencia; El total pasa a 14.](../assets/04-recorrido.svg)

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

## Pruébalo tú

Prueba con 4 y con 0 páginas nuevas. Luego quita temporalmente `&` y repite el caso de 4.

**Comprueba:** Con 4: `Minutos: 8` y `Paginas acumuladas: 14`. Con 0: 0 y 10. Sin `&`, el total original sigue siendo 10.

## Un paso más

Si todo lo que necesitas es devolver una suma, un valor de retorno suele hacer más visible el cambio: `total = nuevoTotal(total, paginasNuevas);`.

**Para consultar:** [C++ Core Guidelines: parámetros de entrada y salida](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#f17-for-in-out-parameters-pass-by-reference-to-non-const)
