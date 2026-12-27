# 08 · Pistas

[← Enunciado](../capitulos/08-recibe-un-lote-en-un-procedimiento.md)

Conserva el procedimiento. Declara una variable vacía del mismo tipo y pon las tres filas en un lote nuevo. Compara materiales e importes.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

CREATE TYPE AS TABLE define estructura reutilizable; READONLY significa que procedimiento no modifica el parámetro; EXEC invoca procedimiento.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Si dos materiales comparten nombre, cuántas filas devuelve el agrupado? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Entrega el resumen del lote A. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: Variable de tipo tabla y EXEC. Completa solo los nombres y valores del caso.
- Intermedia: Otra variable para siguiente lote. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar suma antes y después de agrupar. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
