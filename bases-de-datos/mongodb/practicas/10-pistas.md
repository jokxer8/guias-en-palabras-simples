# Pistas · 10 · Datos geográficos y motores de almacenamiento: panorama

[Regresa al enunciado](../capitulos/10-datos-geograficos-y-motores-de-almacenamiento.md) · [Rectifica después del intento](10-rectifica-tu-solucion.md)

Abre una pista a la vez. Los huecos ___ no son código listo para ejecutar.

## Fácil

<details><summary>Pista 1 · Recuerda</summary>

GeoJSON Point almacena primero la longitud.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué coordenada excede el alto de la zona en alguno de los puntos?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Dibuja la zona y coloca cada ID; compara interior/exterior antes del filtro.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`ubicacion:{$geoWithin:{$geometry:{type:"Polygon",coordinates:___}}}`; identifica qué lista cerrada debe ocupar el hueco.

</details>

## Intermedia

<details><summary>Pista 1 · Recuerda</summary>

El índice no cambia qué puntos cumplen un filtro.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué pares caen en la zona estrecha vertical y cuáles no?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Guarda conjuntos antes/después y después consulta índices para verificar tipo.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

`createIndex({___:"2dsphere"})`; elige el campo geométrico, no type ni _id.

</details>

## Difícil

<details><summary>Pista 1 · Recuerda</summary>

Dos números pueden ser válidos y representar el punto equivocado.

</details>

<details><summary>Pista 2 · Pregunta</summary>

¿Qué ocurre con el par de 30 si inviertes su posición?

</details>

<details><summary>Pista 3 · Comprueba</summary>

Compara identificadores aceptados entre las dos copias, no solo el número de resultados.

</details>

<details><summary>Pista 4 · Estructura parcial</summary>

Traza ID30 correcto [___,___], invertido [___,___]; aplica el contorno antes de decidir si cambia la tecnología.

</details>

