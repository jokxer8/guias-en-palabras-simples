# Pistas · 07 · Pregunta si existe una fila relacionada

[Regresa al enunciado](../capitulos/07-pregunta-si-existe-una-fila.md) · [Rectifica después del intento](07-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

EXISTS pregunta por presencia

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué campo vincula solicitud y equipo?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Comprueba cerradas dentro de subconsulta por cada equipo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE EXISTS(SELECT 1 FROM solicitudes s WHERE s.equipo_id=e.id AND s.estado=___)

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

NOT EXISTS descarta el caso que coincide

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Un equipo con cerrada y sin abierta debe aparecer?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Revisa biblioteca y Lab aun con cerradas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): WHERE NOT EXISTS (... estado='abierta')

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Dos condiciones por separado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué equipo satisface abierta y cerrada?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Prueba un EXISTS por estado y contrasta con no abierta

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE EXISTS(... estado=___) AND EXISTS(... estado=___)`: completa en cada subconsulta la condición de enlace y un estado distinto. Explica si un equipo sin abiertas cumple ambas.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Busca solo los equipos que no tienen ninguna solicitud.

**Pista:** Quita el filtro de estado de la subconsulta con NOT EXISTS.

</details>
