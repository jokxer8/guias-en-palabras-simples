# 13 · Prácticas intermedias: valida y organiza registros

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Prepara el terreno

**Antes de comenzar:** Capítulos 06,07,10,11; para conversión estricta, consulta la solución histórica y la sección técnica auxiliar antes del ejemplo.

**Recupera sin mirar:** Qué significa entrada inválida y por qué no se debe ordenar primero. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** `strtol` convierte texto con base 10 y puede dejar caracteres pendientes; `endptr` señala el punto donde se detuvo; `errno`/`ERANGE` detectan rango de long; rechaza texto vacío y caracteres sobrantes, valores fuera de 0–1000; ordena solo los válidos.

## Antes de seguir

Un texto como `9x` empieza con un número, pero no representa un entero completo para esta regla. Separa conversión, revisión del rango y ordenación: ningún resultado rechazado debe llegar a la lista que ordenas. Antes de programar, diseña un dato que falle en cada uno de los dos primeros pasos.

## ¿Por qué?
El taller recibe unidades en texto. Un valor con letras, negativo o fuera del intervalo no debe mezclarse con el inventario válido.

## ¿Para qué?
Convierte cantidades entre 0 y 1000. Cuenta los rechazados y ordena las cantidades válidas de menor a mayor. No supongas que todas las filas son válidas.

## Evaluación acumulativa: ejercicios originales de repaso

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Recorrido: Leer cantidad, Validar rango, Ordenar válidos](../assets/13-recorrido.svg)

</details>

### Registros de un taller

Anticipa el resultado con 12, -4, 9x, 2 y 0.

<details>
<summary>Contrasta el ejemplo previo después de anotar tu predicción</summary>

Quedan 0, 2 y 12; hay dos rechazos.

</details>

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
Esta solución trabaja con un lote en memoria; en un archivo real, primero elimina el salto de línea de cada registro y añade el número de fila a cada rechazo.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/13-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/13-rectifica-tu-solucion.md)

[Anterior](12-practicas-faciles-calcula-decide-y-repite.md) · [Siguiente](14-practicas-dificiles-construye-y-comprueba-un-inventario.md)

## Evaluación acumulativa 3.0: tres casos nuevos

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Con lote 4, texto vacío y 0, clasifica antes de ordenar.

**Entregable, restricciones y aceptación:** entrega datos originales, válidos y rechazados. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Con lote 1000,1001,-1,9x,2, entrega lista ordenada y total de rechazos..

**Entregable, restricciones y aceptación:** . Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Cambia un lote {3,3,1} a {3,3x,1}.

**Entregable, restricciones y aceptación:** entrega dos resultados, explica diferencia entre duplicados y errores, sin alterar primer registro. Registra predicción y comprobación de cada caso.

[Pistas graduales](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Un valor rechazado entra en la lista: localiza primera etapa divergente y registra la entrada original. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: rehace el reto fácil con datos distintos, sin mirar.
- En 7 días: combina la práctica intermedia con el concepto recuperado al inicio.
- En 30 días: resuelve un caso análogo al difícil, con otro contexto, y conserva la comparación.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).
