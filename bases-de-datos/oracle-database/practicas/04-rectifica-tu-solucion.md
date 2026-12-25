# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-tablas-claves-restricciones-y-secuencias.md)

```sql
INSERT INTO reservas_lab (id, actividad, dia, asistentes)
VALUES (reservas_seq_lab.NEXTVAL, 'Debate', DATE '2027-01-09', 4);
COMMIT;
SELECT id, actividad, asistentes FROM reservas_lab;
```

Esperamos Lectura y Debate, con tres y cuatro asistentes. En otra sentencia:

```sql
INSERT INTO reservas_lab (id, actividad, dia, asistentes)
VALUES (1, 'Prueba', DATE '2027-01-09', 1);
```

Debe fallar por la clave primaria. Luego:

```sql
ROLLBACK;
SELECT id, actividad, asistentes FROM reservas_lab;
```

Las dos filas confirmadas permanecen; el número de Debate puede tener un hueco por el intento anterior. No vuelvas a insertar si ya hiciste esta solución.

Resultados esperados; ejecución pendiente.
