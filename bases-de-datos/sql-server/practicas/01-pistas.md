# Pistas · Distingue la instancia y la base de datos

[Volver al capítulo](../capitulos/01-distingue-instancia-y-base.md)

1. Anota qué esperas que cambie y qué debe quedar igual.
2. Cambia una cosa a la vez. Compara ambas ventanas del mismo servidor, no dos instancias distintas.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

SERVERPROPERTY('ProductVersion') lee versión de instancia, DB_NAME() identifica base activa; AS etiqueta resultados.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué nombre puede variar entre dos ventanas de la misma instancia? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Escribe una consulta de solo lectura para identificar versión y base. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SELECT de funciones informativas. Completa solo los nombres y valores del caso.
- Intermedia: Misma instancia, bases distintas. Comprueba que el primer caso sigue siendo válido.
- Difícil: Detenerse ante master o contexto desconocido. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
