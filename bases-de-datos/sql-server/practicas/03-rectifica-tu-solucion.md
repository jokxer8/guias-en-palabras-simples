# Rectifica tu solución · 03

[Volver al capítulo](../capitulos/03-consultas-alias-orden-y-paginacion.md)

En la consulta del capítulo, cambia solo la última línea:

```sql
OFFSET 2 ROWS FETCH NEXT 2 ROWS ONLY;
```

La página 2 contiene **101 · Piñón · 24.50**. Hay tres filas tras filtrar; las dos primeras ya aparecieron en la página 1. `FETCH NEXT 2` devuelve como máximo dos filas, sin inventar otra.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** IDs 102,103,105,101.
- **Intermedia:** Página1 OFFSET0 filas 102,103; página2 OFFSET2 filas105,101.
- **Difícil:** La unión de páginas cubre exactamente 4; los empates de precio se resuelven con ID.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
