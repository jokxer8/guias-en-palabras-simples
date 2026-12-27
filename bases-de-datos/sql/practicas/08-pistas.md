# 08 · Pistas

Incluye `ubicacion` en la lista de columnas de la fila nueva. Reutiliza `IS NOT NULL` del capítulo 02 para preguntar cuáles tienen dato.

[Volver al capítulo](../capitulos/08-crea-y-puebla-tablas-de-practica.md) · [Rectifica tu solución](08-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

PRIMARY KEY identifica una fila; NOT NULL exige valor; ALTER TABLE ADD COLUMN amplía estructura sin insertar filas.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Si la nueva columna no tiene valor por defecto, qué ocurre con los registros antiguos? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Crea la tabla temporal y carga los dos primeros recursos; comprueba dos filas. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: CREATE TEMP TABLE con clave. Completa solo los nombres y valores del caso.
- Intermedia: ALTER TABLE ADD COLUMN y luego INSERT. Comprueba que el primer caso sigue siendo válido.
- Difícil: Intentos separados de romper PRIMARY KEY y NOT NULL. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
