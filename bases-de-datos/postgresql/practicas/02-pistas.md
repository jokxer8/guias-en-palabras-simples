# 02 · Pistas

[Volver al capítulo](../capitulos/02-elige-tipos-exactos-y-booleanos.md)

Devuelve únicamente la estación confirmada como cerrada. Conserva nombre y tarifa original en la salida.

Trabaja con la misma expresión WITH. Busca un predicado que acepte solo false, no NULL. No uses una comparación de texto.

[Ver solución](./02-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

numeric(5,2) conserva dos decimales y boolean admite true, false o NULL; :: convierte a un tipo.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué condición es cierta para una estación sin estado? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Calcula tarifa más 0.20 exactos. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: Sumar numeric con escala. Completa solo los nombres y valores del caso.
- Intermedia: IS TRUE e IS NULL. Comprueba que el primer caso sigue siendo válido.
- Difícil: IS FALSE distinto de IS NULL. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
