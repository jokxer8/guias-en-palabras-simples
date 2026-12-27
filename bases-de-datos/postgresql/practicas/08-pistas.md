# 08 · Pistas

[← Enunciado](../capitulos/08-calcula-el-estado-con-un-disparador.md)

Da a la nueva estación un ID que no se repita. Para cambiar una sola fila señala su ID con WHERE. No incluyas estado entre los datos que escribes.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

Disparador BEFORE se activa antes de guardar; NEW representa la fila nueva; := asigna dentro de PL/pgSQL, RETURN NEW entrega la fila.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué etiqueta asigna a cero plazas? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Inserta las dos estaciones omitiendo estado; confirma etiquetas. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: INSERT omite estado, trigger actúa. Completa solo los nombres y valores del caso.
- Intermedia: UPDATE plazas con ID. Comprueba que el primer caso sigue siendo válido.
- Difícil: BEGIN y ROLLBACK de cambio y comprobar límite. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
