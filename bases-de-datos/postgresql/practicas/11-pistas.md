# 11 · Pistas

[Capítulo](../capitulos/11-restaura-una-copia-en-una-base-aislada.md)

No uses el mismo destino ni sobreescribas el archivo anterior.

Anota tu predicción antes de consultar la [solución](11-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

createdb crea base; pg_dump -Fc produce respaldo personalizado; pg_restore restaura a destino; -d selecciona base.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué verifica el destino si el origen tiene tres registros? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Diseña respaldo con nombre de archivo nuevo y destino vacío. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: pg_dump -Fc a archivo nuevo. Completa solo los nombres y valores del caso.
- Intermedia: pg_restore -d destino y filas. Comprueba que el primer caso sigue siendo válido.
- Difícil: Cambiar origen luego y cotejar destino. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
