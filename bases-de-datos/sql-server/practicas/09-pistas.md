# Pistas · 09 · Compara lecturas y planes con un índice

[Regresa al enunciado](../capitulos/09-compara-lecturas-y-planes-con-un-indice.md) · [Rectifica después del intento](09-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Índice no cambia resultado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántos Papel hay cada 100?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Consulta SUM unidades para Papel en mil filas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE insumo=N'___'`: completa el valor del insumo y elige agregación antes de crear índice.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

IO muestra lecturas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué debe conservar misma consulta antes/después?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Ejecuta mismo filtro y registra lecturas reales

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SET STATISTICS IO ON; SELECT ... WHERE insumo=N'Papel'

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Selectividad influye plan

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué porcentaje corresponde a Tinta?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara 990 y plan observado, no fuerces índice

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ... WHERE insumo=N'Tinta'

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Enunciado](../capitulos/09-compara-lecturas-y-planes-con-un-indice.md)

Las 1000 filas tienen una unidad cada una. Resta las que ya contaste como Papel. Usa el mismo filtro cambiando su literal, sin cambiar el índice.

</details>
