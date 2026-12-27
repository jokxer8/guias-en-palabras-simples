# 10 · Rectifica tu solución

[Volver al capítulo](../capitulos/10-diagnostica-una-base-local.md)

`CREATE TABLE salones (capacidad INT);` y `SHOW TABLES;` muestran ambas tablas; `SHOW COLUMNS FROM salones;` muestra `capacidad`.

Revisión documental con el manual oficial de MySQL 8.4. Ejecución pendiente.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT DATABASE() debe mostrar aula_revision; SHOW TABLES muestra materiales,salas.
- **Intermedia:** SHOW COLUMNS FROM salas indica capacidad INT, además de id.
- **Difícil:** Primero contexto, luego lista; ausencia puede ser objeto inexistente o falta de acceso; confirma con propietario y no ajutes producción.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
