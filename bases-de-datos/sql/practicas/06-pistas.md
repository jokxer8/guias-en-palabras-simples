# Pistas · 06 · Relaciona tablas sin perder filas

[Regresa al enunciado](../capitulos/06-relaciona-tablas-sin-perder-filas.md) · [Rectifica después del intento](06-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

INNER exige pareja

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Lab tiene alguna solicitud?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Une id equipo a clave equipo_id en solicitud

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): FROM equipos e INNER JOIN solicitudes s ON e.id=s.___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

LEFT conserva izquierda

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Dónde filtrar estado para no perder Lab?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta únicamente IDs reales de solicitudes abiertas por equipo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`LEFT JOIN solicitudes s ON e.id=s.equipo_id AND s.estado=___`: elige estado y cuenta usando una columna del lado derecho que pueda faltar.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

COUNT(*) cuenta fila de relleno

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Lab debería contar cero o uno?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara cuenta de cinco solicitudes y sumas por cada equipo

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): COUNT(s.___) frente COUNT(*)

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Cuenta solo solicitudes abiertas, sin perder los equipos con cero.

**Pista:** Pon el filtro de estado en ON. WHERE lo aplicaría después del cruce y descartaría las filas sin coincidencia.

</details>
