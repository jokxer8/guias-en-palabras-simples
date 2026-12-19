# 02 · Guarda texto y números en C++

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-compila-y-ejecuta-tu-primer-programa.md)

**Al terminar:** Combinar `std::string` para texto e `int` para cantidades. Usar una resta y mostrar un resultado con sentido.

![120 páginas → Resta 35 leídas → Quedan 85](../assets/02-recorrido.svg)

## Antes de empezar

Un libro tiene título, páginas totales y páginas leídas. El título no se resta; las páginas sí. En el archivo de C++ usarás `std::string` para guardar el título como texto e `int` para guardar las cantidades como enteros. El operador `-` calcula cuántas quedan y `std::cout` lo muestra junto al título. Antes de compilar, haz la cuenta: si hay 120 páginas y leíste 35, el programa debería decir que faltan 85.

Una **variable** tiene un nombre y un tipo. `int leidas = 35;` declara un entero llamado `leidas` e indica su valor inicial a la derecha de `=`. En `paginas - leidas`, `-` resta las páginas leídas a las totales. Antes de ejecutar, usa lo que ya sabes de `std::cout` para armar la línea: título, texto fijo, resultado y el resto de la frase.

## ¿Por qué?
En un catálogo, el título de un libro y las páginas ya leídas son datos de tipos distintos. Darles nombre ayuda a saber qué puedes hacer con cada uno.

## ¿Para qué?
Combinar `std::string` para texto e `int` para cantidades. Usar una resta y mostrar un resultado con sentido.

## ¿Cómo?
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

**Comprueba el resultado.** La salida es `Viaje al Caribe: faltan 85 paginas`. Si las páginas leídas son cero, quedan las 120.

## ¿Cuándo usarlo?
Cuando quieres imprimir una ficha sencilla con texto y un cálculo.

## Ponlo en práctica
Cambia `leidas` a `120`. Después prueba con `130` y explica qué indica el resultado.

<details>
<summary>Comprueba tu respuesta</summary>

Con 120 imprime 0. Con 130 imprime −10 (en la terminal: `-10`), señal de que la entrada no es válida. Aún no hay una regla que la rechace; ese es el próximo paso.

</details>

Siguiente capítulo: [Toma decisiones y repite operaciones](03-toma-decisiones-y-repite-operaciones.md).
