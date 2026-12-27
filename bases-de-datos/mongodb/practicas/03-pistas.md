# Pistas · 03 · Filtra documentos y proyecta campos

[Regresa al enunciado](../capitulos/03-filtra-documentos-y-proyecta-campos.md) · [Rectifica después del intento](03-rectifica-tu-solucion.md)

Abre una sola ayuda, intenta y registra si necesitaste otra. La última contiene una estructura parcial; no la copies sin completar tus decisiones. Los marcadores ___ o ... indican piezas que debes completar, no texto que se ejecuta.

## Fácil

<details><summary>Pista 1 · Recuerda la regla</summary>

$gte incluye límite

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué fichas llegan a cien páginas?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Filtra por páginas y proyecta solo título

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Modelo incompleto (adáptalo al caso): db.libros.find({paginas: {$gte: ___}},{titulo:1,_id:0})

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda la regla</summary>

$lt excluye extremo

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Las fichas de 50 y 100 páginas están disponibles; la de 120 no lo está. ¿Por qué el rango por sí solo no basta?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Combina disponibilidad y rango semiabierto

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Construye el objeto con `$gte: ___` y `$lt: ___`, y agrega por separado el requisito de disponibilidad. Escoge los límites de la ficha.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda la regla</summary>

Proyección no modifica documento

</details>

<details><summary>Pista 2 · Pregunta orientadora</summary>

Qué filtro no encuentra nada?

</details>

<details><summary>Pista 3 · Organiza la comprobación</summary>

Compara filtro con consulta completa de cuatro fichas

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`find({paginas:{$gte: ___,$lt: ___}, disponible: ___},{titulo:1,_id:0})`: completa los límites, luego cambia solo el criterio de páginas para la prueba sin coincidencias.

</details>

<details><summary>Ayuda de la actividad guiada original (no sustituye los retos)</summary>

1. Combina los límites con $gte y $lt dentro del mismo campo.
2. En la proyección incluye los dos campos y excluye _id.
3. Usa la consulta sin filtro para verificar el total.

[Rectifica tu solución](03-rectifica-tu-solucion.md)

</details>
