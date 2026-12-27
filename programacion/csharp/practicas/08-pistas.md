# Pistas por reto · C# 08

[Volver al capítulo](../capitulos/08-filtra-y-ordena-datos-con-linq.md) · [Rectificación](./08-rectifica-tu-solucion.md)

Abre una pista cada vez. Intenta el ejercicio de nuevo antes de abrir la siguiente.

## Fácil

<details><summary>Pista 1</summary>

Where forma una vista sin borrar la colección fuente.

</details>

<details><summary>Pista 2</summary>

Qué registro tiene Completada=false?

</details>

<details><summary>Pista 3</summary>

Separa contador original y vista filtrada.

</details>

<details><summary>Pista 4</summary>

var pendientes = lista.Where(t => !t.Completada).ToList(); recorre y consulta ambos tamaños.

</details>

## Intermedio

<details><summary>Pista 1</summary>

OrderBy aplica la prioridad; ThenBy desempata.

</details>

<details><summary>Pista 2</summary>

Con Z y A de prioridad 1, qué criterio decide entre ambos?

</details>

<details><summary>Pista 3</summary>

Filtra primero X; después compara prioridad y el título ordinal.

</details>

<details><summary>Pista 4</summary>

Where(…).OrderBy(t => …).ThenBy(t => …, StringComparer.Ordinal).ToList().

</details>

## Difícil

<details><summary>Pista 1</summary>

Recalcula la vista cuando cambian los datos; no reutilices una instantánea antigua.

</details>

<details><summary>Pista 2</summary>

Qué ficha debe subir al cambiar P3 a 0?

</details>

<details><summary>Pista 3</summary>

Conserva cuatro registros; modifica solo la prioridad de P3 y al final los estados.

</details>

<details><summary>Pista 4</summary>

Vuelve a consultar la lista tras cada modificación; cuando todos estén completos, compara pendientes.Count con lista.Count.

</details>

<details>
<summary>Pistas de la actividad guiada anterior (tras intentar)</summary>

[Volver al capítulo](../capitulos/08-filtra-y-ordena-datos-con-linq.md)

</details>
