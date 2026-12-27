# Pistas · 05 · Separa el esquema, las claves y la numeración

[Regresa al enunciado](../capitulos/05-esquemas-claves-y-numeracion.md) · [Rectifica después del intento](05-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

IDENTITY identifica fila independiente

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué dato no se escribe a mano?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Diseña ID automático y comprobante único

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Estructura: `id int ___ PRIMARY KEY, comprobante int NOT NULL ___`. Decide cómo generar el ID y exigir comprobante único.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

SEQUENCE suministra valor

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué dos comprobantes de secuencia2000?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Representa dos NEXT VALUE FOR sin exigir continuidad después de fallos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): CREATE SEQUENCE ... AS int START WITH ___ INCREMENT BY 1

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Unicidad y secuencia son cosas distintas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué pasa al intentar comprobante repetido?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Comprueba restricción y rollback en copia ficticia

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`GROUP BY comprobante HAVING COUNT(*) ___ 1`: elige el operador de duplicados; añade por separado un intento de inserción repetida y una reversión.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Antes de ROLLBACK, consulta si hay comprobantes repetidos. No insertes un duplicado en este bloque.

**Pista:** Agrupa por comprobante y muestra grupos con más de un uso.

</details>
