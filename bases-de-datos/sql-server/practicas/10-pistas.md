# 10 · Pistas

[Capítulo](../capitulos/10-agrupa-cambios-con-una-transaccion.md)

Cambia ambos ajustes al mismo importe. Para la ejecución confirmada, cambia ROLLBACK por COMMIT.

Anota tu predicción antes de consultar la [solución](10-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

BEGIN TRANSACTION inicia bloque; ROLLBACK deshace; una igualdad de suma no garantiza distribución correcta.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Al mover una caja qué ocurre con total antes y después? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Transfiere una caja de 1 a 2 dentro de transacción y lee ambos. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: BEGIN y dos UPDATE con ID. Completa solo los nombres y valores del caso.
- Intermedia: ROLLBACK y SELECT ordenado. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar suma y distribución individual. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
