# 10 · Pistas

[Volver al capítulo](../capitulos/10-ordena-y-detecta-duplicados.md)

1. Anota primero lo que esperas observar.
2. Invierte el orden con que se numera cada grupo, no el orden final.

[Rectifica tu solución](./10-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

ROW_NUMBER numera filas en cada PARTITION BY; WITH nombra una consulta auxiliar para filtrar su resultado.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

En dos envíos del mismo código cuál recibe el número 1 si ordenas por id descendente? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Selecciona el ID mayor de cada código. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: ROW_NUMBER con PARTITION BY código y DESC. Completa solo los nombres y valores del caso.
- Intermedia: Invertir ASC y usar n=1. Comprueba que el primer caso sigue siendo válido.
- Difícil: n>1 en consulta exterior, no DELETE. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
