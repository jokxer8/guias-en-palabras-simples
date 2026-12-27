# 11 · Pistas

[Volver al capítulo](../capitulos/11-respalda-y-restaura-una-copia.md)

1. Anota primero lo que esperas observar.
2. Un archivo de volcado representa el momento de la exportación, no una sincronización.

[Rectifica tu solución](./11-rectifica-tu-solucion.md)


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

mysqldump exporta SQL y mysql en terminal lo importa en una base; > escribe un archivo y < lo lee; verifica origen y destino.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Una copia restaurada cambia automáticamente cuando modificas origen? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Diseña y realiza si hay entorno la exportación a archivo nuevo y restauración en destino vacío. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: mysqldump origen y archivo nuevo. Completa solo los nombres y valores del caso.
- Intermedia: mysql destino y SELECT ordenado. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar cambio posterior del origen. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
