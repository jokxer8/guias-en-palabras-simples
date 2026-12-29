# 12 · Pistas

[← Capítulo](../capitulos/12-fourier-y-ecuaciones-diferenciales.md) · [Capítulos](../capitulos/README.md)

Abre una pista a la vez, después de intentar el reto.

## Fácil

<details>
<summary>Pista 1</summary>

La segunda posición representa (2−1)×Fs/N.

</details>

<details>
<summary>Pista 2</summary>

La primera secuencia completa una vuelta; la segunda alterna.

</details>

<details>
<summary>Pista 3</summary>

Calcula abs(fft(s)) y mira solo 1:3.

</details>

<details>
<summary>Pista 4</summary>

Completa tabla índice, magnitud, Hz para ambas.

</details>

## Intermedia

<details>
<summary>Pista 1</summary>

El valor inicial no es la tasa.

</details>

<details>
<summary>Pista 2</summary>

La duración es cuatro minutos.

</details>

<details>
<summary>Pista 3</summary>

Calcula primero 8+tasa×4.

</details>

<details>
<summary>Pista 4</summary>

Completa ode45(@(t,y) tasa,[0 4],8) para ambas tasas.

</details>

## Difícil

<details>
<summary>Pista 1</summary>

La señal constante no oscila.

</details>

<details>
<summary>Pista 2</summary>

Una FFT revela componente de 0 Hz.

</details>

<details>
<summary>Pista 3</summary>

La ecuación diferencial tiene un estado inicial y una tasa.

</details>

<details>
<summary>Pista 4</summary>

Traza dos tablas separadas: máximos FFT e inicio/fin del depósito.

</details>
