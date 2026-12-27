# Pistas · 04 · Tablas, claves, restricciones y secuencias

[Regresa al enunciado](../capitulos/04-tablas-claves-restricciones-y-secuencias.md) · [Rectifica después del intento](04-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

CHECK limita dominio

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cantidad0 es válida?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Diseña PK y restricción no negativa, inserta una fila

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): CHECK (cantidad >= ___)

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

NEXTVAL genera identificador

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué IDs reales devuelve secuencia?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Inserta reservas 0 y4 y comprueba ambas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): INSERT INTO reservas VALUES(seq.NEXTVAL, ...)

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Cada restricción debe probarse por separado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué caso viola PK y cuál NOT NULL?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Intenta tres entradas inválidas en copia y coteja válidas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): INSERT ... cantidad=-1; otro ID repetido; otro actividad NULL

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Usa NEXTVAL para el identificador nuevo.
2. Confirma la fila válida antes de probar el error.
3. El identificador 1 ya existe; no le corresponde a una reserva nueva.

[Rectifica tu solución](04-rectifica-tu-solucion.md)

</details>
