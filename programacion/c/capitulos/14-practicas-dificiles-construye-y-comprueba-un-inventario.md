# 14 · Prácticas difíciles: construye y comprueba un inventario

[Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Prepara el terreno

**Antes de comenzar:** Capítulos 05,08,09,11,13; entorno desechable y datos pequeños.

**Recupera sin mirar:** Recupera suma de movimientos y diferencia entre copia y original. Escribe tu respuesta antes de avanzar.

**Piezas que debes reconocer:** Lote es grupo que se acepta completo; candidato es copia separada; validar índice y cantidad antes de actualizar, preservar original, wx evita sobrescribir y cerrar/verificar antes de declarar éxito.

## Puente: copia y actualización segura de una lista pequeña

No necesitas una función nueva para copiar dos cantidades: con `int temporal[2]={original[0], original[1]};` reservas otra lista e inicializas con los dos datos. Si cambias `temporal[0]` a 2, `original[0]` conserva su valor. Para el caso general puedes recorrer posiciones en el rango permitido. La rectificación muestra además `memcpy` (herramienta auxiliar de string.h): copia bytes de un objeto válido hacia otro de tamaño suficiente y no superpuesto. Para este ejercicio puedes elegir el bucle o copia explícita sin utilizar copia por bytes ni punteros genéricos. Comprueba primero con original {3,4} y temporal {3,4}; cambia solo el primero de la copia y explica qué sucede.

## Antes de seguir

El **lote** es el grupo de movimientos que se acepta o rechaza completo. La copia temporal permite probarlos sin modificar el original; el archivo candidato guarda el resultado aparte. Imagina que el primer movimiento funciona y el segundo falla: anota cómo demostrarás que no se aplicó ninguno al original.

## ¿Por qué?
Una salida de stock no puede dejar cantidades negativas ni alterar la copia anterior de trabajo.

## ¿Para qué?
Aplica movimientos a una copia temporal en memoria. Si falla alguno, no publiques el resultado. Genera un archivo candidato distinto del original y comprueba su contenido antes de sustituir nada.

## Evaluación acumulativa: ejercicios originales de repaso

Anota primero qué esperas observar y por qué. Lee las instrucciones como un recorrido, no como un ejercicio de memoria; después contrasta lo observado con tu predicción.

<details>
<summary>Recorrido visual: abre después de anticipar el resultado</summary>

![Recorrido: Copiar el stock, Validar movimientos, Leer el candidato](../assets/14-recorrido.svg)

</details>

### Movimientos de inventario

Se parte de {7, 4}. Anticipa el resultado de mover -3 al primero y +2 al segundo, y el del lote alternativo con -8.

<details>
<summary>Contrasta el ejemplo previo</summary>

El primero produce {4, 6}; el alternativo rechaza el lote entero.

</details>

Antes de programar, escribe las entradas y el resultado que esperas. Después ejecuta la solución con datos de prueba. Cambia una entrada y anticipa qué debe ocurrir sin alterar el caso original.

## ¿Cuándo usarlo?
Ejecuta en una carpeta desechable. El modo wx exige que el candidato no exista. No se instala como inventario definitivo ni se garantiza durabilidad ante un corte. Si una escritura falla, descarta el candidato incompleto después de inspeccionarlo.

### Comprueba tu trabajo

- [Pistas, sin ver la respuesta](../practicas/14-pistas.md)
- [Rectifica tu solución con una implementación y sus controles](../practicas/14-rectifica-tu-solucion.md)

[Anterior](13-practicas-intermedias-valida-y-organiza-registros.md) · [Volver a Programación](../../README.md)

## Evaluación acumulativa 3.0: tres casos nuevos

Registra una predicción para cada caso. Entrega los resultados y la explicación de la decisión; usa solo las herramientas y las piezas ya explicadas. Si no puedes ejecutar, distingue lo que escribiste de lo que queda por comprobar.

### Fácil

**Situación y objetivo:** Con stock {5,2}, aplica -2 al primero y +1 al segundo.

**Entregable, restricciones y aceptación:** entrega estado original y temporal. Registra predicción y comprobación de cada caso.

### Intermedia

**Situación y objetivo:** Con stock {4,2}, prueba -1 al primero y -3 al segundo.

**Entregable, restricciones y aceptación:** entrega evidencia de rechazo del lote y candidato ausente. Registra predicción y comprobación de cada caso.

### Difícil

**Situación y objetivo:** Prepara stock {8,3}, lote válido {-2 al primer producto,+2 al segundo}, y prueba repetición con candidato existente conteniendo "TEST". Entrega archivos y tabla de estados.

**Entrega:** Registra los casos solicitados por separado, sus predicciones y resultados.

[Pistas graduales](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

## Comprueba tu autonomía

**Diagnóstico:** Un candidato no coincide con el lote: contrasta estado antes, temporal y original sin reemplazar archivos. Formula dos hipótesis, revisa el mensaje o el dato real, cambia una sola cosa y repite. No uses una solución previa como evidencia de autonomía.

- Al cerrar: explica en tus propias palabras la primera decisión y qué dato haría variar el resultado. Anota qué ayuda necesitaste: ninguna, una pista, varias, solución o repetición.
- En 24 h: Con original [6,2] simula -1 al primero y +2 al segundo, verifica que origen no cambia.
- En 7 días: Desde [4,3] mueve -2 al primero y -4 al segundo; rechaza todo y verifica origen.
- En 30 días: Con original [9,1] prueba -2 y +3 en candidato; ejecuta luego con destino preexistente «FIJO», conserva ambos originales.

**Estado:** revisión editorial y técnica de los nuevos enunciados; ejecución y validación pedagógica de las nuevas actividades pendientes salvo evidencia separada. Los resultados previos se conservan como antecedentes, no certifican esta ampliación.

**Fuente de consulta:** [Manual oficial GCC, opciones de compilación](https://gcc.gnu.org/onlinedocs/gcc/Overall-Options.html) · [WG14, borrador público C11 n1570; conceptos aplicables a C17](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf).

**Autoevaluación formativa (0–4):** 0 aún no resuelvo; 1 consulté solución; 2 necesité pistas; 3 resuelvo sin ayuda; 4 además explico y adapto. Si falta el entorno, registra la ejecución como pendiente por separado.

[Volver al índice de la guía](README.md).
