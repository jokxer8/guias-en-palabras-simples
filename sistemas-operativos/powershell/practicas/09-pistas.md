# 09 · Pistas progresivas

[Capítulo](../capitulos/09-ejecuta-y-revisa-trabajos-de-prueba.md) · [Rectificación](09-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Identidad

<details>
<summary>Pista 1</summary>

Start-Job devuelve referencia al trabajo, no cantidad.

</details>

<details>
<summary>Pista 2</summary>

Cuál salida espera el enunciado tras contar dos?

</details>

<details>
<summary>Pista 3</summary>

Registra el Id del trabajo creado.

</details>

<details>
<summary>Pista 4</summary>

Guarda $job; Wait-Job -Job $job; Receive-Job -Job $job.

</details>

## Intermedia · Tiempo

<details>
<summary>Pista 1</summary>

Estado inicial puede variar por velocidad; no se exige Running.

</details>

<details>
<summary>Pista 2</summary>

Qué cantidad produce contar cinco salas?

</details>

<details>
<summary>Pista 3</summary>

Registra una captura de estado inicial y final, y salida aparte.

</details>

<details>
<summary>Pista 4</summary>

Consulta $job.State antes/después de esperar y recibe resultado.

</details>

## Difícil · Separación

<details>
<summary>Pista 1</summary>

Cada Id identifica su propia ejecución.

</details>

<details>
<summary>Pista 2</summary>

Tres y cero elementos tienen ambos salida numérica?

</details>

<details>
<summary>Pista 3</summary>

Crea dos referencias $j1,$j2; registra cada resultado.

</details>

<details>
<summary>Pista 4</summary>

Espera y recibe por referencia; Remove-Job solo para esas dos.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Capítulo](../capitulos/09-ejecuta-y-revisa-trabajos-de-prueba.md)

El número debe reflejar la cantidad de elementos de la lista, no lo que diga `State`. Para una tarea diaria distingue el momento de la instrucción.

[Rectifica tu solución](09-rectifica-tu-solucion.md) después de intentarlo.

</details>
