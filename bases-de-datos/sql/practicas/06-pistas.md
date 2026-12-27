# 06 · Pistas

[Volver al capítulo](../capitulos/06-relaciona-tablas-sin-perder-filas.md)

Cuenta solo solicitudes abiertas, sin perder los equipos con cero.

**Pista:** Pon el filtro de estado en ON. WHERE lo aplicaría después del cruce y descartaría las filas sin coincidencia.

[Rectifica tu solución](./06-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

ON establece la relación; LEFT JOIN conserva filas izquierdas aun sin pareja; COUNT(s.id) omite filas sin ID relacionado.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué sucede con el equipo Lab si la unión es interna? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista equipos que tienen coincidencia mostrando IDs de solicitud. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: INNER JOIN ON por IDs. Completa solo los nombres y valores del caso.
- Intermedia: LEFT JOIN con estado en ON. Comprueba que el primer caso sigue siendo válido.
- Difícil: COUNT(s.id) frente a COUNT(*). Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
