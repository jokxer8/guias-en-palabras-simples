# 01 · Compila y ejecuta tu primer programa en C++

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Un aviso en la terminal basta para comprobar que tu programa arranca. Escribirás el aviso en `catalogo.cpp`, usarás el compilador `g++` para crear el ejecutable y luego lo abrirás. Dentro del archivo, `std::cout` es la salida de texto y `<<` le pasa lo que quieres mostrar. Son instrucciones de C++, no comandos para pegar en la terminal.

**Al terminar:** Comprobar que G++ funciona y reconocer cómo se muestra un mensaje en C++.

## Prepara el terreno

**Antes de comenzar:** Abre terminal Bash y editor, ejecuta g++ --version y trabaja en una carpeta nueva.

**Dos formas de avanzar:** Puedes empezar dibujando y prediciendo. Para ejecutar necesitas editor, terminal y G++ autorizado. Si g++ --version no devuelve una versión, marca la práctica como documental; no necesitas instalar software ni aprender C primero.

**Explora antes de empezar:** Imagina una ficha de biblioteca. Qué diferencia habría entre editar el texto del aviso y abrir un programa ya construido? No necesitas conocer C ni compilar antes de esta explicación.

**Piezas que debes reconocer:** `#include` incorpora declaraciones; `std::` identifica nombres de biblioteca; `<<` envía elementos al flujo; '`\n`' representa salto; `int main()` empieza y devuelve estado; llaves delimitan cuerpo y ; termina instrucciones; `-std=c++17` elige versión, `-Wall` `-Wextra` `-pedantic` avisos, `-o` salida y `&&` ejecuta solo si éxito.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Escribe catalogo.cpp → G++ lo compila → Ejecuta ./catalogo](../assets/01-recorrido.svg)

</details>

`#include <iostream>` habilita las herramientas de entrada y salida que usa el ejemplo. `std::cout << mensaje << '\n'` envía primero el mensaje y luego un salto de línea. Antes de compilar, predice qué se verá si cambias solo el texto y qué ocurrirá si guardas el `.cpp` pero abres todavía el ejecutable anterior.

## ¿Por qué?
Que un archivo termine en `.cpp` no significa que ya puedas abrirlo como aplicación. G++ lo convierte en un programa ejecutable.

## ¿Para qué?
Comprobar que G++ funciona y reconocer cómo se muestra un mensaje en C++.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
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

<details>
<summary>Comprueba después de probar</summary>

**Comprueba el resultado.** La terminal debe mostrar `Catalogo de lecturas listo` en una sola línea.

</details>

## ¿Cuándo usarlo?
Cuando abres por primera vez una carpeta de C++ o cambias de equipo.

## Modificación guiada
Cambia el texto por `Mi primer catalogo`. Guarda el archivo, compila y ejecútalo de nuevo.

<details>
<summary>Comprueba tu respuesta</summary>

La salida nueva es `Mi primer catalogo`. Si `g++` no se encuentra, confirma si lo tienes instalado; este capítulo usa G++, no GCC por separado.

</details>



## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Un club necesita un aviso "Abierto".

**Entregable, restricciones y aceptación:** entrega fuente y dos ejecuciones iguales. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Crea dos líneas "Hoy" y "Lectura" sin introducir variables.

**Entregable, restricciones y aceptación:** entrega código y resultado. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Prepara versión A con el mensaje "Antes" y versión B con "Después", en ejecutables separados.

**Entregable, restricciones y aceptación:** entrega tabla fuente/salida y muestra efecto de editar sin recompilar. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Un mensaje antiguo persiste: contrasta archivo guardado, orden de compilación y ejecutable elegido. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Crea un aviso «Lectura iniciada» y ejecútalo dos veces.
- En 7 días: Muestra primero «Mesa» y después «Cubierta»; usa dos instrucciones y comprueba el orden.
- En 30 días: Conserva fuente A «Cerrado» y B «Abierto» en binarios separados; modifica A sin recompilar y registra qué versión sale.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de C++](https://gcc.gnu.org/onlinedocs/gcc/C_002b_002b-Dialect-Options.html) · [C++ Core Guidelines](https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 02](02-guarda-texto-y-numeros.md) después de intentar las prácticas.
