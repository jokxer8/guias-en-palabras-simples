# Pistas · 08 · Bloques PL/SQL y variables

[Regresa al enunciado](../capitulos/08-bloques-plsql-y-variables.md) · [Rectifica después del intento](08-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

:= asigna valor a variable

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuánto subtotal da2×4?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Declara y muestra subtotal mediante DBMS_OUTPUT

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`subtotal := ___ * ___;` y una salida etiquetada. Decide qué variables representan grupos y sillas.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Extra no reemplaza subtotal

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué total resulta 3×7+2?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Conserva subtotal y usa variable total separada

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`total := subtotal ___ extra;`: decide operación y conserva el subtotal para la impresión.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Cero no elimina extras

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué total da0×4+3?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Prueba 0 y5 con mismo bloque y registra cada salida

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Imprime subtotal y total en líneas separadas; tabla: cajas ___ / subtotal ___ / extras ___ / total ___. Repite cantidad cero y cinco sin alterar las otras entradas.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Volver al capítulo](../capitulos/08-bloques-plsql-y-variables.md)

1. Declara grupos, sillas_por_grupo y reserva.
2. Calcula primero sillas de grupos y luego total.
3. Utiliza DBMS_OUTPUT y cambia solo grupos para la segunda prueba.

</details>
