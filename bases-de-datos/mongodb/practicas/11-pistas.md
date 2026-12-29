# Pistas · 11 · Conecta una aplicación y distingue resultados

[Regresa al enunciado](../capitulos/11-conecta-una-aplicacion-y-distingue-resultados.md) · [Rectifica después del intento](11-rectifica-tu-solucion.md)

Abre una pista a la vez.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

La ausencia de documento es distinta del campo unidades.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Cuál ID no fue insertado?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Compara el diccionario del ID 4 con None.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

doc = coleccion.find_one({"_id": ___}); if doc is ___: ...

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

Ping y lectura son operaciones diferentes.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué ocurrió tras el ping en el cuarto intento?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Anota una fila por solicitud: dato, ausencia o error.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

try: ...; except PyMongoError: print(___)

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

Una etiqueta errónea puede ocultar un fallo.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Cuál de los tres resultados sería idéntico si ausencia se convierte en cero?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Prueba las reglas por separado con ID 21 y 23.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

if doc is ___: ... else: ...; el error se trata fuera de esa comparación.

</details>
