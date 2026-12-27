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
