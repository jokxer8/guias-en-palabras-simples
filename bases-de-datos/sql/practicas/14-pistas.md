# 14 · Pistas

[← Capítulo](../capitulos/14-practica-intermedia-informes-multi-tabla.md)

Para el primer informe conserva todos los lectores y filtra el estado en ON. Para el segundo, no filtres estado; HAVING permite seleccionar grupos después de contarlos. `>=` significa mayor o igual.

Escribe primero tu predicción, intenta resolverlo y compara por separado cada resultado.

[Rectifica tu solución](14-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

LEFT JOIN conserva lectores aunque no coincidan; el filtro del estado en ON conserva al lector sin coincidencia.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Qué lector sin préstamos debe continuar visible? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Cuenta préstamos cerrados por lector incluyendo ceros. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: LEFT JOIN con cerrado en ON. Completa solo los nombres y valores del caso.
- Intermedia: HAVING COUNT(p.id)>=2. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar suma agrupada y COUNT directo. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
