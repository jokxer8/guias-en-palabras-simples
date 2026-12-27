# Pistas · 13 · Práctica fácil: lista préstamos

[Regresa al enunciado](../capitulos/13-practica-facil-lista-prestamos.md) · [Rectifica después del intento](13-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

WHERE filtra por estado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fecha empata entre 8 y9?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra abierto y ordena fecha,id

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ... FROM reservas WHERE estado=___ ORDER BY fecha,id

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

GROUP BY resume por grupos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántas categorías de estado hay?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara conteos por estado y total

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT estado,COUNT(*) FROM reservas GROUP BY ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Complementarios cubren cuatro filas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ID aparece cerrado?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara los dos conjuntos e identifica cruces

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT ... WHERE estado='abierto'; misma consulta cerrado

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/13-practica-facil-lista-prestamos.md)

Elige las columnas necesarias y utiliza el estado como filtro. Ordenar una segunda columna solo desempata cuando coincide la primera. Cuenta todos los registros del grupo, no solo los que estás mostrando.

Intenta escribir primero tu decisión y el resultado esperado.

## Repaso de toda la ruta

S1: NULL indica dato ausente; usa IS NULL en lugar de = NULL. S2: UNION conserva valores distintos, LEFT JOIN conserva filas de la izquierda; EXISTS contesta si hay coincidencias. S3: comprueba antes y después de ROLLBACK; ROW_NUMBER permite ordenar candidatos. S4: una vista representa una consulta y un índice puede acelerar el filtro; no concedas escritura.

</details>
