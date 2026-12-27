# 13 · Pistas

[Capítulo](../capitulos/13-practica-facil-consulta-una-estacion.md)

Filtra con `> 1` y usa SUM para sumar. Para repasar conceptos, visita los capítulos del índice: registra una comprobación por cada punto, aunque sea una decisión documentada.

Anota tu predicción antes de consultar la [solución](13-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

COUNT(*) cuenta filas; SUM(bicicletas) suma disponibilidad, son métricas distintas.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una estación vacía cuenta como fila? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista estaciones con disponibilidad positiva ordenadas por cantidad. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE bicicletas>0 y orden. Completa solo los nombres y valores del caso.
- Intermedia: WHERE bicicletas>=2, SUM global. Comprueba que el primer caso sigue siendo válido.
- Difícil: Complementos con conteo de estaciones. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
