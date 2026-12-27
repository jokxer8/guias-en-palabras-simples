# Pistas · Ubícate en una sesión de psql

[Volver al capítulo](../capitulos/01-ubicate-en-una-sesion-de-psql.md)

1. Anota qué esperas que cambie y qué debe quedar igual.
2. Cambia una cosa a la vez. No confundas una orden de psql con la consulta que interpreta el servidor.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

El comando de cliente conninfo empieza con barra invertida; current_database() y current_user preguntan al servidor.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué diferencias esperas entre conexión y rol efectivo? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Indica qué consultas leen base y rol sin modificar datos. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SELECT current_database,current_user. Completa solo los nombres y valores del caso.
- Intermedia: conninfo no pertenece a SQL. Comprueba que el primer caso sigue siendo válido.
- Difícil: Contrastar identidad y contexto antes de actuar. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
