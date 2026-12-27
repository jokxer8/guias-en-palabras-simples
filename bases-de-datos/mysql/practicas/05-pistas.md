# Pistas · 05 · Da de alta, corrige y retira filas con control

[Regresa al enunciado](../capitulos/05-cambia-filas-y-verifica.md) · [Rectifica después del intento](05-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

ROLLBACK revierte lo pendiente

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué unidades tiene id22 antes?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee, cambia a5 con filtro id y revierte

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): START TRANSACTION; UPDATE guia_prestamos SET unidades=___ WHERE id=22

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

COMMIT confirma

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué identificador estamos agregando?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Inserta 24 y verifica tras confirmar

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): INSERT INTO guia_prestamos VALUES(24,'Guía',1); ___

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Id99 no coincide

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filas deben permanecer después?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Prueba supresión de inexistente y21 por separado, revierte

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): DELETE FROM guia_prestamos WHERE id=___

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

En ese mismo esquema agrega solo el registro 24, Guía, 1 y consérvalo.

**Pista:** Inicia una transacción con un INSERT; verifica el ID antes de confirmar.

</details>
