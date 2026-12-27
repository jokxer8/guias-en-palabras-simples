# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-disena-y-modifica-una-tabla.md) · [Volver a las pistas](./04-pistas.md)

`ALTER TABLE guia_turnos ADD COLUMN nota VARCHAR(60) NULL;` y `SELECT id, cupos, nota FROM guia_turnos;` → 101, 1, NULL.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** CREATE TABLE reservas_lab(id INT PRIMARY KEY,nombre VARCHAR(40) NOT NULL,estado ENUM('solicitado','confirmado') NOT NULL DEFAULT 'solicitado') ENGINE=InnoDB; INSERT columnas id,nombre para 1 y explícito para 2.
- **Intermedia:** ALTER TABLE reservas_lab ADD COLUMN cupos INT NOT NULL DEFAULT 1; ambos cupos 1.
- **Difícil:** ALTER TABLE reservas_lab ADD COLUMN nota VARCHAR(60); inserta 3 con cupos 2, nota NULL; antiguas notas NULL. SHOW COLUMNS y SELECT verifican.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
