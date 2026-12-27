# Rectifica tu solución · Capítulo 06

[Volver al capítulo](../capitulos/06-revierte-un-cambio-ya-registrado.md)

Consulta después de intentar. Las comprobaciones descritas son resultados modelo; no representan ejecución individual.

## Fácil · reconoce

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Commit original y reversión en historial; línea errónea ya no está en archivo, status limpio. Si borraste historial, no hiciste una reversión. Repite con «Día inválido».

</details>

## Intermedia · transfiere

<details>
<summary>Ver razonamiento, error y comprobación</summary>

Primer cambio queda invertido y segundo conserva su efecto si no se solapan. Revert HEAD quitaría segundo y falla objetivo. Repite con una nota y un horario.

</details>

## Difícil · decide

<details>
<summary>Ver razonamiento, error y comprobación</summary>

No se puede garantizar reversión limpia si el texto ya cambió; comprueba estado y contenido acordado; no sobreescribas trabajo posterior. Repite línea «Sala A»→B→C.

</details>
