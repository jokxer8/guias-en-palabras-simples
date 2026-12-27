# 04 · Pistas

[Volver al capítulo](../capitulos/04-disena-y-modifica-una-tabla.md)

Agrega una nota opcional de hasta 60 caracteres y comprueba la fila antigua.

**Pista:** Declara la columna como nullable, no le asignes texto por defecto.

[Rectifica tu solución](./04-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

ENUM limita valores previstos; DEFAULT proporciona uno si no se suministra; ALTER TABLE añade una columna, y los cambios DDL pueden confirmar transacciones.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué estado obtiene una fila insertada sin estado? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Crea la estructura y verifica ambas filas. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: Definición ENUM con DEFAULT. Completa solo los nombres y valores del caso.
- Intermedia: ALTER TABLE ADD COLUMN cupos. Comprueba que el primer caso sigue siendo válido.
- Difícil: Nota sin DEFAULT más SHOW COLUMNS. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
