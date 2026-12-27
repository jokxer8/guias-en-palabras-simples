# 03 · Pistas

[Volver al capítulo](../capitulos/03-consulta-ordena-y-pagina.md)

Usa LIMIT 1 y omite la primera fila. No omitas el desempate por id.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

LIKE compara un patrón, % representa cualquier continuación; los acentos dependen de la colación; OFFSET omite filas y LIMIT limita.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Cuál té corresponde al primer ID entre dos precios iguales? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Devuelve los dos tés más baratos ordenados con desempate. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: LIKE y LIMIT en orden estable. Completa solo los nombres y valores del caso.
- Intermedia: OFFSET de tamaño página. Comprueba que el primer caso sigue siendo válido.
- Difícil: Filtro precio antes del límite. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
