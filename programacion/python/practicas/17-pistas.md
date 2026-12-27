# 17 · Pistas por reto

[← Volver a las prácticas](../capitulos/17-practicas-intermedias.md)

Abre una pista por vez y vuelve a intentar la actividad antes de abrir la siguiente. Registra el nivel de ayuda.

## Reto 1

<details><summary>Pista 1 · Recuerda</summary>

La función recibe textos y devuelve total de minutos positivos y cantidad de inválidos; int puede fallar.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué pasa si una vuelta contiene texto no convertible?

</details>

<details><summary>Pista 3 · Organiza</summary>

Sigue los acumuladores con 20 y 15 antes de llegar a tres, -5 y 0; verifica qué datos cuentan como rechazo.

</details>

<details><summary>Pista 4 · Estructura</summary>

Inicializa dos contadores antes del `for`. Dentro usa `try: ...` y `except ValueError: ...`; completa la ruta de conversión y decide en qué casos se actualiza cada contador y qué hacer con esa vuelta.

</details>


## Reto 2

<details><summary>Pista 1 · Recuerda</summary>

strip quita los espacios extremos; lower unifica mayúsculas y minúsculas; no cambies la lista original.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Cuándo dos categorías representan la misma clave?

</details>

<details><summary>Pista 3 · Organiza</summary>

Transforma Papel, papel y TINTA en una variable nueva por vuelta; antes de aumentar, pregunta si la clave normalizada ya existe.

</details>

<details><summary>Pista 4 · Estructura</summary>

En cada vuelta crea una clave transformada; completa `conteos[clave] = conteos.get(clave, ___) + ___`. Decide cuándo actualizarla y cómo contar entradas que no representan categorías, sin modificar la lista.

</details>


## Reto 3

<details><summary>Pista 1 · Recuerda</summary>

Cada línea de pedidos.txt es texto; una lectura que falla no tiene un total confiable.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué diferencia hay entre archivo vacío y archivo ausente?

</details>

<details><summary>Pista 3 · Organiza</summary>

Separa archivo con 3, cinco, 2, 0 de archivo vacío y ausente; prepara los tres contadores en la función de revisión.

</details>

<details><summary>Pista 4 · Estructura</summary>

Dibuja una función que devuelve tres contadores. Fuera de ella prepara `try: ...`, `except OSError: ...` y `else: ...`. Decide qué instrucciones pertenecen a cada bloque para no mostrar un resultado inexistente.

</details>


[Rectifica tu solución](17-rectifica-tu-solucion.md)
