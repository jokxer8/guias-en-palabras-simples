# 08 · Entiende direcciones, punteros y duración de los datos

[↑ Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-lee-y-valida-texto-con-fgets.md)

Una función debe aumentar las unidades anotadas en el inventario. Queremos que el dato original cambie, no solo una copia.

## Prepara el terreno

**Antes de comenzar:** Capítulo 07 introdujo puntero al carácter; repasa funciones 05.

**Recupera sin mirar:** Distingue copia de entero y copia de una dirección. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** & obtiene dirección; int * indica tipo del puntero; * en expresión accede al objeto; `void` indica que no hay valor de retorno; `NULL` permite comprobar ausencia, no vida del objeto.

## Antes de seguir

Un puntero es un dato que contiene la dirección de otro dato. `&unidades` obtiene esa dirección; en una expresión, `*cantidad` permite leer o cambiar el entero que está ahí. No confundas ese `*` con la multiplicación de `cajas * unidades_por_caja`: su significado depende de cómo se usa. Predice qué cambia con una dirección válida y qué se conserva con `NULL`.

## ¿Por qué?

C pasa argumentos por valor. Si envías un número, la función recibe una copia del número. Si envías su dirección, recibe una copia de esa dirección.

## ¿Para qué?

Un puntero permite acceder al objeto existente mientras siga vivo y la dirección sea válida.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

&unidades obtiene una dirección. En la declaración, int *cantidad dice que cantidad apunta a un int. Dentro de la función, *cantidad accede al número que vive en main. La comprobación de NULL evita tratar «sin dirección» como un dato válido.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![main: unidades = 12 → &unidades → función → +3 → unidades = 15](../assets/08-recorrido.svg)

</details>

```c
#include <stdio.h>

void sumar_unidades(int *cantidad, int adicionales)
{
    if (cantidad != NULL) {
        *cantidad += adicionales;
    }
}

int main(void)
{
    int unidades = 12;
    sumar_unidades(&unidades, 3);
    printf("Unidades: %d\n", unidades);
    sumar_unidades(NULL, 7);
    printf("Sin dirección: %d\n", unidades);
    return 0;
}
```

## ¿Cuándo usarlo?

Úsalo cuando una función debe modificar un dato que pertenece a quien la llama. Para un solo resultado sencillo, devolver el nuevo valor suele resultar más claro.

## Modificación guiada

Guarda el ejemplo como inventario.c; compílalo con `gcc -std=c17 -Wall -Wextra -pedantic inventario.c -o inventario` y ejecuta `./inventario`. Cambia 3 por 5 y vuelve a compilar.

<details>
<summary>Comprueba tu resultado</summary>

Primero aparecen 15 y 15; con el cambio, 17 y 17. La llamada con NULL no modifica nada.

</details>

## Un paso más

No guardes la dirección de una variable local para usarla después de que esa función termine. Un puntero distinto de NULL no garantiza que el objeto siga vivo. Aquí el ejercicio usa cantidades pequeñas y válidas.

**Fuente de consulta:** [WG14: borrador de C11, secciones 6.2.4 y 6.5.3.2](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Aumenta una puntuación de 6 en 2 mediante puntero y registra el valor final.

**Entregable, restricciones y aceptación:** prueba NULL sin acceso. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Define una función que deje un entero en cero mediante puntero.

**Entregable, restricciones y aceptación:** prueba 9 y cero. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Compara función que recibe entero y función que recibe dirección al sumar 3 a un contador 5.

**Entregable, restricciones y aceptación:** entrega tabla antes/después y explicación de duración. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** El argumento cambia dentro de la función pero no fuera: registra valores antes/después y tipo del parámetro. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Aumenta int puntos=10 en 3 mediante puntero y muestra resultado; prueba puntero NULL.
- En 7 días: Define limpiar y úsala con puntuaciones 8 y 0 en pruebas independientes.
- En 30 días: Una función suma 5 a una copia de contador=2 y otra a su dirección; registra ambos originales después, explica cuál usar para cambiarlo.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

## Antes de pasar al siguiente módulo

Comprueba estas capacidades: Suma y cuenta usando tamaño real sin salir del arreglo; Distingue 7 bytes + EOF de 8 bytes; Comprueba dirección o NULL sin acceso inválido.

[Evaluación del módulo 2](../EVALUACIONES-ACUMULATIVAS.md#modulo-2) · [Rúbrica acumulativa (100 puntos)](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo de este módulo](06-guarda-datos-con-arreglos-y-cadenas.md) · [Rectificación después de intentar](../practicas/evaluaciones-acumulativas-rectificacion.md#modulo-2). Intenta sin ayuda; anota pistas o solución consultadas. Puedes continuar libremente, pero si faltan requisitos esenciales vuelve al tramo de refuerzo y repite con sus nuevos datos antes de declarar autonomía.

[Continuar al capítulo 09](09-agrupa-datos-y-separa-archivos.md) después de intentar las prácticas.
