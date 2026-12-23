# 15 · Rectifica tu solución

[← Capítulo](../capitulos/15-practica-avanzada-auditoria-reproducible-de-prestamos.md) · [Pistas](15-pistas.md)

Después de preparar el caso de práctica como indica el capítulo, compara tus consultas con esta propuesta:

```sql
INSERT INTO eventos VALUES (5,103,2,'abierto'),(6,103,2,'cerrado'),(7,104,8,'abierto');
SELECT codigo,cantidad FROM duplicados ORDER BY codigo;
SELECT e.fila FROM eventos AS e WHERE NOT EXISTS
(SELECT 1 FROM lectores AS l WHERE l.id=e.lector_id) ORDER BY e.fila;
SELECT estado,COUNT(*) FROM eventos GROUP BY estado ORDER BY estado;
SELECT COUNT(*) FROM eventos;
BEGIN;
UPDATE eventos SET lector_id=1 WHERE fila=7;
SELECT lector_id FROM eventos WHERE fila=7;
ROLLBACK;
SELECT lector_id FROM eventos WHERE fila=7;
```

Códigos 100/2 y 103/2; huérfanas 3 y 7; abierto/5 y cerrado/2; total 7; lector de fila 7 pasa de 8 a 1 en el ensayo y vuelve a 8. Antes de decidir un duplicado, consulta el comprobante de préstamo y sus cambios de estado: dos estados distintos pueden representar eventos legítimos. El informe contiene evidencia, no una autorización de reparación.

Explica el resultado con tus palabras y guarda la evidencia. 
