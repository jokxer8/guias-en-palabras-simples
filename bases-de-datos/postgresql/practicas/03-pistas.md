# Pistas · 03 · Tiempo, zonas e intervalos

[Regresa al enunciado](../capitulos/03-tiempo-zonas-e-intervalos.md) · [Rectifica después del intento](03-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

timestamptz conserva instante

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué hora son 23:30−04 en UTC?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Suma cuatro horas y registra fecha resultante

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ... AT TIME ZONE 'UTC'

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

INTERVAL añade duración

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuánto transcurre en 90 min?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Suma al instante, presenta zona local

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): retirada + INTERVAL '___ minutes'

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

La zona no cambia instante

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fecha local tiene el retorno?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta local y UTC del mismo valor sin duplicar préstamo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`retirada AT TIME ZONE ___` para ambas presentaciones. Decide las zonas y compara fecha/hora; no alteres el instante.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Añade 45 minutos, no 90, y devuelve solo la hora de devolución en UTC.

Suma el intervalo al instante antes de convertirlo. Usa UTC como destino, no la zona de tu computadora.

</details>
