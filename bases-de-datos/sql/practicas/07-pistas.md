# 07 · Pistas

[Volver al capítulo](../capitulos/07-pregunta-si-existe-una-fila.md)

Busca solo los equipos que no tienen ninguna solicitud.

**Pista:** Quita el filtro de estado de la subconsulta con NOT EXISTS.

[Rectifica tu solución](./07-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

EXISTS comprueba si la subconsulta devuelve alguna fila; SELECT 1 es una constante, no un ID; NOT invierte la comprobación.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué equipo tiene solicitudes pero ninguna abierta? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista equipos con alguna cerrada. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: EXISTS con una condición. Completa solo los nombres y valores del caso.
- Intermedia: NOT EXISTS con estado abierto. Comprueba que el primer caso sigue siendo válido.
- Difícil: AND entre dos EXISTS con estados distintos. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
