# 02 · Guarda texto y números en C++

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-compila-y-ejecuta-tu-primer-programa.md)

**Al terminar:** Combinar `std::string` para texto e `int` para cantidades. Usar una resta y mostrar un resultado con sentido.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![120 páginas → Resta 35 leídas → Quedan 85](../assets/02-recorrido.svg)

</details>

## Prepara el terreno

**Antes de comenzar:** Capítulo 01, mensajes, compilar y ejecutar.

**Recupera sin mirar:** Recupera cout, distingue número de frase escrita. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** `std::string` es tipo para texto y requiere <string>; int es entero; = inicializa; - resta; `<<` encadena partes; comillas no convierten nombres de variables en valores.

## Antes de empezar

Un libro tiene título, páginas totales y páginas leídas. El título no se resta; las páginas sí. En el archivo de C++ usarás `std::string` para guardar el título como texto e `int` para guardar las cantidades como enteros. El operador `-` calcula cuántas quedan y `std::cout` lo muestra junto al título. Antes de compilar, haz la cuenta: si hay 120 páginas y leíste 35, el programa debería decir que faltan 85.

Una **variable** tiene un nombre y un tipo. `int leidas = 35;` declara un entero llamado `leidas` e indica su valor inicial a la derecha de `=`. En `paginas - leidas`, `-` resta las páginas leídas a las totales. Antes de ejecutar, usa lo que ya sabes de `std::cout` para armar la línea: título, texto fijo, resultado y el resto de la frase.

## ¿Por qué?
En un catálogo, el título de un libro y las páginas ya leídas son datos de tipos distintos. Darles nombre ayuda a saber qué puedes hacer con cada uno.

## ¿Para qué?
Combinar `std::string` para texto e `int` para cantidades. Usar una resta y mostrar un resultado con sentido.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
Guarda `lectura.cpp`. Incluye `<string>` para usar `std::string`, un tipo para guardar texto. Los números sin comillas permiten restar o sumar.

Archivo: `lectura.cpp`.

```cpp
#include <iostream>
#include <string>

int main()
{
    std::string titulo = "Viaje al Caribe";
    int paginas = 120;
    int leidas = 35;
    int pendientes = paginas - leidas;

    std::cout << titulo << ": faltan " << pendientes << " paginas\n";
    return 0;
}
```

```bash
g++ -std=c++17 -Wall -Wextra -pedantic lectura.cpp -o lectura && ./lectura
```

<details>
<summary>Comprueba después de probar</summary>

**Comprueba el resultado.** La salida es `Viaje al Caribe: faltan 85 paginas`. Si las páginas leídas son cero, quedan las 120.

</details>

## ¿Cuándo usarlo?
Cuando quieres imprimir una ficha sencilla con texto y un cálculo.

## Modificación guiada
Cambia `leidas` a `120`. Después prueba con `130` y explica qué indica el resultado.

<details>
<summary>Comprueba tu respuesta</summary>

Con 120 imprime 0. Con 130 imprime −10 (en la terminal: `-10`), señal de que la entrada no es válida. Aún no hay una regla que la rechace; ese es el próximo paso.

</details>

Siguiente capítulo: [Toma decisiones y repite operaciones](03-toma-decisiones-y-repite-operaciones.md).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Una revista tiene 48 páginas y leíste 12.

**Entregable, restricciones y aceptación:** entrega ficha y prueba lectura cero. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Una guía tiene 90 páginas.

**Entregable, restricciones y aceptación:** dos lectores completaron 40 y 90; entrega dos fichas separadas con título y pendientes. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Una lectura dice 80 páginas y 82 leídas.

**Entregable, restricciones y aceptación:** compara con 80/80 y 80/79, explica qué resultados indican dato inválido sin agregar if aún. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Si el resultado no cambia tras editar, verifica qué valor se restó y qué texto se imprimió. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Con título «Papel», total 30 y leídas 10 imprime restantes; prueba 0.
- En 7 días: Dos personas leen 20 y 55 páginas de un libro de 55; crea dos fichas.
- En 30 días: La lectura de 51 páginas indica 52 leídas; compara 51,50,52 sin usar condiciones aún.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 03](03-toma-decisiones-y-repite-operaciones.md) después de intentar las prácticas.
