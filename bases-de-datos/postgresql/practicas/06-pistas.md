# Pistas · 06 · Lee y resume atributos con JSONB

[Regresa al enunciado](../capitulos/06-lee-y-resume-atributos-jsonb.md) · [Rectifica después del intento](06-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

->> extrae texto

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué eventos tienen sensor?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Lee detalle anidado y conserva ID

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT id,detalle->'equipo'->>___ FROM eventos`: decide la clave que devuelve el tipo como texto.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

COALESCE etiqueta ausencia

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué zonas están presentes?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Agrupa por campo de zona incluyendo NULL

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): GROUP BY COALESCE(detalle->>'zona',___)

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Falta de tipo no es otro tipo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué total hay frente a sensores?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara COUNT total y filtrado

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE detalle->'equipo'->>'tipo'=___`: elige el tipo, cuenta coincidencias y contrasta contra el recuento global.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Cuenta eventos con el tipo «sensor».

**Pista:** Usa `->` para entrar a equipo y `->>` para comparar el tipo como texto.

</details>
