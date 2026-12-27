# 14 · Pistas

[Capítulo](../capitulos/14-practica-intermedia-demanda-por-horario-y-mantenimiento.md)

Agrupa usando date_trunc y suma cantidad. Para una hora completa usa dos límites: >= inicio y < fin, no BETWEEN. La demanda observada no demuestra que una estación esté disponible.

Anota las decisiones y la predicción antes de consultar la [solución](14-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

date_trunc('hour', momento) agrupa por hora; >= inicio y < fin forma intervalo semiabierto sin contar dos veces el límite.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una solicitud exactamente a las 10:00 pertenece al tramo 09:00–10:00? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Agrupa demanda por hora y ordena. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: date_trunc y SUM agrupado. Completa solo los nombres y valores del caso.
- Intermedia: Inicio incluido y final excluido. Comprueba que el primer caso sigue siendo válido.
- Difícil: Sumar dos ventanas y comparar global. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
