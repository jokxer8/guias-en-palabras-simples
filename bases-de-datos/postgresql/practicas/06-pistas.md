# 06 · Pistas

[Volver al capítulo](../capitulos/06-lee-y-resume-atributos-jsonb.md)

Cuenta eventos con el tipo «sensor».

**Pista:** Usa `->` para entrar a equipo y `->>` para comparar el tipo como texto.

[Rectifica tu solución](./06-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

-> extrae JSON; ->> devuelve texto; claves ausentes pueden producir NULL SQL; GROUP BY reúne filas por valor.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Un objeto sin equipo produce una fila o desaparece? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista ID y tipo de equipo. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: -> para objeto y ->> para texto. Completa solo los nombres y valores del caso.
- Intermedia: GROUP BY del valor predeterminado. Comprueba que el primer caso sigue siendo válido.
- Difícil: WHERE con tipo y conteo global. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
