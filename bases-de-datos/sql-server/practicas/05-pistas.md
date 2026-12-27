# 05 · Pistas

[Volver al capítulo](../capitulos/05-esquemas-claves-y-numeracion.md)

Antes de ROLLBACK, consulta si hay comprobantes repetidos. No insertes un duplicado en este bloque.

**Pista:** Agrupa por comprobante y muestra grupos con más de un uso.

[Rectifica tu solución](./05-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

IDENTITY genera clave, SEQUENCE genera número independiente, UNIQUE limita repetidos y el rollback no garantiza secuencias sin huecos.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Dos registros válidos deben compartir comprobante? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Diseña tabla con identidad y comprobante único; identifica qué columnas no escribe manualmente. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: IDENTITY y UNIQUE distintos. Completa solo los nombres y valores del caso.
- Intermedia: NEXT VALUE FOR de secuencia. Comprueba que el primer caso sigue siendo válido.
- Difícil: GROUP BY HAVING y ensayo separado. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
