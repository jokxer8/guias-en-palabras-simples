# 13 · Pistas

[← Capítulo](../capitulos/13-practica-facil-lista-prestamos.md)

Elige las columnas necesarias y utiliza el estado como filtro. Ordenar una segunda columna solo desempata cuando coincide la primera. Cuenta todos los registros del grupo, no solo los que estás mostrando.

Intenta escribir primero tu decisión y el resultado esperado. [Rectifica tu solución](13-rectifica-tu-solucion.md).

## Repaso de toda la ruta

S1: NULL indica dato ausente; usa IS NULL en lugar de = NULL. S2: UNION conserva valores distintos, LEFT JOIN conserva filas de la izquierda; EXISTS contesta si hay coincidencias. S3: comprueba antes y después de ROLLBACK; ROW_NUMBER permite ordenar candidatos. S4: una vista representa una consulta y un índice puede acelerar el filtro; no concedas escritura.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

La coma separa criterios de orden; COUNT(*) cuenta filas; GROUP BY agrupa estados.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué fecha manda cuando el ID es mayor pero la fecha es anterior? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista abiertos ordenados por fecha e ID. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE y orden por fecha,id. Completa solo los nombres y valores del caso.
- Intermedia: GROUP BY estado con COUNT(*). Comprueba que el primer caso sigue siendo válido.
- Difícil: Dos filtros complementarios y total. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
