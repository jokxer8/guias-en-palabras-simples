# Pistas · 11 · Respalda y restaura una copia

[Regresa al enunciado](../capitulos/11-respalda-y-restaura-una-copia.md) · [Rectifica después del intento](11-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

Respaldo no es restauración

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fuente y destino son nuevos?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Elige archivo no existente y conserva origen

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): mysqldump -u usuario -p origen > archivo-nuevo.sql

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

SHOW CREATE TABLE confirma definición

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filas deberían coincidir?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee ambas bases por ID, compara columnas y claves

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT ___,___ FROM equipos ORDER BY ___`: decide columnas y criterio estable; contrasta también las definiciones, no solo un conteo.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Copia es estado de un momento

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué base recibe equipo4 tras restaurar?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Comprueba 4 vs3 filas y alcance de usuarios

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): Tabla: origen después / destino / limitación

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Anota primero lo que esperas observar.
2. Un archivo de volcado representa el momento de la exportación, no una sincronización.

</details>
