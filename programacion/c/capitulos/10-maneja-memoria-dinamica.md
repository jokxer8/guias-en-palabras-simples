# 10 · Maneja memoria dinámica sin perderla

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-agrupa-datos-y-separa-archivos.md)

## Prepara el terreno

**Antes de comenzar:** Capítulos 06,08: arreglos y direcciones; usa únicamente 1–100 cantidades pequeñas.

**Recupera sin mirar:** Qué implica NULL tras reservar y cuándo termina el uso de una dirección. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** stdlib.h declara `malloc`/`free` y `EXIT_SUCCESS/FAILURE`; `||` significa al menos una condición; (int) convierte a entero en rango; `stderr` es salida de diagnóstico; `sizeof` *p mide tipo apuntado sin acceder a memoria; n-1 es último índice válido.

## Antes de seguir

`malloc` pide al sistema memoria durante la ejecución. Primero decides cuántos enteros necesitas; después multiplicas por el tamaño de uno. `free` devuelve el espacio al terminar. Con tres datos, dibuja tres casillas y escribe quién conserva su dirección; si `malloc` devuelve `NULL`, no hay ninguna casilla que rellenar.

## ¿Por qué?

Si la cantidad de registros se conoce al ejecutar el programa, un arreglo de tamaño fijo puede quedar corto o desperdiciar espacio.

## ¿Para qué?

Para reservar justo lo que necesitas y liberarlo cuando termina su uso.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

La práctica acepta entre 1 y 100 registros para mantener un límite simple. `malloc` devuelve `NULL` si no logra reservar. Inicializa cada dato antes de leerlo y no vuelvas a usar el puntero después de `free`. `sizeof *cantidades` mantiene el tamaño ligado al tipo.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Valida la cantidad → Reserva y comprueba → Inicializa y usa → Libera una sola vez](../assets/10-recorrido.svg)

</details>

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos.

**[main.c](../ejemplos/10/main.c)**

```c
#include <stdio.h>
#include <stdlib.h>

int main(void) {
    size_t n = 3;
    if (n < 1 || n > 100) {
        fputs("Cantidad fuera de rango\n", stderr);
        return EXIT_FAILURE;
    }
    int *cantidades = malloc(n * sizeof *cantidades);
    if (cantidades == NULL) {
        fputs("No se pudo reservar memoria\n", stderr);
        return EXIT_FAILURE;
    }
    for (size_t i = 0; i < n; ++i) {
        cantidades[i] = (int)(i + 1) * 10;
    }
    printf("Última cantidad: %d\n", cantidades[n - 1]);
    free(cantidades);
    return EXIT_SUCCESS;
}
```

Ejecuta:

```bash
gcc -std=c17 -Wall -Wextra -Wpedantic main.c -o ejemplo && ./ejemplo
```

<details>
<summary>Resultado del ejemplo guiado</summary>

Resultado esperado:

```text
Última cantidad: 30
```

</details>

## ¿Cuándo usarlo?

Cuando una cantidad válida se conoce al ejecutar. Si el tamaño es pequeño y fijo, un arreglo ordinario suele ser más sencillo.

## Modificación guiada

Prueba primero con `n = 1` y después con `n = 0`. Observa que en el segundo caso ni siquiera se intenta reservar memoria.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba tu resultado:** Con 1 aparece `Última cantidad: 10`. Con 0 aparece `Cantidad fuera de rango` y el programa termina con estado distinto de cero.

</details>

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Reserva dos enteros e inicialízalos con 3 y 7.

**Entregable, restricciones y aceptación:** entrega suma y prueba con tamaño fijo 2. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Con tamaños 1,4,0,101 asigna 10*(i+1) a cada índice i y calcula última cantidad si está en rango y registra si se solicitó memoria.

**Entrega:** Registra los casos solicitados por separado, sus predicciones y resultados.

### Difícil

**Situación y objetivo:** Reserva n elementos con valor creciente 2*(i+1).

**Entregable, restricciones y aceptación:** entrega suma total y control de rango para 1,3,100 y 0. Explica por qué queda libre en el camino correcto. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Si aparece una cantidad incoherente, revisa inicialización, índice y vida antes de cambiar el código. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Reserva 2 enteros con valores 4 y 9, suma y libera.
- En 7 días: Prueba tamaños 2,5,0,101 con valores 10*(i+1); registra si reservas.
- En 30 días: En una lista de 1,4,100 elementos usa valores 3*(i+1); verifica total y rechaza 0 antes de reservar.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 11](11-lee-y-escribe-archivos-y-comprueba-errores.md) después de intentar las prácticas.
