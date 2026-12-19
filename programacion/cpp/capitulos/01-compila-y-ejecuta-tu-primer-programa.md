# 01 · Compila y ejecuta tu primer programa en C++

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente →](02-guarda-texto-y-numeros.md)

## De qué trata este capítulo

Un aviso en la terminal basta para comprobar que tu programa arranca. Escribirás el aviso en `catalogo.cpp`, usarás el compilador `g++` para crear el ejecutable y luego lo abrirás. Dentro del archivo, `std::cout` es la salida de texto y `<<` le pasa lo que quieres mostrar. Son instrucciones de C++, no comandos para pegar en la terminal.

**Al terminar:** Comprobar que G++ funciona y reconocer cómo se muestra un mensaje en C++.

![Escribe catalogo.cpp → G++ lo compila → Ejecuta ./catalogo](../assets/01-recorrido.svg)

`#include <iostream>` habilita las herramientas de entrada y salida que usa el ejemplo. `std::cout << mensaje << '\n'` envía primero el mensaje y luego un salto de línea. Antes de compilar, predice qué se verá si cambias solo el texto y qué ocurrirá si guardas el `.cpp` pero abres todavía el ejecutable anterior.

## ¿Por qué?
Que un archivo termine en `.cpp` no significa que ya puedas abrirlo como aplicación. G++ lo convierte en un programa ejecutable.

## ¿Para qué?
Comprobar que G++ funciona y reconocer cómo se muestra un mensaje en C++.

## ¿Cómo?
Guarda `catalogo.cpp` en una carpeta de práctica. `main` es el punto de partida. `std::cout` recibe lo que quieres mostrar; `<<` envía cada parte a la pantalla, de izquierda a derecha.

Archivo: `catalogo.cpp`.

```cpp
#include <iostream>

int main()
{
    std::cout << "Catalogo de lecturas listo" << '\n';
    return 0;
}
```

```bash
g++ -std=c++17 -Wall -Wextra -pedantic catalogo.cpp -o catalogo && ./catalogo
```

**Comprueba el resultado.** La terminal debe mostrar `Catalogo de lecturas listo` en una sola línea.

## ¿Cuándo usarlo?
Cuando abres por primera vez una carpeta de C++ o cambias de equipo.

## Ponlo en práctica
Cambia el texto por `Mi primer catalogo`. Guarda el archivo, compila y ejecútalo de nuevo.

<details>
<summary>Comprueba tu respuesta</summary>

La salida nueva es `Mi primer catalogo`. Si `g++` no se encuentra, confirma si lo tienes instalado; este capítulo usa G++, no GCC por separado.

</details>

[Continúa al capítulo 02 →](02-guarda-texto-y-numeros.md)
