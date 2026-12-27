# Pistas · 03 · Consulta, ordena y pagina un catálogo

[Regresa al enunciado](../capitulos/03-consulta-ordena-y-pagina.md) · [Rectifica después del intento](03-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

LIKE compara patrones

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál té empieza por te con colación ai_ci?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra y ordena precio/id antes de cortar

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE `order` LIKE 'te%' ORDER BY precio,id LIMIT ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

OFFSET salta filas ordenadas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué IDs ya aparecieron en primera página?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Conserva el mismo orden y mueve offset a2

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): LIMIT 2 OFFSET ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Precio empatado requiere ID

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué tés coinciden hasta105?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Aplica ambos filtros antes de paginar

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE `order` LIKE 'te%' AND precio ___ 105

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Usa LIMIT 1 y omite la primera fila. No omitas el desempate por id.

</details>
