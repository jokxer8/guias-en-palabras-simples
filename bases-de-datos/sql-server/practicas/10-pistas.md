# Pistas · 10 · Agrupa cambios con una transacción

[Regresa al enunciado](../capitulos/10-agrupa-cambios-con-una-transaccion.md) · [Rectifica después del intento](10-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Transacción conserva cambios pendientes

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué cantidades resultan mover1?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee A5 B3, resta 1 a A y suma a B

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): BEGIN TRANSACTION; UPDATE ... SET cajas=cajas-1 WHERE id=1

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

ROLLBACK vuelve al estado confirmado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué valor inicial debe recuperarse?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee filas y ejecuta rollback

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ROLLBACK; SELECT ... ORDER BY id

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Suma global no muestra distribución

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa al mover dos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara tres estados y total ocho, detecta cambios equivocados

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): UPDATE ... cajas=cajas-2 WHERE id=1; otro +2 para2

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/10-agrupa-cambios-con-una-transaccion.md)

Cambia ambos ajustes al mismo importe. Para la ejecución confirmada, cambia ROLLBACK por COMMIT.

Anota tu predicción antes de consultar la [solución](10-rectifica-tu-solucion.md).

</details>
