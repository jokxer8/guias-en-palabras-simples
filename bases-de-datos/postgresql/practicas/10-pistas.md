# Pistas · 10 · Limita un rol a los datos que necesita

[Regresa al enunciado](../capitulos/10-limita-un-rol-a-los-datos-que-necesita.md) · [Rectifica después del intento](10-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Permiso de columna reduce alcance

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué campo no debe leer el rol?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Otorga acceso a título solamente en papel

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GRANT SELECT(titulo) ON TABLE ... TO ___

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Permisos independientes

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué segunda columna autorizada se añade?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Prueba lectura de dos columnas y denegación de contacto

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GRANT SELECT(codigo) ON ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

No evaluar desde administrador

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cómo confirmas identidad y fin de permiso?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Desde rol limitado verifica contacto en transacción separada y revierte

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SET ROLE ...; SELECT contacto ...; ROLLBACK

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

[Capítulo](../capitulos/10-limita-un-rol-a-los-datos-que-necesita.md)

Concede únicamente `SELECT (actividad)` y prueba cada columna en ejecuciones separadas.

Anota tu predicción antes de consultar la [solución](10-rectifica-tu-solucion.md).

</details>
