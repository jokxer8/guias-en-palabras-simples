# 07 · Pistas

[Volver al capítulo](../capitulos/07-convierte-json-y-xml-en-filas.md)

Calcula el total del ejemplo JSON y compáralo con la suma esperada.

**Pista:** Reemplaza la lista de columnas por SUM(total) y quita ORDER BY id.

[Rectifica tu solución](./07-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

OPENJSON con WITH define columnas y rutas; XML nodes enumera nodos y value extrae atributos; [1] elige primer valor.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Cuántas filas producen dos pedidos representados en ambos formatos? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Extrae las tres filas desde JSON. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: OPENJSON WITH tipos y rutas. Completa solo los nombres y valores del caso.
- Intermedia: XML nodes y value por atributos. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar ID y total por formato. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
