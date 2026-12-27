# Pistas · 07 · Convierte JSON y XML en filas

[Regresa al enunciado](../capitulos/07-convierte-json-y-xml-en-filas.md) · [Rectifica después del intento](07-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

OPENJSON convierte lista en filas

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué campo es monto?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Mapea id y total a tipos numéricos

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`OPENJSON(@json) WITH(id int '$.___', total decimal(8,2) '$.___')`: elige las claves según la ficha y comprueba la suma.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

nodes recorre elementos XML

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué tres filas coinciden con JSON?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Obtén atributos/valores y coteja suma20

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): ...nodes(...) AS x(n); n.value(...,'decimal(8,2)')

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Igual número de filas no prueba valores

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué ID cambia de7 a9?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara por ID y monto, registra totales diferentes

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): Tabla ID / monto JSON / XML / diferencia

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

Calcula el total del ejemplo JSON y compáralo con la suma esperada.

**Pista:** Reemplaza la lista de columnas por SUM(total) y quita ORDER BY id.

</details>
