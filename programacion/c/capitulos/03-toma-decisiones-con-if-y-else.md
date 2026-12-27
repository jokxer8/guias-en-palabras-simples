# 03 · Toma decisiones con if y else

[Anterior](02-guarda-numeros-y-muestra-un-total.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](04-repite-tareas-y-revisa-sus-limites.md)

El inventario necesita avisar al llegar a tres unidades, no solo después de bajar a dos.

## Prepara el terreno

**Antes de comenzar:** Capítulo 02, enteros y salida de pantalla; sin lectura del teclado todavía.

**Recupera sin mirar:** Calcula una cantidad y distingue verdadero de falso al compararla con 3. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** `const` impide modificar la variable tras inicializarla; `==` pregunta si dos valores son iguales (no los asigna). Las llaves agrupan instrucciones de una misma rama. `puts("texto")` muestra el texto y añade un salto de línea; lo usamos aquí para un mensaje sin números.

| Comparación | Pregunta que hace | Si ambas cantidades son 3 |
|---|---|---|
| `<` | Es menor? | Falso |
| `<=` | Es menor o igual? | Verdadero |
| `>` | Es mayor? | Falso |
| `>=` | Es mayor o igual? | Verdadero |

Por eso `3 > 3` y `3 < 3` son ambas falsas. En C la condición verdadera selecciona la primera rama; si es falsa, se ejecuta la otra. En el ejemplo se fija un mínimo; en una caja hay una capacidad máxima y no se puede aplicar sin pensar la misma regla.

## Antes de seguir

`if` pregunta si la condición es verdadera. `else` ofrece el otro camino sin volver a comparar. Las llaves `{ }` delimitan cada bloque. Antes de compilar, predice qué mensaje darán dos, tres y cuatro unidades; decir por qué tres activa el aviso demuestra que entendiste `<=`.

## ¿Por qué?

Una condición deja escrita la regla exacta y evita decidir a mano cada vez.

## ¿Para qué?

Sirve para mostrar un aviso solo si se cumple una regla de existencias.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

`if` abre el bloque que se ejecuta si la comparación es verdadera; `else` cubre los demás casos. `<=` significa «menor o igual», de modo que incluye exactamente tres.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Recorrido de ejemplo: 3 unidades; 3 ≤ 3: verdadero; Reponer.](../assets/03-recorrido.svg)

</details>

Guárdalo como `main.c`. En la misma carpeta, compila con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo`.

```c
#include <stdio.h>

int main(void) {
    const int unidades = 3;
    const int minimo = 3;

    if (unidades <= minimo) {
        puts("Reponer");
    } else {
        puts("Existencias suficientes");
    }
    return 0;
}
```

## ¿Cuándo usarlo?

Úsalo para elegir entre dos caminos a partir de un dato. Aquí probamos valores escritos en el código; la lectura de texto llega más adelante.

## Modificación guiada

Cambia `unidades` a 2, 3 y 4. Compila de nuevo antes de cada prueba.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba:** Con 2 o 3 imprime `Reponer`; con 4 imprime `Existencias suficientes`.

</details>

## Un paso más

Si cambias `<=` por `<`, el 3 cae en el otro camino. Probar el límite detecta esa diferencia.

**Para consultar:** [Borrador público del estándar C, §6.8.4](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Comparar temperatura ficticia con umbral 18: avisa si es menor o igual.

**Entregable, restricciones y aceptación:** entrega tres ejecuciones con 17,18,19. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Una caja tiene capacidad 12: decide si aún cabe algo.

**Entregable, restricciones y aceptación:** entrega decisiones para 11,12 y 13, sin aceptar una caja llena. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Descuento al superar 40, no al alcanzar 40.

**Entregable, restricciones y aceptación:** elabora una tabla con 39,40,41 y un código que muestre la decisión, explica por qué el límite es diferente de una reposición. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Una regla emite un aviso que no coincide con el límite: registra los valores inferior, igual y superior, y localiza el primer caso divergente. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Decide si 9, 10 y 11 cumplen un mínimo 10.
- En 7 días: En una caja de 16 plazas prueba ocupaciones 15,16,17; muestra si cabe otra.
- En 30 días: una tienda ofrece envío gratuito solo cuando una compra **supera** 90 pesos. El programa de abajo falla en algún caso. Predice, compila y prueba 89, 90 y 91; modifica una comparación sin cambiar precios ni textos. Explica por qué el mínimo para un aviso de reposición no es la misma regla que la de un beneficio exclusivo. Consulta [la rectificación separada](../practicas/03-rectifica-tu-solucion.md#repaso-de-envío) después de intentar.

~~~c
#include <stdio.h>
int main(void) {
    int compra = 89;
    if (compra >= 90) puts("Envío gratuito");
    else puts("Envío normal");
    return 0;
}
~~~

Cambia el valor inicial para cada caso, recompila y registra la salida. No supongas que el programa impreso es correcto.


**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 04](04-repite-tareas-y-revisa-sus-limites.md) después de intentar las prácticas.
