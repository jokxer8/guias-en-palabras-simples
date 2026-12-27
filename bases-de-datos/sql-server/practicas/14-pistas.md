# 14 · Pistas

[Capítulo](../capitulos/14-practica-intermedia-reporte-de-movimientos.md)

No confundas el neto con la suma de salidas. El CASE de salida transforma -4 en 4; LEFT JOIN conserva tornillo y COALESCE le da saldo neto cero.

Anota las decisiones y la predicción antes de consultar la [solución](14-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

CASE separa entradas positivas y salidas negativas; el signo menos convierte salida en cantidad positiva; COALESCE transforma suma NULL en cero para informe.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una pieza sin movimientos debe desaparecer del informe? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Muestra total neto por pieza conservando las sin movimientos. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: LEFT JOIN y COALESCE SUM. Completa solo los nombres y valores del caso.
- Intermedia: CASE de signo en agregación. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar netos y número de movimientos. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
