# 15 · Pistas

[← Capítulo](../capitulos/15-practica-avanzada-auditoria-reproducible-de-prestamos.md)

La vista ya registra los duplicados con una condición por grupo. La condición NOT EXISTS se vuelve verdadera para lectores 9 y 8. Un recuento de grupos no equivale a número de filas. La reversión solo protege el cambio hecho dentro de BEGIN.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

[Rectifica tu solución](15-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

Un duplicado de código no es necesariamente copia idéntica; un huérfano carece de relación; el rollback recupera el estado previo.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué hallazgo no justifica borrar una fila por sí mismo? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Enumera códigos repetidos y cantidad de apariciones. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: GROUP BY código y HAVING. Completa solo los nombres y valores del caso.
- Intermedia: NOT EXISTS y conteo por estado. Comprueba que el primer caso sigue siendo válido.
- Difícil: BEGIN, UPDATE de fila y ROLLBACK. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
