# Pistas · 01 · Distingue la instancia y la base de datos

[Regresa al enunciado](../capitulos/01-distingue-instancia-y-base.md) · [Rectifica después del intento](01-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

SERVERPROPERTY indica instancia

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué identifica DB_NAME?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara versión y base sin ejecutar DDL

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT SERVERPROPERTY('ProductVersion'), ___();

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

Instancia puede tener varias bases

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál dato es distinto entre A/B?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara fichas y conserva versión

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): Tabla: instancia / versión / base

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

master no es el laboratorio; una base con nombre familiar en una instancia ajena tampoco lo es.

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

La ventana EXTERNO muestra misma versión y taller_lab: qué dato de la conexión difiere de LAB?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Contrasta instancia autorizada, versión y base. Si la instancia o base no coincide, detente.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto: instancia esperada ___ / observada ___; SELECT DB_NAME(); decisión ___

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Anota qué esperas que cambie y qué debe quedar igual.
2. Cambia una cosa a la vez. Compara ambas ventanas del mismo servidor, no dos instancias distintas.

</details>
