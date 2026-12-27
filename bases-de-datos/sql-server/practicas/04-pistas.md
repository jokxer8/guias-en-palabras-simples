# Pistas · 04 · Guarda una fecha y clasifica un plazo

[Regresa al enunciado](../capitulos/04-variables-fechas-y-decisiones.md) · [Rectifica después del intento](04-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

DATEADD suma plazo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué día resulta 20 +2?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Registra recepción y fecha de vencimiento

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`DATEADD(day,___,@recepcion)`: completa plazo y anticipa cuándo vence.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

CASE distingue condiciones

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué etiqueta merece el 22 exacto?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Clasifica control21,22,23 por comparación con fecha

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): CASE WHEN control>vence THEN ... WHEN control=vence THEN ... ELSE ... END

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Igualdad no es mayor

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué caso detectaría usar >= como vencido?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Prueba antes/día exacto/después

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): tabla: 21/22/23, fecha y etiqueta

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Cambia el control al día exacto y al día anterior, sin cambiar la recepción.

**Pista:** Cambia solo el tercer argumento de DATEFROMPARTS de @control.

</details>
