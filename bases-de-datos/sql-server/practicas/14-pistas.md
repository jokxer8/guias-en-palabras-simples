# Pistas · 14 · Práctica intermedia: reporte de movimientos

[Regresa al enunciado](../capitulos/14-practica-intermedia-reporte-de-movimientos.md) · [Rectifica después del intento](14-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

LEFT JOIN conserva piezas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Soporte tiene movimientos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Suma signo por pieza y usa cero para informe sin datos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`COALESCE(SUM(m.unidades), ___)`: completa valor mostrado si faltan movimientos, conserva la pieza mediante la combinación apropiada.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

CASE separa signos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué entradas/salidas tiene fusible?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa ambas sumas y conserva sin movimientos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SUM(CASE WHEN unidades ___ 0 THEN unidades ELSE 0 END)`: decide signo y repite separadamente para salidas.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Neto cero puede tener actividad

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cómo distinguir fusible de soporte?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta IDs reales y compara netos con suma global

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Contrasta `COUNT(m.___)` y `SUM(m.___)`. Decide cómo distinguir ausencia de movimientos de suma neta cero.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/14-practica-intermedia-reporte-de-movimientos.md)

No confundas el neto con la suma de salidas. El CASE de salida transforma -4 en 4; LEFT JOIN conserva tornillo y COALESCE le da saldo neto cero.

Anota las decisiones y la predicción antes de consultar la [solución](14-rectifica-tu-solucion.md).

</details>
