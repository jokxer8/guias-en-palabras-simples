# 12 · Pistas

[Capítulo](../capitulos/12-distingue-disponibilidad-respaldo-y-acceso-remoto.md)

A requiere continuidad del servicio; B, una versión anterior; C, acceder a los datos de otro servidor. Recuerda que una reserva puede repetir la eliminación.

Anota tu predicción antes de consultar la [solución](12-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

Replicación transmite cambios; copia conserva otro momento; FDW accede a datos de otra sede y no es una copia.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Si se borra un dato válido, una reserva replicada puede compartir el error? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Relaciona apagón y continuidad con el mecanismo pertinente. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: Reserva para continuidad. Completa solo los nombres y valores del caso.
- Intermedia: Respaldo frente a FDW. Comprueba que el primer caso sigue siendo válido.
- Difícil: Pruebas independientes, registrar límites. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
