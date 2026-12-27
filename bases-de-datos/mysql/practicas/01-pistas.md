# Pistas · Identifica tu servidor y la base seleccionada

[Volver al capítulo](../capitulos/01-identifica-tu-servidor-y-tu-base.md)

1. Anota qué esperas que cambie y qué debe quedar igual.
2. Cambia una cosa a la vez. Comprueba el contexto en la misma sesión en la que hiciste USE.


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

VERSION() lee servidor; DATABASE() devuelve contexto y USE selecciona base existente autorizada.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué puede devolver DATABASE() si no seleccionaste ninguna? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: En lectura, escribe qué consulta permite conocer versión y base de A. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SELECT de dos funciones informativas. Completa solo los nombres y valores del caso.
- Intermedia: Comparar nombre base y versión. Comprueba que el primer caso sigue siendo válido.
- Difícil: Detener si contexto no corresponde. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
