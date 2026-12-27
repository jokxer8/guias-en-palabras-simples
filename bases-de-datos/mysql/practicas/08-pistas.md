# 08 · Pistas

La vista ya muestra el título. En el segundo caso, conserva la columna `nota` en `MATCH` y cambia únicamente la palabra.

[Volver al capítulo](../capitulos/08-consulta-un-catalogo-con-vistas-e-indices.md) · [Rectifica tu solución](08-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

VIEW delimita las columnas de una consulta; INDEX ayuda a obtener filas; FULLTEXT busca palabras según tokenización y configuración, no todas las subcadenas.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué dato no expone la vista de recepción? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Consulta id y título por recepción, sin nota. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SELECT desde vista. Completa solo los nombres y valores del caso.
- Intermedia: MATCH(nota) AGAINST término. Comprueba que el primer caso sigue siendo válido.
- Difícil: Verificar tokens y stopwords. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
