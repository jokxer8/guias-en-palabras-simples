# 09 · Pistas

No uses `DELETE`. Mueve la condición al ID 2 y conserva la última lectura, fuera de la transacción.

[Volver al capítulo](../capitulos/09-edita-y-revierte-en-una-transaccion.md) · [Rectifica tu solución](09-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

BEGIN agrupa operaciones; UPDATE SET modifica solo las filas de WHERE; DELETE elimina las seleccionadas y ROLLBACK deshace la transacción.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Después de revertir qué estado original debe reaparecer? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Ensaya cambiar el estado del préstamo 2 y revierte. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SELECT previo, BEGIN y UPDATE WHERE. Completa solo los nombres y valores del caso.
- Intermedia: DELETE WHERE, consulta y ROLLBACK. Comprueba que el primer caso sigue siendo válido.
- Difícil: SELECT de ID inexistente antes de actuar. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
