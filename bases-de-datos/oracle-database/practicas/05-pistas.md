# Pistas · 05 · Combinaciones, paginación y CTE

[Regresa al enunciado](../capitulos/05-combinaciones-paginacion-y-cte.md) · [Rectifica después del intento](05-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

INNER devuelve coincidencias

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué actividad tiene inscripción?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Define dos CTE y une por actividad_id

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`INNER JOIN inscripciones i ON a.id = i.___`: identifica la clave que relaciona inscripción con actividad; decide qué columnas mostrar.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

LEFT conserva actividad sin inscripción

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué actividad no tiene pareja?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara cardinalidad por ID de actividad, incluye ausencia

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): LEFT JOIN ... ON a.id=i.actividad_id

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

OFFSET/FETCH siguen orden

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántas filas nuevas aporta otra actividad vacía?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Ordena por ambos IDs y pagina dos filas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ORDER BY a.id,i.id OFFSET ... FETCH NEXT 2 ROWS ONLY

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo 05](../capitulos/05-combinaciones-paginacion-y-cte.md) · [Capítulos](../capitulos/README.md)

Agrega UNION ALL y SELECT a cada CTE, sin modificar la condición ON. Cuenta las coincidencias y las filas izquierdas sin coincidencia. Con OFFSET 2 saltas las dos primeras.

**Resultados esperados; ejecución pendiente.**

</details>
