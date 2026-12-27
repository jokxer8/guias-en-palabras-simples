# 09 · Agrupa datos con estructuras y separa archivos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-entiende-direcciones-punteros-y-duracion.md)

## Prepara el terreno

**Antes de comenzar:** Capítulos 05 y 08; prepara dos archivos .c y un encabezado .h.

**Recupera sin mirar:** Explica qué archivo declara, cuál define y cuál llama. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** `typedef` da un nombre al tipo; `struct` agrupa campos; la guarda #ifndef/#define/#endif evita repetir declaración; -> selecciona un campo desde puntero; . selecciona desde objeto; const protege acceso; `#include` con comillas busca encabezado propio.

## Antes de seguir

`struct` reúne datos relacionados en un solo valor: aquí nombre y cantidad. El `.h` anuncia qué forma tiene ese valor y cómo se llama la función; los `.c` contienen el trabajo y el punto de partida. Cuando la función recibe un puntero al producto, `->` selecciona uno de sus campos. Antes de compilar, identifica qué archivo tendría que cambiar si solo cambias la presentación.

## ¿Por qué?

Si guardas nombre y cantidad en arreglos distintos, puedes cambiar uno y dejar el otro desfasado.

## ¿Para qué?

Para mantener juntos los datos de cada producto y reutilizar su definición en varios archivos.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

Declara la estructura y la función en `producto.h`. Pon la implementación en `producto.c` y el ejemplo en `main.c`. Compila los dos `.c` juntos: el encabezado se incluye, no se agrega como tercer archivo a compilar.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![producto.h: contrato → producto.c: función → main.c: ejemplo → GCC: une los dos .c](../assets/09-recorrido.svg)

</details>

Para ejecutar este ejemplo, abre una terminal en la carpeta de sus archivos.

**[producto.h](../ejemplos/09/producto.h)**

```c
#ifndef PRODUCTO_H
#define PRODUCTO_H
typedef struct {
    char nombre[40];
    int cantidad;
} Producto;
void mostrar(const Producto *producto);
#endif
```

**[producto.c](../ejemplos/09/producto.c)**

```c
#include <stdio.h>
#include "producto.h"
void mostrar(const Producto *producto) {
    printf("%s: %d\n", producto->nombre, producto->cantidad);
}
```

**[main.c](../ejemplos/09/main.c)**

```c
#include "producto.h"
int main(void) {
    Producto ficha = {"Cuaderno", 3};
    mostrar(&ficha);
    return 0;
}
```

Ejecuta:

```bash
gcc -std=c17 -Wall -Wextra -Wpedantic main.c producto.c -o ejemplo && ./ejemplo
```

<details>
<summary>Resultado del ejemplo guiado</summary>

Resultado esperado:

```text
Cuaderno: 3
```

</details>

## ¿Cuándo usarlo?

Cuando varios valores describen algo y más de una parte del programa necesita el mismo tipo.

## Modificación guiada

Agrega una segunda ficha `{"Borrador", 0}`, llévala a `mostrar` y confirma que las cantidades no se mezclan.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba tu resultado:** Aparecen `Cuaderno: 3` y `Borrador: 0`. Si omites `producto.c` en el comando, el enlace falla porque no encuentra la definición de `mostrar`.

</details>

[Para profundizar: GCC: compilar y enlazar](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Crea una ficha para "Lapiz" con cantidad 5.

**Entregable, restricciones y aceptación:** usa la misma interfaz de mostrar; entrega dos ficheros .c y encabezado. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Añade una ficha "Goma",0 y otra "Lapiz",2. Entrega salida en el orden creado sin cambiar el contrato.

**Entrega:** Registra los casos solicitados por separado, sus predicciones y resultados.

### Difícil

**Situación y objetivo:** Diseña un campo adicional de ubicación (char[20]) y muestra dos fichas con mismo nombre "Lapiz", cantidades 3 y 4, zonas "Norte" y "Sur".

**Entregable, restricciones y aceptación:** registra qué archivos cambias. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Ante un fallo al enlazar, registra el primer mensaje, comando completo y existencia de los dos .c. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Modela «Regla», cantidad 3; muestra la ficha desde una función de otro .c.
- En 7 días: Añade otras dos fichas «Tiza»,0 y «Tiza»,4; verifica ambas sin cambiar contrato.
- En 30 días: Incorpora un campo zona en la ficha y crea «Tiza» en Norte y Sur; compila los dos .c e identifica qué firma o inicializador cambió.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 10](10-maneja-memoria-dinamica.md) después de intentar las prácticas.
