# 05 · Pistas

[Volver al capítulo](../capitulos/05-combina-conjuntos.md)

Encuentra lo exclusivo del turno de la tarde.

**Pista:** EXCEPT no es simétrico: el orden de las consultas importa.

[Rectifica tu solución](./05-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

UNION elimina repetidos; UNION ALL conserva repeticiones; INTERSECT coincide y EXCEPT devuelve la diferencia en el sentido escrito.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

A1 está repetido en mañana: cuántas veces aparece al unir sin ALL? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Obtén los códigos presentes en ambas listas sin repetición. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: INTERSECT entre dos SELECT. Completa solo los nombres y valores del caso.
- Intermedia: EXCEPT y UNION ALL independientes. Comprueba que el primer caso sigue siendo válido.
- Difícil: Invertir las dos consultas de EXCEPT. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
