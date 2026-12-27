# 15 · Pistas

[Capítulo](../capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md)

Usa nombres nuevos y un archivo distinto. El filtro > 1 excluye las estaciones de 0 y 1. Éxito del comando, comparación por identificador y comprobación de permisos son evidencias distintas.

Anota las decisiones y la predicción antes de consultar la [solución](15-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

pg_restore --list muestra objetos, --exit-on-error detiene ante error; --no-owner y --no-privileges omiten propietarios y concesiones de origen.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

El mismo total basta si se cambió un nombre de estación? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Respalda el origen a archivo nuevo y registra el inventario si hay entorno. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: pg_restore --list del archivo. Completa solo los nombres y valores del caso.
- Intermedia: Destino vacío y --exit-on-error. Comprueba que el primer caso sigue siendo válido.
- Difícil: Comparar datos y revisar permisos por separado. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
