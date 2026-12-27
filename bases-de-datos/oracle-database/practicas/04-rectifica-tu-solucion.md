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


## Rectificación de los tres retos 3.0

La inserción válida se conserva tras COMMIT; IDs distintos aunque no consecutivos garantizados. Cada caso inválido debe ser rechazado por su restricción correspondiente; no toques tablas ajenas.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/04-tablas-claves-restricciones-y-secuencias.md)
