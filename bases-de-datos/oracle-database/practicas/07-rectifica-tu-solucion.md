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

## Diagnóstico de la regla y repetición breve

SAVEPOINT permite recuperar cambios posteriores, rollback total restaura último COMMIT. DDL puede confirmar; prueba filas y no solo suma.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
CREATE TABLE cambios_f(id NUMBER PRIMARY KEY,cantidad NUMBER);
INSERT INTO cambios_f VALUES(1,2);
INSERT INTO cambios_f VALUES(2,3);
COMMIT;
UPDATE cambios_f SET cantidad=4 WHERE id=1;
SELECT * FROM cambios_f ORDER BY id;
ROLLBACK;
SELECT * FROM cambios_f ORDER BY id;
CREATE TABLE cambios_i(id NUMBER PRIMARY KEY,cantidad NUMBER);
INSERT INTO cambios_i VALUES(1,5);
INSERT INTO cambios_i VALUES(2,8);
COMMIT;
UPDATE cambios_i SET cantidad=6 WHERE id=1;
SAVEPOINT marca_i;
DELETE FROM cambios_i WHERE id=2;
SELECT * FROM cambios_i ORDER BY id;
ROLLBACK TO marca_i;
SELECT * FROM cambios_i ORDER BY id;
ROLLBACK;
SELECT * FROM cambios_i ORDER BY id;
CREATE TABLE cambios_d(id NUMBER PRIMARY KEY,cantidad NUMBER);
INSERT INTO cambios_d VALUES(7,10);
INSERT INTO cambios_d VALUES(8,4);
COMMIT;
UPDATE cambios_d SET cantidad=12 WHERE id=7;
SAVEPOINT marca_d;
DELETE FROM cambios_d WHERE id=8;
SELECT * FROM cambios_d ORDER BY id;
ROLLBACK TO marca_d;
SELECT * FROM cambios_d ORDER BY id;
ROLLBACK;
SELECT * FROM cambios_d ORDER BY id;
~~~

Fácil durante 1/4,2/3; después 1/2,2/3. Media tras delete solo1/6; rollback a marca 1/6,2/8; total 1/5,2/8. Difícil solo7/12, parcial 7/12,8/4 y total 7/10,8/4. Crea tablas nuevas fuera de transacción, nunca uses DDL durante ensayo. Autocommit debe estar desactivado. Si vuelves al estado inicial con rollback parcial, probablemente ejecutaste rollback total.
