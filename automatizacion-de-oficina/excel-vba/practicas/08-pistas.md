# 08 · Pistas progresivas

[Capítulo](../capitulos/08-detecta-duplicados-sin-eliminar.md) · [Rectificación](08-rectifica-tu-solucion.md)

Abre únicamente una ayuda del reto que estás intentando. Vuelve a probar antes de abrir la siguiente.

## Fácil · Coincidencias

<details>
<summary>Pista 1</summary>

CountIf sobre toda fuente encuentra ambas apariciones.

</details>

<details>
<summary>Pista 2</summary>

A1 aparece cuántas veces? B2? y la celda vacía?

</details>

<details>
<summary>Pista 3</summary>

Comprueba primero Trim(texto)="" y después CountIf.

</details>

<details>
<summary>Pista 4</summary>

Si vacío marca Vacío; si CountIf>1 marca Repetido; si no Único.

</details>

## Intermedia · Dos grupos

<details>
<summary>Pista 1</summary>

Comparar contra toda la columna detecta primer y último miembro.

</details>

<details>
<summary>Pista 2</summary>

Agrupa M1 y M2 por separado.

</details>

<details>
<summary>Pista 3</summary>

Cuenta seis filas: M1 dos, M2 dos, M3 uno, un vacío.

</details>

<details>
<summary>Pista 4</summary>

Aplica la misma condición por fila, preserva nombres y casos.

</details>

## Difícil · Caso

<details>
<summary>Pista 1</summary>

CountIf no distingue mayúscula/minúscula; Trim sirve aquí solo para vacío.

</details>

<details>
<summary>Pista 2</summary>

Comparar A7 y a7 devuelve coincidencia en CountIf?

</details>

<details>
<summary>Pista 3</summary>

Construye tabla código original, marcas esperadas y resultado.

</details>

<details>
<summary>Pista 4</summary>

Conserva código original; calcula coincidencias con CountIf y vacío antes.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[← Volver al capítulo](../capitulos/08-detecta-duplicados-sin-eliminar.md) · [Solución](08-rectifica-tu-solucion.md)

- Cambia hoja y rango para incluir seis posiciones.
- Evalúa primero ausencia de código.
- Si el número de coincidencias supera uno, marca Consultar. Las dos apariciones deben quedar señaladas.

</details>
