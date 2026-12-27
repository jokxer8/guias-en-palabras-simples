# 02 · Pistas: Nombra columnas y entiende los tipos y NULL

[Vuelve al capítulo](../capitulos/02-nombra-columnas-tipos-y-null.md)

Para un conteo conocido puedes comparar con un número. Para averiguar si falta el valor, usa `IS NULL`.

Predice las filas antes de ejecutar la consulta. [Rectifica tu solución](02-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

Las comillas preservan un código como texto; NULL señala un valor ausente, no cero.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Cuál fila representa cero y cuál una ausencia? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Detecta los códigos con un cero confirmado; entrega una lista ordenada. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: Comparación numérica =. Completa solo los nombres y valores del caso.
- Intermedia: IS NULL frente a IS NOT NULL. Comprueba que el primer caso sigue siendo válido.
- Difícil: Dos conteos de grupos que no se solapan. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
