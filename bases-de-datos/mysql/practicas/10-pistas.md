# 10 · Pistas

[Volver al capítulo](../capitulos/10-diagnostica-una-base-local.md)

1. Anota primero lo que esperas observar.
2. Usa `INT` para una capacidad y vuelve a listar tablas.

[Rectifica tu solución](./10-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

SHOW TABLES enumera tablas de la base elegida, SHOW COLUMNS muestra su estructura; no confundir base vacía con falta de permisos.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué registro de evidencia permite saber si estabas en el esquema adecuado? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Verifica contexto y lista de dos tablas. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SELECT DATABASE y SHOW TABLES. Completa solo los nombres y valores del caso.
- Intermedia: SHOW COLUMNS de tabla objetivo. Comprueba que el primer caso sigue siendo válido.
- Difícil: Contexto y permisos antes de diagnosticar. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
