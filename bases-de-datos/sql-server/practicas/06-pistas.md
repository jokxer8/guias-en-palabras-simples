# Pistas · 06 · Combina filas y resume por área

[Regresa al enunciado](../capitulos/06-combina-filas-y-resume-por-area.md) · [Rectifica después del intento](06-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

LEFT JOIN conserva áreas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué área no tiene ticket?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta ID del ticket por área, incluido Archivo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): COUNT(t.id) ... GROUP BY a.id,a.nombre

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

CASE clasifica por contador

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué etiqueta tiene Archivo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Añade CASE sobre COUNT de ticket real

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): CASE WHEN COUNT(t.id)=0 THEN N'Sin casos' ELSE ... END

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT(*) cuenta fila sintética

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántos tickets reales hay?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Coteja suma de grupos con cuatro tickets

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT COUNT(*) FROM tickets; COUNT(t.id) en LEFT JOIN

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Devuelve solo las áreas sin casos.

**Pista:** No pongas `COUNT` en WHERE. Filtra después de agrupar.

</details>
