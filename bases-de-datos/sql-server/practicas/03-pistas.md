# Pistas · 03

[Volver al capítulo](../capitulos/03-consultas-alias-orden-y-paginacion.md)

1. El tamaño de página es 2, por lo que debes saltar dos filas para pasar a la segunda página.
2. Conserva `ORDER BY precio_lista, v.id` para no cambiar la secuencia.
3. Cuenta cuántas piezas cumplen el presupuesto antes de dividirlas en páginas.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

VALUES forma filas de ejemplo; AS nombra columnas; OFFSET omite, FETCH NEXT limita, ORDER BY debe desempatar.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Dos piezas cuestan lo mismo, cuál aparece primero? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista todas las piezas con precio de hasta 25 ordenadas por precio e ID. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE precio y ORDER BY precio,id. Completa solo los nombres y valores del caso.
- Intermedia: OFFSET/FETCH consecutivos. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar IDs y total sin paginar. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
