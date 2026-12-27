# 13 · Pistas

[Capítulo](../capitulos/13-practica-facil-consulta-el-catalogo.md)

La condición no incluye 3. El total sin filtro usa todas las filas. Para el repaso, vuelve al capítulo correspondiente y señala qué resultado mostraría que funciona.

Anota tu predicción antes de consultar la [solución](13-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

CREATE TABLE # crea tabla local temporal; COUNT cuenta filas y SUM suma valores.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una pieza con cinco unidades entra al filtro <5? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista piezas con menos de cinco unidades. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE existencias<5. Completa solo los nombres y valores del caso.
- Intermedia: COUNT(*) y SUM distintos. Comprueba que el primer caso sigue siendo válido.
- Difícil: Complementos <5 y >=5. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
