# 02 · Guarda números y muestra un total en C

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-compila-y-ejecuta-tu-primer-programa.md)

**Al terminar:** Usar `int` para números enteros, multiplicar y mostrar resultados con `printf`.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![4 cajas → 4 × 6 → 24 unidades](../assets/02-recorrido.svg)

</details>

## Prepara el terreno

**Antes de comenzar:** Capítulo 01 y GCC funcionando; usa cantidades enteras pequeñas y nuevas copias del archivo.

**Recupera sin mirar:** Distingue el contenido de una cadena y el valor de una variable; predice 2 cajas de 3. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** La coma separa argumentos de `printf`; `%d` inserta un int; `\n` representa salto de línea, no dos símbolos impresos; el asterisco entre números multiplica, = asigna un valor y ; cierra la declaración.

## Antes de empezar

Si tienes 4 cajas de 6 unidades, esperas contar 24 sin hacer el inventario a mano. En `inventario.c` guardarás cada cantidad en una **variable**, un nombre con un valor que puedes cambiar. `int` indica que ese valor es un número entero, `*` hace la multiplicación y `printf` muestra una frase con el resultado. En `printf`, `%d` deja el espacio donde aparecerá el número. La cuenta va en el archivo; `gcc` va en la terminal.

Una declaración da tipo y nombre: `int cajas = 4;` introduce la variable `cajas` y con `=` le pone el valor inicial 4. Luego `int total = cajas * unidades_por_caja;` guarda la multiplicación, no la frase que mostrarás. Como `puts` en el capítulo 01, `printf` escribe en la terminal, pero además rellena `%d` con un entero; `\n` pasa a la línea siguiente. Predice el número y la línea exacta antes de abrir el bloque.

## ¿Por qué?
Un mensaje fijo no cambia con tus datos. Guardar cantidades con nombres permite volver a calcular sin reescribir toda la instrucción.

## ¿Para qué?
Usar `int` para números enteros, multiplicar y mostrar resultados con `printf`.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.
Guarda `inventario.c` en la carpeta de práctica. Una variable es un dato con nombre. El ejemplo usa valores pequeños y no lee datos del teclado; eso vendrá después.

Archivo: `inventario.c`.

```c
#include <stdio.h>

int main(void)
{
    int cajas = 4;
    int unidades_por_caja = 6;
    int total = cajas * unidades_por_caja;

    printf("Total: %d unidades\n", total);
    return 0;
}
```

```bash
gcc -std=c17 -Wall -Wextra -pedantic inventario.c -o inventario && ./inventario
```

<details>
<summary>Comprueba después de probar</summary>

**Comprueba el resultado.** La terminal muestra `Total: 24 unidades`. `%d` se reemplaza por el entero `total`; `\n` termina la línea.

</details>

## ¿Cuándo usarlo?
Cuando las entradas son cantidades enteras pequeñas, por ejemplo cajas y unidades por caja.

## Modificación guiada
Prueba con 7 cajas de 6 unidades y luego con 0 cajas. Anota el total antes de ejecutar.

<details>
<summary>Comprueba tu respuesta</summary>

Debe salir 42 y luego 0. Si no ves el cambio, guarda y vuelve a compilar. Si usaste otro formato, vuelve a `%d` para este `int`.

</details>

Siguiente capítulo: [Toma decisiones con if y else](03-toma-decisiones-con-if-y-else.md).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Una tienda recibe cinco paquetes de tres piezas.

**Entregable, restricciones y aceptación:** entrega una línea que incluya el total; prueba también cero paquetes. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Una sala registra cuatro filas de ocho sillas.

**Entregable, restricciones y aceptación:** entrega programa que muestre el número de filas y total en una sola línea, y repite con una fila. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Una etiqueta presenta 20 piezas para 5 paquetes de 6.

**Entregable, restricciones y aceptación:** reconstruye una fórmula y una tabla comparativa para entradas (5,6), (2,9), (0,9), sin escribir los totales como texto fijo. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una salida presenta otro total; compara el dato almacenado, la operación y el formato con la predicción antes de corregir. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Calcula 6 cajas de 4 unidades y prueba 0 cajas.
- En 7 días: Anota 3 filas de 7 sillas y muestra ambos factores y el total en un mensaje.
- En 30 días: La etiqueta de 4 cajas de 9 unidades dice 13; prueba también 4 de 0, localiza la fórmula equivocada y corrígela.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 03](03-toma-decisiones-con-if-y-else.md) después de intentar las prácticas.
