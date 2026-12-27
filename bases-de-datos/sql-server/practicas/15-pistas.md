# 15 · Pistas

[Capítulo](../capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md)

Usa un .bak y rutas de archivos nuevos; el nombre del destino por sí solo no evita que una ruta colisione. Verificar filas y verificar permisos son controles independientes.

Anota las decisiones y la predicción antes de consultar la [solución](15-rectifica-tu-solucion.md).


## Pistas de los tres retos independientes

<details><summary>1 · Recuerda la regla</summary>

Una copia restaurada debe compararse valor a valor; EXECUTE AS USER simula usuario, REVERT vuelve a original; HAS_PERMS_BY_NAME consulta permiso efectivo.

</details>

<details><summary>2 · Pregunta antes de actuar</summary>

Que un usuario pueda leer demuestra que no puede modificar? Traslada esa pregunta a los datos nuevos y señala qué caso podría contradecir tu hipótesis.

</details>

<details><summary>3 · Organiza la comprobación</summary>

Primero resuelve: Diseña comprobación de filas y total antes del respaldo. Luego combina con el criterio de la práctica intermedia y contrasta el caso excluido.

</details>

<details><summary>4 · Estructura parcial, por nivel</summary>

- Fácil: SELECT ordenado y SUM de origen. Completa solo los nombres y valores del caso.
- Intermedia: Destino nuevo y cotejo. Comprueba que el primer caso sigue siendo válido.
- Difícil: EXECUTE AS y REVERT, permisos efectivos. Conserva el resultado inicial y prueba el criterio adicional.

</details>

Tras agotar la ayuda, vuelve a intentar el ejercicio; registra la ayuda usada antes de abrir la rectificación.
