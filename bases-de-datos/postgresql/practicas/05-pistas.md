# 05 · Pistas

[Volver al capítulo](../capitulos/05-altas-y-cambios-con-returning.md)

Ensaya el cambio con un ID que no existe, el 9. Revisa el registro original.

**Pista:** Cambia solo el WHERE y conserva la consulta después de ROLLBACK.

[Rectifica tu solución](./05-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

IDENTITY genera IDs; RETURNING devuelve filas afectadas; ROLLBACK revierte los cambios de datos, no garantiza secuencias sin huecos.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué devuelve UPDATE de un ID inexistente? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Registra ID y ubicación devueltos por el alta. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: INSERT RETURNING id y ubicación. Completa solo los nombres y valores del caso.
- Intermedia: UPDATE con ID devuelto y ROLLBACK. Comprueba que el primer caso sigue siendo válido.
- Difícil: RETURNING vacío si WHERE no coincide. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
