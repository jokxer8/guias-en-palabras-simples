# Pistas · Python 04

[← Volver a la práctica](../capitulos/04-toma-decisiones-con-if.md) · [Rectifica tu solución](./04-rectifica-tu-solucion.md)

Abre solo una pista cada vez y vuelve a intentar el reto. Anota cuánta ayuda utilizaste.

## Fácil · Rifa

<details><summary>Pista 1 · Recuerda</summary>

La rifa exige comprar como mínimo una boleta, no cero.

</details>

<details><summary>Pista 2 · Pregunta</summary>

De -1, 0 y 1, cuál es la primera cantidad permitida?

</details>

<details><summary>Pista 3 · Organiza</summary>

Dibuja una rama de aviso (cantidad inferior al mínimo) y otra de cálculo de ocho pesos por boleta.

</details>

<details><summary>Pista 4 · Estructura</summary>

Compara con 1 y calcula solo en la rama de aceptación.

</details>

## Intermedia · Sala de actividades

<details><summary>Pista 1 · Recuerda</summary>

La cantidad solicitada no puede superar la capacidad.

</details>

<details><summary>Pista 2 · Pregunta</summary>

La sala tiene seis plazas; con seis solicitudes, sobra espacio negativo o exactamente cero?

</details>

<details><summary>Pista 3 · Organiza</summary>

Compara la solicitud de siete con la capacidad seis antes de restar; en 4 y 6 puedes continuar.

</details>

<details><summary>Pista 4 · Estructura</summary>

Coloca el cálculo de plazas restantes dentro de la alternativa.

</details>

## Difícil · Cobro de taller

<details><summary>Pista 1 · Recuerda</summary>

Recuerda que una decisión separa datos aceptados y rechazados.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Qué ocurre exactamente al entrar cero?

</details>

<details><summary>Pista 3 · Organiza</summary>

Prueba la condición con −1, 0 y 1 a mano.

</details>

<details><summary>Pista 4 · Estructura</summary>

Ajusta el número de comparación al primer valor permitido, sin cambiar el cálculo.

</details>

## Repaso 30 días · Estacionamiento

<details><summary>Pista 1 · Recuerda</summary>

Una cantidad válida puede coincidir con el límite: la capacidad máxima es cuatro, no tres.

</details>

<details><summary>Pista 2 · Pregunta</summary>

Con cuatro vehículos, cuál de las dos comparaciones del programa original se cumple primero? Esa rama coincide con lo que exige el estacionamiento?

</details>

<details><summary>Pista 3 · Organiza</summary>

Conserva la comprobación inferior, el cálculo y los mensajes. Compara el significado de «mayor» y «mayor o igual» en el límite superior.

</details>

<details><summary>Pista 4 · Estructura</summary>

Completa mentalmente `elif cantidad ___ 4:`: la condición solo debe ser verdadera **después de superar** la capacidad. Vuelve a probar los dos extremos.

</details>
