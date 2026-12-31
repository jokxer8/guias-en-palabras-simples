# Pistas · 15 · Práctica fácil: consulta un catálogo

[Regresa al enunciado](../capitulos/15-practica-facil-consulta-un-catalogo.md) · [Rectifica después del intento](15-rectifica-tu-solucion.md)

Abre una pista a la vez y registra la última que necesitaste.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

Compara números y no textos.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué IDs están justo en el límite y por encima?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Separa filtro de campos; ambos se pasan a find.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Filtro: {stock: {$gte: ___}}; proyección: {_id: 1, nombre: ___}.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

El identificador distingue dos estados iguales.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué campo quieres cambiar y cuál conservar?

</details>

<details><summary>Pista 3 · Comprueba</summary>

No actives upsert para corregir un registro existente.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

db.prestamos.updateOne({_id: ___},{$set:{estado: ___}})

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

Actualizar un campo conserva identidad.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Cuál registro cambia pese a que hay dos aulas A?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Compara inventario antes y después; consulta el conjunto por aula.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

updateOne({_id: ___},{$set:{aula:'C'}}); find({aula: ___},{_id:1})

</details>
