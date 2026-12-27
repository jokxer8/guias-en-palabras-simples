# 15 · Pistas

[← Capítulo](../capitulos/15-practica-avanzada-restauracion-verificada-con-innodb.md)

Crea las bases vacías antes de importar y usa un archivo nuevo. El producto nuevo puede ser ID 3 y los movimientos ID 4 y 5. No confundas el recuento global con el total de unidades. Prueba la restricción solo en la base restaurada; un error aquí es el resultado esperado.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

[Rectifica tu solución](15-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

--single-transaction obtiene una vista coherente de tablas transaccionales; --no-tablespaces limita metadatos; clave externa impide referencias inválidas.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una restauración con mismo conteo pero datos distintos es suficiente? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Calcula conteos y unidades y exporta con los parámetros enseñados si hay entorno autorizado. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: JOIN y SUM/COUNT por producto. Completa solo los nombres y valores del caso.
- Intermedia: Restaurar a base nueva y SHOW CREATE TABLE. Comprueba que el primer caso sigue siendo válido.
- Difícil: Prueba externa inválida y alcance de respaldo. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
