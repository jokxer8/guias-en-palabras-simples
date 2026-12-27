# Pistas · 14 · Práctica intermedia: informes multi-tabla

[Regresa al enunciado](../capitulos/14-practica-intermedia-informes-multi-tabla.md) · [Rectifica después del intento](14-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

LEFT JOIN conserva lectores

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Eva tiene cerrados?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Coloca filtro en ON y cuenta IDs reales

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): LEFT JOIN prestamos p ON l.id=p.lector_id AND p.estado=___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

HAVING filtra grupos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuántos préstamos tiene Ana y Luis?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Cuenta todos estados antes de filtrar a dos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GROUP BY l.id HAVING COUNT(p.id) ___ 2

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Conciliar requiere dos caminos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué lector quedaría omitido al filtrar WHERE?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara suma por lector y COUNT directo de abiertos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): COUNT(p.id) agrupado vs SELECT COUNT(*) FROM prestamos WHERE ...

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[← Capítulo](../capitulos/14-practica-intermedia-informes-multi-tabla.md)

Para el primer informe conserva todos los lectores y filtra el estado en ON. Para el segundo, no filtres estado; HAVING permite seleccionar grupos después de contarlos. `>=` significa mayor o igual.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

</details>
