# 07 · Pistas

[Volver al capítulo](../capitulos/07-organiza-consultas-con-cte-y-ventanas.md)

Muestra únicamente la venta de mayor monto por zona.

**Pista:** Pon el SELECT que incluye ROW_NUMBER en una segunda CTE y filtra afuera.

[Rectifica tu solución](./07-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

WITH nombra una expresión de tabla; ROW_NUMBER asigna posición dentro de PARTITION BY; el filtro de posición se aplica en una consulta exterior.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Si hay empate de monto qué columna decide el primer puesto? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Numera todas las ventas por zona y monto descendente. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: ROW_NUMBER por zona y monto,id. Completa solo los nombres y valores del caso.
- Intermedia: CTE exterior con posición 1. Comprueba que el primer caso sigue siendo válido.
- Difícil: ASC en lugar de DESC para menor. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
