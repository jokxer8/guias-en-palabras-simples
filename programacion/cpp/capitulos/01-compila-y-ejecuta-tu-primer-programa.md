# 01 · Compila y ejecuta tu primer programa en C++

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Un aviso en la terminal basta para comprobar que tu programa arranca. Escribirás el aviso en `catalogo.cpp`, usarás el compilador `g++` para crear el ejecutable y luego lo abrirás. Dentro del archivo, `std::cout` es la salida de texto y `<<` le pasa lo que quieres mostrar. Son instrucciones de C++, no comandos para pegar en la terminal.

**Al terminar:** Comprobar que G++ funciona y reconocer cómo se muestra un mensaje en C++.

## Prepara el terreno

**Explora antes de empezar:** Imagina una ficha de biblioteca. Qué diferencia habría entre escribir el texto del aviso y abrir un programa ya construido? No necesitas conocer C ni compilar antes de esta explicación.

**Requisitos y dos formas de avanzar:** Puedes recorrer la explicación y predecir resultados en papel. Para ejecutarlos necesitas un editor y G++ disponibles y autorizados. No necesitas instalar nada para la lectura.

### 1 · Prepara el espacio de trabajo (apoyo)

- Una **carpeta** reúne archivos. Crea una carpeta vacía llamada `aula-cpp` en tu área de práctica, con el explorador.
- Un **editor** permite escribir y guardar texto. En él crearás el archivo `catalogo.cpp` (la terminación `.cpp` identifica un archivo fuente de C++).
- La **terminal** es la ventana donde enviamos órdenes al sistema. Abre una terminal de Bash en esa carpeta (por ejemplo, «Abrir en terminal» del explorador de Linux). Si se abre en otro lugar, escribe `cd "ruta de tu carpeta"` sustituyendo el texto entre comillas por la ruta real, y presiona Enter; `cd` cambia la carpeta desde la que trabajas. Las comillas conservan una ruta con espacios.
- Comprueba que el compilador existe: en la terminal escribe `g++ --version` y presiona Enter. `g++` es el nombre del programa y `--version` pide que muestre la versión. Si no aparece una versión, anota ejecución pendiente. No confundas esto con un error en el código.

### 2 · Entiende primero la acción del programa

El objetivo de esta lección es ver **un aviso completo en una línea**. El resto de la estructura sirve para alojar esa acción; volverás a estudiarla más adelante:

- `std::cout` es el flujo de salida de texto de la biblioteca estándar. `std::` indica el espacio de nombres de esa biblioteca. `<<` envía lo que viene después, primero el texto y luego otro elemento si lo necesitas.
- Las comillas dobles rodean una cadena de texto; no forman parte de la salida. En cambio, `'\n'` usa comillas simples para representar un carácter: la barra inversa y n indican que debe pasar a la siguiente línea, no imprimir esas dos letras. `;` termina la instrucción.

Predice sin código: si el aviso dice «Sala abierta» y después hay un salto de línea, qué verías? Si quitas el salto, dónde quedaría el texto siguiente?

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Escribe catalogo.cpp → G++ lo compila → Ejecuta ./catalogo](../assets/01-recorrido.svg)

</details>

**Estructura auxiliar del archivo.** `#include <iostream>` pone a disposición las declaraciones de la biblioteca de entrada y salida; los signos `< >` delimitan el encabezado que se incluye. `int main()` identifica el punto inicial del programa (`int` indica que devuelve un número entero y los paréntesis vacíos, que no recibe aquí datos de entrada). Las llaves `{ }` rodean el cuerpo. `return 0;` termina el programa e informa al sistema que la ejecución concluyó correctamente. No necesitas escribir otras funciones todavía.

Antes de compilar, predice qué se verá si cambias solo el texto y qué ocurrirá si guardas el `.cpp` pero abres todavía el ejecutable anterior.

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

### 3 · Construye y ejecuta (apoyo de terminal)

Primero crea un ejecutable con G++. No memorices opciones de compilación: `-std=c++17` selecciona la versión C++17; `-Wall`, `-Wextra` y `-pedantic` piden avisos para revisar el código; `-o catalogo` da nombre al ejecutable. El punto de `./catalogo` representa la carpeta de trabajo actual y la barra separa el archivo de la carpeta. En Bash, `&&` ejecuta la segunda orden solo si la primera terminó con éxito. Así no abrimos un programa viejo por error. Escribe en la terminal:

```bash
g++ -std=c++17 -Wall -Wextra -pedantic catalogo.cpp -o catalogo && ./catalogo
```

Puedes separar las dos órdenes si quieres comprobar que apareció el nuevo archivo antes de ejecutarlo. No ejecutes el anterior si el compilador informó un error.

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

**Entregable, restricciones y aceptación:** entrega tabla fuente/salida y muestra efecto de editar sin recompilar. Para construir dos ejecutables cambia el archivo fuente y el nombre de salida de la orden anterior (`a` y `b`); conserva los archivos separados. Registra predicción y comprobación de cada caso.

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

La [contraprueba adicional](../../../herramientas/verificar_muestra_auditoria_3.py) verificó cuatro comportamientos del ejemplo literal con G++ 14.2.0/C++17, incluida una compilación deliberadamente inválida. No certifica otros compiladores ni aprendizaje real; consulta los controles después de intentar.
