# Pistas · 03 · Fechas, texto y NULL

[Regresa al enunciado](../capitulos/03-fechas-texto-y-null.md) · [Rectifica después del intento](03-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

DATE + n suma días

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

2027-01-30 +2 cruza mes?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Presenta resultado formateado ISO

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`TO_CHAR(DATE '2027-01-30' + ___, 'YYYY-MM-DD')`: completa los días y anticipa mes y día de la salida.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

NVL cambia presentación si NULL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fecha resulta 27 febrero +3?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Combina fecha y aula sin alterar datos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT TO_CHAR(...), NVL('Aula B','sin aula') FROM DUAL

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Concatenación compone etiqueta

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué campo debe cambiar si aula es NULL?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara fecha/actividad antes y después de sustituir aula

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`NVL(CAST(NULL AS VARCHAR2(20)), ___)`: elige el texto de sustitución. Conserva las otras columnas: fecha + ___ y etiqueta concatenada; compara solo aula.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Utiliza un literal DATE y suma 3 días; enero tiene 31 días.
2. Combina el texto con espacio mediante ||.
3. Utiliza NVL con un NULL tipificado como VARCHAR2.

[Rectifica tu solución](03-rectifica-tu-solucion.md)

</details>
