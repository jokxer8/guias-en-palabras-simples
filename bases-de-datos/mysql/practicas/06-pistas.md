# 06 · Pistas

[Volver al capítulo](../capitulos/06-resume-pedidos-y-clientes.md)

Muestra únicamente clientes con al menos dos pedidos.

**Pista:** La condición compara un total por grupo, así que va en HAVING.

[Rectifica tu solución](./06-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

LEFT JOIN conserva el cliente sin pedidos; COUNT(p.id) omite coincidencias ausentes; COALESCE toma el primer valor no nulo.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué debe aparecer para Ana, que no hizo pedidos? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Cuenta pedidos por cliente, incluidos ceros. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: LEFT JOIN y COUNT(p.id). Completa solo los nombres y valores del caso.
- Intermedia: HAVING y SUM con COALESCE. Comprueba que el primer caso sigue siendo válido.
- Difícil: Contrastar conteo directo con suma agrupada. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
