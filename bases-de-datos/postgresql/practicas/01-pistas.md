# Pistas · 01 · Ubícate en una sesión de psql

[Regresa al enunciado](../capitulos/01-ubicate-en-una-sesion-de-psql.md) · [Rectifica después del intento](01-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

current_database consulta contexto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué base y rol indica ficha bicicletas_lab?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee ambos valores sin cambiar conexión

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT current_database(), ___();`: elige función que devuelve el rol, no la base otra vez.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

conninfo pertenece a psql

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué diferencia hay entre rol y base en las fichas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara primero información de cliente y luego consulta

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): \conninfo en línea sola y SELECT ...

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Un contexto desconocido es riesgo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué rol aparece si la conexión es equivocada?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee contexto y contrasta con los datos aprobados

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Antes de escribir: averigua base con `___()` y rol con `___()`; anota valor esperado, observado y decisión ___. No cambies permisos.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Anota qué esperas que cambie y qué debe quedar igual.
2. Cambia una cosa a la vez. No confundas una orden de psql con la consulta que interpreta el servidor.

</details>
