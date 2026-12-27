# 03 · Rectifica tu solución: Ordena y filtra resultados

[Vuelve al capítulo](../capitulos/03-ordena-y-filtra-resultados.md)

Después de ejecutar la preparación del capítulo, usa:

```sql
SELECT id FROM prestamos WHERE tema IN ('cocina','huerto') AND dias <= 3
ORDER BY dias ASC, id DESC;
SELECT id FROM prestamos WHERE tema = 'cocina' AND dias BETWEEN 2 AND 5
ORDER BY dias, id;
```

La primera consulta devuelve `3, 1`. La segunda devuelve `1, 4`, incluidos los dos extremos.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** `WHERE tema='cocina' AND dias<=3 ORDER BY id`: 1,6.
- **Intermedia:** `WHERE tema IN ('cocina','huerto') AND dias BETWEEN 2 AND 5 ORDER BY dias,id DESC`: 3,1,6,7,4.
- **Difícil:** Urgentes 1,3,6 con dias<=3 y tema permitido; aparte 5 con IS NULL. El dato ausente no es urgente por sí mismo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
