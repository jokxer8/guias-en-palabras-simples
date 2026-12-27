# Pistas · 14 · Práctica intermedia: validación de pedidos por zona/fecha

[Regresa al enunciado](../capitulos/14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md) · [Rectifica después del intento](14-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Convierte instante antes de agrupar

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué hora local es 03:59 UTC?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara medianoche con 04:00

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`CONVERT_TZ(momento,'+00:00',___)`: completa el desplazamiento local, conserva fecha y hora.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

GROUP BY fecha local

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué monto pertenece al día anterior?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa por DATE de conversión y suma

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GROUP BY DATE(CONVERT_TZ(...))

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Cambiar zona no cambia monto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué día queda cada evento con +02?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara sumas globales y grupos por ambas zonas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): CONVERT_TZ(...,'+00:00','+02:00')

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md)

Aplica DATE a la salida de CONVERT_TZ, no antes. La segunda zona usa '+02:00'. Los totales por día pueden variar, pero la suma global siempre conserva los cinco pedidos.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

</details>
