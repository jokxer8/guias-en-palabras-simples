# 14 · Pistas

[← Capítulo](../capitulos/14-practica-intermedia-validacion-de-pedidos-por-zona-fecha.md)

Aplica DATE a la salida de CONVERT_TZ, no antes. La segunda zona usa '+02:00'. Los totales por día pueden variar, pero la suma global siempre conserva los cinco pedidos.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

[Rectifica tu solución](14-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

CONVERT_TZ traduce una hora antes de DATE y GROUP BY reúne los días resultantes.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Dos pedidos separados por un minuto UTC pueden pertenecer a distintos días locales? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Muestra las horas y fechas locales en UTC−04. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: CONVERT_TZ por cada fila. Completa solo los nombres y valores del caso.
- Intermedia: DATE tras conversión y GROUP BY. Comprueba que el primer caso sigue siendo válido.
- Difícil: Dos zonas y suma global. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
