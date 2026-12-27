# 05 · Pistas

[Volver al capítulo](../capitulos/05-cambia-filas-y-verifica.md)

En ese mismo esquema agrega solo el registro 24, Guía, 1 y consérvalo.

**Pista:** Inicia una transacción con un INSERT; verifica el ID antes de confirmar.

[Rectifica tu solución](./05-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

START TRANSACTION inicia un bloque; UPDATE y DELETE deben usar WHERE; COMMIT conserva cambios y ROLLBACK los deshace.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué filas deben regresar después de deshacer el ejemplo? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Ensaya cambiar unidades de 22 a 5, revierte y registra ambas lecturas. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: UPDATE WHERE ID exacto y ROLLBACK. Completa solo los nombres y valores del caso.
- Intermedia: INSERT y COMMIT separados. Comprueba que el primer caso sigue siendo válido.
- Difícil: DELETE de ID inexistente y lectura final. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
