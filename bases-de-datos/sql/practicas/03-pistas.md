# 03 · Pistas: Ordena y filtra resultados

[Vuelve al capítulo](../capitulos/03-ordena-y-filtra-resultados.md)

Aplica `DESC` al identificador, no a los días. `BETWEEN` incluye ambos extremos.

Predice las filas antes de ejecutar la consulta. [Rectifica tu solución](03-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

IN recibe una lista entre paréntesis; <= incluye el límite; AND requiere ambas condiciones; DESC invierte el orden.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Con dos plazos iguales, qué ID decide el empate? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Lista los IDs de cocina con hasta tres días. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: WHERE con tema y <=. Completa solo los nombres y valores del caso.
- Intermedia: IN y BETWEEN más dos columnas de orden. Comprueba que el primer caso sigue siendo válido.
- Difícil: Informe separado con IS NULL. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
