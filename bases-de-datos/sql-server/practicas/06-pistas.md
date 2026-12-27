# 06 · Pistas

[Volver al capítulo](../capitulos/06-combina-filas-y-resume-por-area.md)

Devuelve solo las áreas sin casos.

**Pista:** No pongas `COUNT` en WHERE. Filtra después de agrupar.

[Rectifica tu solución](./06-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

@areas y @tickets son variables de tabla; LEFT JOIN conserva área sin tickets; COUNT(t.id) no cuenta NULL.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué texto verá Archivo sin tickets? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Cuenta tickets de cada área incluyendo cero. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: LEFT JOIN y COUNT(t.id). Completa solo los nombres y valores del caso.
- Intermedia: CASE del conteo cero. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar COUNT(*) con COUNT(t.id). Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
