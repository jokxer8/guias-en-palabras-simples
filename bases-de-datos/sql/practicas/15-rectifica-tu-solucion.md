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


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** GROUP BY codigo HAVING COUNT(*)>1 devuelve 100/2,102/2.
- **Intermedia:** NOT EXISTS devuelve filas 3 y 6; abiertos 4 cerrados 2 total 6.
- **Difícil:** BEGIN UPDATE fila 6 a lector 1, muestra relación válida, ROLLBACK devuelve lector 8; ambos códigos repetidos se conservan. Se requiere confirmar origen y regla de negocio.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
