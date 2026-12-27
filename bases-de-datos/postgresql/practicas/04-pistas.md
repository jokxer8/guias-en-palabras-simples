# Pistas · 04 · Crea una tabla y reconoce datos ausentes

[Regresa al enunciado](../capitulos/04-tablas-texto-y-null.md) · [Rectifica después del intento](04-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

btrim recorta extremos

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué queda de ' Sol '?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Presenta original y recortado para cuatro filas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`SELECT id,nombre,___(nombre) FROM solicitudes`: elige la función que recorta espacios sin escribir.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

NULLIF transforma texto vacío en NULL

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filas se muestran sin nombre?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Conserva IS NULL de original además de texto mostrado

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): COALESCE(NULLIF(btrim(nombre),''),___)

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

NULL de origen no es espacios

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Cuál ID realmente era NULL?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara dos listados y conserva cuatro filas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE nombre IS NULL` frente a `WHERE NULLIF(btrim(nombre),'') IS ___`: completa el segundo predicado y decide qué filas se solapan.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Lista solo los ID cuyo texto no tiene información después del recorte.

**Pista:** Convierte el texto vacío en nulo y usa IS NULL.

</details>
