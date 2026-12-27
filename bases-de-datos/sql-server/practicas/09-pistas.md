# 09 · Pistas

[← Enunciado](../capitulos/09-compara-lecturas-y-planes-con-un-indice.md)

Las 1000 filas tienen una unidad cada una. Resta las que ya contaste como Papel. Usa el mismo filtro cambiando su literal, sin cambiar el índice.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

SET STATISTICS IO informa lecturas; índice INCLUDE agrega columnas para cubrir consulta; no garantiza que motor lo use.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Por qué la búsqueda de Papel puede ser diferente de Tinta? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Calcula total Papel sin índice. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SUM con filtro Papel. Completa solo los nombres y valores del caso.
- Intermedia: STATISTICS IO y plan antes/después. Comprueba que el primer caso sigue siendo válido.
- Difícil: Cambiar filtro a Tinta y registrar. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
