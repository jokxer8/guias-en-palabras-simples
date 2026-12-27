# 11 · Pistas

[Volver al capítulo](../capitulos/11-consulta-vistas-e-inspecciona-planes.md)

1. Anota primero lo que esperas observar.
2. Modifica el filtro, no la definición de la vista.

[Rectifica tu solución](./11-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

Una VIEW guarda una consulta; EXPLAIN QUERY PLAN describe estrategia; INDEX ofrece una estructura auxiliar sin alterar registros.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

El índice determina el resultado o la forma de buscar? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista IDs de Este mediante la vista. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: Consulta la vista filtrada por sala. Completa solo los nombres y valores del caso.
- Intermedia: Mismo SELECT desde vista y tabla. Comprueba que el primer caso sigue siendo válido.
- Difícil: EXPLAIN QUERY PLAN antes y después del índice. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
