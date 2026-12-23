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
