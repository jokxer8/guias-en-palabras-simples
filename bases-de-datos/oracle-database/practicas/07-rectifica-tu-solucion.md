# 07 · Rectifica tu solución

[← Volver al capítulo](../capitulos/07-operaciones-de-filas-y-transacciones.md)

En la sesión autorizada comprueba USER_TABLES y usa un nombre nuevo si reservas_07_lab existe. Mantén autocommit desactivado.

```sql
CREATE TABLE reservas_07_lab (
    id NUMBER PRIMARY KEY,
    plazas NUMBER NOT NULL CHECK (plazas >= 0)
);
INSERT INTO reservas_07_lab (id, plazas) VALUES (1, 3);
INSERT INTO reservas_07_lab (id, plazas) VALUES (2, 5);
COMMIT;
SELECT id, plazas FROM reservas_07_lab WHERE id = 1;
UPDATE reservas_07_lab SET plazas = plazas + 2 WHERE id = 1;
SAVEPOINT ajuste;
SELECT id, plazas FROM reservas_07_lab WHERE id = 2;
DELETE FROM reservas_07_lab WHERE id = 2;
SELECT id, plazas FROM reservas_07_lab ORDER BY id;
ROLLBACK TO SAVEPOINT ajuste;
SELECT id, plazas FROM reservas_07_lab ORDER BY id;
ROLLBACK;
SELECT id, plazas FROM reservas_07_lab ORDER BY id;
```

Espera (1, 5) tras eliminar, (1, 5) y (2, 5) tras volver a la marca; al final (1, 3), (2, 5), los valores confirmados.


## Rectificación de los tres retos 3.0

Rollback total mantiene originales. Tras marca, cambio anterior sigue y segunda reaparece; rollback final recupera ambas originales. No mezcles DDL; autocommit impediría demostrarlo.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/07-operaciones-de-filas-y-transacciones.md)
