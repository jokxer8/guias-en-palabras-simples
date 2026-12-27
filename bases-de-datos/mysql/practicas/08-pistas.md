# Pistas · 08 · Consulta un catálogo con vistas e índices

[Regresa al enunciado](../capitulos/08-consulta-un-catalogo-con-vistas-e-indices.md) · [Rectifica después del intento](08-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

VIEW solo expone columnas elegidas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Necesita recepción nota?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Consulta vista con id y título, coteja tres fichas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): SELECT id,titulo FROM ___ ORDER BY id

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

MATCH AGAINST busca palabras

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Portátil y Pantalla contienen repuesto?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Busca en nota original y conserva orden ID

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`WHERE MATCH(nota) AGAINST (___ IN NATURAL LANGUAGE MODE) ORDER BY ___`: decide término y orden; registra qué encuentra.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Tokenización afecta resultado

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Palabra corta está indexada?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Revisa texto, confirmación y configuración sin cambiar motor

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): Compara término largo y corto en misma consulta

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

La vista ya muestra el título. En el segundo caso, conserva la columna `nota` en `MATCH` y cambia únicamente la palabra.

 ·

</details>
