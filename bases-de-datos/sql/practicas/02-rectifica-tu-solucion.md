# 02 · Rectifica tu solución: Nombra columnas y entiende los tipos y NULL

[Vuelve al capítulo](../capitulos/02-nombra-columnas-tipos-y-null.md)

Después de ejecutar la preparación del capítulo, usa:

```sql
SELECT codigo FROM inventario WHERE revisiones = 0;
SELECT codigo FROM inventario WHERE revisiones = NULL;
```

La primera consulta devuelve `007`. La segunda no devuelve filas, porque la comparación con `NULL` no da verdadero.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** `WHERE revisiones=0 ORDER BY codigo` devuelve 007,009.
- **Intermedia:** `IS NULL` devuelve 011,042; `IS NOT NULL` devuelve 007,009,105.
- **Difícil:** `= NULL` no da verdadero; 2+3=5 y los códigos siguen siendo texto.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
