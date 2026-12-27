# 14 · Rectifica tu solución

[← Capítulo](../capitulos/14-practica-intermedia-informes-multi-tabla.md) · [Pistas](14-pistas.md)

Después de preparar el caso de práctica como indica el capítulo, compara tus consultas con esta propuesta:

```sql
INSERT INTO lectores VALUES (4,'Noa');
INSERT INTO prestamos VALUES (14,1,'abierto'),(15,4,'cerrado');
SELECT l.id,l.nombre,COUNT(p.id) AS cerrados
FROM lectores AS l LEFT JOIN prestamos AS p
ON l.id=p.lector_id AND p.estado='cerrado'
GROUP BY l.id,l.nombre ORDER BY l.id;
SELECT l.id,COUNT(p.id) AS cantidad
FROM lectores AS l LEFT JOIN prestamos AS p ON l.id=p.lector_id
GROUP BY l.id HAVING COUNT(p.id)>=2 ORDER BY l.id;
SELECT COUNT(*) FROM prestamos WHERE estado='cerrado';
```

Ana/1, Luis/0, Eva/0, Noa/1; total cerrado 2. Solo Ana supera el umbral: ID 1/3. Si ambos ceros no están presentes, el informe aún no cumple.

Explica el resultado con tus palabras y guarda la evidencia. 


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** Ana 1,Luis 1,Eva 0,Noa 0 por LEFT JOIN con estado cerrado.
- **Intermedia:** Ana y Luis tienen 2 mediante GROUP BY HAVING COUNT(p.id)>=2.
- **Difícil:** Abiertos Ana 1,Luis 1,Eva 0,Noa 1; suma 3 igual COUNT directo.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
