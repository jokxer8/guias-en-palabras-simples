# 04 · Repite tareas con bucles y revisa sus límites

[Anterior](03-toma-decisiones-con-if-y-else.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](05-divide-el-programa-en-funciones.md)

Un almacén imprime una etiqueta por caja. Para tres cajas necesita las etiquetas 1, 2 y 3, sin una cuarta.

## Prepara el terreno

**Antes de comenzar:** Capítulo 03, comparación y rama; compila en carpeta propia.

**Recupera sin mirar:** Recupera el if y explica qué cambia al revisar una condición varias veces. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** En for los puntos y coma separan inicio, condición y avance; `++` incrementa en uno; la condición se revisa antes de cada vuelta; fuera de llaves la instrucción no se repite.

## Antes de seguir

Lee `for` como «empieza aquí; sigue si esto se cumple; avanza al terminar». Igual que el `if` anterior, la condición decide qué bloque se ejecuta; la diferencia es que aquí se vuelve a preguntar. `++caja` suma uno. Dibuja la vuelta de la caja 3 y la comprobación que evita imprimir la 4.

## ¿Por qué?

Un bucle reúne el inicio, el límite y el avance; puedes comprobarlos por separado.

## ¿Para qué?

Sirve para recorrer una cantidad conocida sin duplicar instrucciones.

## Ejemplo guiado: predice, ejecuta y analiza

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

Lee `for` de izquierda a derecha: inicia `caja` en 1, repite mientras `caja <= cajas` y suma uno al acabar la vuelta. `Fin` está fuera del bloque, así que también aparece con cero cajas.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Recorrido de ejemplo: 3 cajas; Etiqueta 1 → 2 → 3; Fin.](../assets/04-recorrido.svg)

</details>

Guárdalo como `main.c`. En la misma carpeta, compila con `gcc -std=c17 -Wall -Wextra -pedantic main.c -o ejemplo` y ejecuta `./ejemplo`.

```c
#include <stdio.h>

int main(void) {
    const int cajas = 3;
    for (int caja = 1; caja <= cajas; ++caja) {
        printf("Etiqueta %d\n", caja);
    }
    puts("Fin");
    return 0;
}
```

## ¿Cuándo usarlo?

Úsalo cuando conoces el número de repeticiones. Aquí `cajas` se mantiene pequeño y no negativo para concentrar la práctica en los límites.

## Modificación guiada

Prueba `cajas` con 0, 1 y 3. Cuenta las líneas de etiquetas sin contar `Fin`.

<details>
<summary>Comprueba después de probar</summary>

**Comprueba:** Deben salir 0, 1 y 3 etiquetas respectivamente. `Fin` aparece una vez en todos los casos.

</details>

## Un paso más

Un código de etiqueta puede comenzar en 1. Los índices de arreglos, en cambio, empiezan en 0: no reutilices el mismo límite por costumbre.

**Para consultar:** [Borrador público del estándar C, §6.8.5](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf)

## Resuelve sin copiar

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Numerar tres asientos desde 1.

**Entregable, restricciones y aceptación:** entrega salida para tres y cero asientos, un mensaje final en ambos. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Un taller revisa cajas 1 a 5 y marca 3 en adelante como inspección especial.

**Entregable, restricciones y aceptación:** prueba 2 y 5 cajas. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Un contador de visitas suma 2 por cada jornada y debe informar total una sola vez.

**Entregable, restricciones y aceptación:** prueba 0,1,4 jornadas; registra acumulación y salida. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Se imprime una línea de más o falta una; anota índice inicial, condición y avance de cada vuelta. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Numera 4 mesas de 1 a 4 y repite con 0; conserva el aviso final.
- En 7 días: Revisa cuatro cajas desde 1; etiqueta especial a partir de 2 y compara con una sola caja.
- En 30 días: Una colecta registra 3 personas por turno durante 0,1,5 turnos; muestra solo el total final, comprueba que un error de una vuelta no pase.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Continuar al capítulo 05](05-divide-el-programa-en-funciones.md) después de intentar las prácticas.
