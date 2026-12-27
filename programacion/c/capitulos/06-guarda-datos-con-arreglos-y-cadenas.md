# 06 · Guarda varios datos con arreglos y cadenas

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](05-divide-el-programa-en-funciones.md)

Hay tres estantes con cantidades anotadas y quieres imprimir un total con su nombre de zona.

## Prepara el terreno

**Antes de comenzar:** Capítulos 04–05, bucles y funciones.

**Recupera sin mirar:** Explica por qué índices 0..n-1 y por qué total empieza en cero. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** [] declara o indexa; llaves con comas inicializan elementos; char guarda caracteres; `size_t` representa tamaños; `sizeof` produce bytes; `+=` acumula; `%s` imprime cadena terminada en nulo.

## Antes de seguir

`existencias[0]` es el primer dato, no el segundo. `total += existencias[i]` vuelve a guardar en `total` su valor anterior más el del estante actual. `sizeof` mide espacio en bytes, no cantidad de estantes; por eso la cuenta divide por lo que ocupa un elemento. Sigue la suma 0 → 4 → 11 → 11 antes de ejecutar.

## ¿Por qué?

Una variable por estante obliga a cambiar muchas líneas cuando crece el ejemplo.

## ¿Para qué?

Un arreglo guarda varios valores del mismo tipo. Una cadena en C es una secuencia de caracteres que termina en `\0`.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

Recorre el arreglo con un índice desde 0 hasta n − 1. sizeof aplicado al arreglo en main mide sus bytes; divide por los bytes de un elemento. La cadena zona reserva también espacio para su terminador.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Ejemplo: 4 | 7 | 0; Recorre índices 0, 1 y 2; Norte: 11.](../assets/06-recorrido.svg)

</details>

Guarda el ejemplo como `main.c`, compílalo con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo` en Bash.

```c
#include <stdio.h>

int main(void) {
    const int existencias[] = {4, 7, 0};
    const char zona[] = "Norte";
    const size_t n = sizeof existencias / sizeof existencias[0];
    int total = 0;
    for (size_t i = 0; i < n; ++i) {
        total += existencias[i];
    }
    printf("%s: %d\n", zona, total);
    return 0;
}
```

## ¿Cuándo usarlo?

Usa un arreglo si conoces la cantidad de elementos y todos comparten tipo. Usa una cadena cuando necesites texto.

## Modificación guiada

Añade 2 al arreglo y cambia la zona a Sur. Compila y ejecuta de nuevo.

<details>
<summary>Comprueba tu resultado</summary>

La salida pasa de «Norte: 11» a «Sur: 13», sin cambiar el bucle.

</details>

## Un paso más

La fórmula con sizeof funciona donde existencias es el arreglo real. No la copies a una función que recibe el arreglo como puntero.

**Fuente de consulta:** [WG14: arreglos y cadenas, §6.7.6.2 y §7.1.1](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Suma tres cantidades 1,5,2 y muestra la zona Este. Entrega salida y recorrido.

**Entrega:** Registra los casos solicitados por separado, sus predicciones y resultados.

### Intermedia

**Situación y objetivo:** Cuenta estantes con stock mayor o igual que 4 en {0,4,7,2}. Prueba después todos cero.

**Entrega:** Registra los casos solicitados por separado, sus predicciones y resultados.

### Difícil

**Situación y objetivo:** Compara {1,2,3} y {1,2,3,4}.

**Entregable, restricciones y aceptación:** entrega un programa donde no cambie la condición del recorrido y un registro de parciales para cada ejecución. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una suma no incluye un elemento; registra índice y parcial sin leer fuera del arreglo. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Suma [2,4,0] y etiqueta «Oeste».
- En 7 días: Cuenta estantes de [4,1,4,0] con cuatro piezas o más; cambia ambos 4 a 0.
- En 30 días: Compara arreglos [2,6] y [2,6,1,5] en dos ejecuciones; no cambies el límite del bucle, y verifica cada suma.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 07](07-lee-y-valida-texto-con-fgets.md) después de intentar las prácticas.
