# 05 · Divide el programa en funciones

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](04-repite-tareas-y-revisa-sus-limites.md) · [Siguiente](06-guarda-datos-con-arreglos-y-cadenas.md)

Un inventario necesita calcular cuántas unidades hay dentro de varias cajas.

## Prepara el terreno

**Antes de comenzar:** Capítulos 02–04: variables, cálculo y condiciones.

**Recupera sin mirar:** Explica dónde existe el parámetro y en qué difiere de una variable del llamador. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** Una definición tiene tipo de retorno, nombre, parámetros separados por comas y cuerpo; al llamar, los argumentos ocupan el mismo orden. `return` termina la función y entrega valor; no imprime.

## Antes de seguir

`total_unidades` es una **función**, una tarea con nombre. Sus parámetros son los nombres locales que reciben los datos de la llamada. `return` entrega el resultado al lugar que llamó; no lo imprime. Predice qué número recibe el `printf` que rodea `total_unidades(3, 6)`.

## ¿Por qué?

Si el cálculo queda mezclado con la impresión, es más difícil probarlo solo.

## ¿Para qué?

Una función puede recibir la cantidad de cajas y las unidades por caja y devolver el total.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

La función se define antes de main para que C conozca su nombre y sus tipos al llamarla. return devuelve el entero y main decide cómo mostrarlo.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Ejemplo: 3 cajas · 6 por caja; total_unidades(3, 6); 18 unidades.](../assets/05-recorrido.svg)

</details>

Guarda el ejemplo como `main.c`, compílalo con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo` en Bash.

```c
#include <stdio.h>

int total_unidades(int cajas, int unidades_por_caja) {
    return cajas * unidades_por_caja;
}

int main(void) {
    printf("%d\n", total_unidades(3, 6));
    printf("%d\n", total_unidades(0, 6));
    return 0;
}
```

## ¿Cuándo usarlo?

Úsala para darle nombre a una regla y reutilizarla. Mantén pequeñas las cantidades de este ejemplo: no se comprueba desbordamiento.

## Modificación guiada

Cambia la primera llamada a total_unidades(4, 7) y recompila.

<details>
<summary>Comprueba tu resultado</summary>

La primera línea cambia de 18 a 28; la segunda sigue en 0.

</details>

## Un paso más

Si cambias cómo se imprime el total, la multiplicación no necesita cambiar.

**Fuente de consulta:** [WG14: funciones, §6.9.1](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Define una función doble para cantidades.

**Entregable, restricciones y aceptación:** entrega dos llamadas 3 y 0, imprime fuera de la función. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Una función debe indicar 1 si hay stock menor o igual a 2, y 0 en otro caso.

**Entregable, restricciones y aceptación:** prueba 1,2,3 sin imprimir dentro de la función. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Un proveedor vende cajas de distinta capacidad.

**Entregable, restricciones y aceptación:** diseña función de total y utiliza dos llamadas en una suma global. Prueba (2,4)+(3,5) y un lote cero. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Dos llamadas dan un resultado inesperado: registra argumentos, retorno y texto por separado. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Escribe una función triple y prueba 5 y 0.
- En 7 días: Escribe una función que indique 1 si hay 3 o menos sillas libres; prueba 2,3,4.
- En 30 días: Un almacén recibe (4 cajas,3 piezas) y (1,8); llama a una función de total dos veces y comprueba el caso del segundo lote cero.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Diferencia código fuente/ejecutable con dos compilaciones; Calcula 15 y 0 desde factores, explica printf; Incluye 18 y excluye ocupación 12; Registra n=0 y acumulación 0/2/8; Devuelve resultados calculados sin imprimir dentro de función.

[Evaluación del módulo 1](../EVALUACIONES-ACUMULATIVAS.md#modulo-1) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](01-compila-y-ejecuta-tu-primer-programa.md) · [Rectificación después de intentar](../practicas/evaluaciones-acumulativas-rectificacion.md#modulo-1). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 06](06-guarda-datos-con-arreglos-y-cadenas.md) después de intentar las prácticas.
