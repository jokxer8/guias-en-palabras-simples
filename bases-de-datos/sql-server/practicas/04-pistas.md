# 04 · Pistas

[Volver al capítulo](../capitulos/04-variables-fechas-y-decisiones.md)

Cambia el control al día exacto y al día anterior, sin cambiar la recepción.

**Pista:** Cambia solo el tercer argumento de DATEFROMPARTS de @control.

[Rectifica tu solución](./04-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

DECLARE @ identifica una variable; DATEFROMPARTS genera fecha, DATEADD suma plazo; CASE elige una expresión según condiciones.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Un control exactamente en el vencimiento produce qué etiqueta? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Calcula fecha de vencimiento. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: DATEADD con día y plazo. Completa solo los nombres y valores del caso.
- Intermedia: CASE >, =, ELSE. Comprueba que el primer caso sigue siendo válido.
- Difícil: Probar justo antes, igual y después. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
