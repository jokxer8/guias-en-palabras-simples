# Pistas por reto · C# 11

[Volver al capítulo](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md) · [Rectificación](./11-rectifica-tu-solucion.md)

Abre una pista cada vez. Intenta el ejercicio de nuevo antes de abrir la siguiente.

## Fácil

<details><summary>Pista 1</summary>

Distingue conversión, rango y mínimo.

</details>

<details><summary>Pista 2</summary>

Once es entero válido pero alcanza doce?

</details>

<details><summary>Pista 3</summary>

Clasifica 11,12,13,abc,-2 en tres salidas antes de programar.

</details>

<details><summary>Pista 4</summary>

if (!TryParse(…)) …; después n <0, n<12 y el resto.

</details>

## Intermedio

<details><summary>Pista 1</summary>

El título repetido no identifica un objeto.

</details>

<details><summary>Pista 2</summary>

Qué ID Leer está hecho?

</details>

<details><summary>Pista 3</summary>

Construye tres registros con IDs distintos y filtra por estado antes de guardar.

</details>

<details><summary>Pista 4</summary>

Usa record Tarea con ID, título y estado; serializa lista, reabre y compara ID, no solo texto.

</details>

## Difícil

<details><summary>Pista 1</summary>

Cada pedido mantiene su ID incluso si la cantidad no se admite.

</details>

<details><summary>Pista 2</summary>

Cuál diferencia P1 de P2? Qué caso no se convierte?

</details>

<details><summary>Pista 3</summary>

Separa admitidos, espera y error en conjuntos; conserva P4 y P5 en el registro de motivos.

</details>

<details><summary>Pista 4</summary>

Recorre todos los pares ID/texto con TryParse; si cantidad>=12 agrega a admitidos, si no clasifica el motivo.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al capítulo](../capitulos/11-practicas-faciles-calcula-valida-y-muestra-resultados.md)

## S1 · Mínimo de despacho

Aplica `>= 20` solo después de verificar que la conversión funcionó y que el número no es negativo.

## S2 · Guarda tres tareas

Prueba títulos iguales con IDs distintos. Serializa propiedades públicas, no una cadena armada a mano.

</details>
