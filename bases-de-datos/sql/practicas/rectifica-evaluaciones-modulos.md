# Rectifica evaluaciones acumulativas · sql

[Evaluaciones](../EVALUACIONES-POR-MODULOS.md) · [Portada](../README.md)

Los resultados son referencias razonadas, no evidencia de ejecución de estos nuevos casos. Una consulta alternativa es válida si respeta criterios y restricciones. Compara la evidencia, registra qué ayuda necesitaste y repite con otro conjunto antes de afirmar autonomía.

## Módulo 1

**01–04 · Reporte de becas para un centro cultural**

La selección no elimina filas; música IDs 2 y 4 (se excluye 6 por superar límite). Arte tiene 3 filas, 2 mediciones y suma 2; música 3 filas, 3 mediciones y suma 10. NULL no es cero. ORDER BY horas,id hace estable el empate, y la política de posición de NULL debe anotarse.

### Modelo que puedes reproducir

<!-- prueba-modulo-31-1 -->
~~~sql
CREATE TEMP TABLE becas(id INTEGER, area TEXT, horas INTEGER);
INSERT INTO becas VALUES(4,'música',3),(1,'arte',0),(2,'música',3),(3,'arte',NULL),(5,'arte',2),(6,'música',4);
SELECT id,area,horas FROM becas ORDER BY horas,id;
SELECT id FROM becas WHERE area='música' AND horas<=3 ORDER BY id;
SELECT area,COUNT(*),COUNT(horas),SUM(horas) FROM becas GROUP BY area ORDER BY area;
~~~

**Por qué una respuesta incompleta no debe pasar:** Una respuesta que usa <3 pierde 2 y 4; una que omite límite incluye 6. Una que usa COUNT(*) como mediciones asigna a Arte 3 aunque tiene solo 2 valores medidos. Una que omite el ID secundario no garantiza orden. La rectificación detalla SQL ejecutable y casos contrastantes.

**Repetición independiente:** Segunda oportunidad: usa filas 8/arte/NULL,7/arte/0,10/música/2,9/música/2,11/música/3; cambia umbral a 2 horas. Entrega listado ordenado, filtro y resumen.

[Regresa al módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Repasa el capítulo 04](../capitulos/04-agrupa-y-filtra-grupos.md).

## Módulo 2

**05–09 · Revisión de inscritos de un club**

INTERSECT B2; exclusivos mañana A1 y tarde C3. LEFT JOIN con filtro en ON cuenta 1/0/0/1; NOT EXISTS del pago da Eva. UPDATE del ID 3 a confirmado dentro de BEGIN cambia su estado y Tomás tiene 1; ROLLBACK devuelve pendiente y 0.

### Modelo que puedes reproducir

<!-- prueba-modulo-31-2 -->
~~~sql
CREATE TEMP TABLE manana(codigo TEXT);
CREATE TEMP TABLE tarde(codigo TEXT);
INSERT INTO manana VALUES('A1'),('A1'),('B2');
INSERT INTO tarde VALUES('B2'),('C3');
CREATE TEMP TABLE socios(id INTEGER PRIMARY KEY,nombre TEXT);
CREATE TEMP TABLE pagos(id INTEGER PRIMARY KEY,socio_id INTEGER,estado TEXT);
INSERT INTO socios VALUES(1,'Luz'),(2,'Tomás'),(3,'Eva'),(4,'Noa');
INSERT INTO pagos VALUES(1,1,'confirmado'),(2,1,'pendiente'),(3,2,'pendiente'),(4,4,'confirmado');
SELECT codigo FROM manana INTERSECT SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM manana EXCEPT SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM tarde EXCEPT SELECT codigo FROM manana ORDER BY codigo;
SELECT codigo FROM manana UNION SELECT codigo FROM tarde ORDER BY codigo;
SELECT codigo FROM manana UNION ALL SELECT codigo FROM tarde ORDER BY codigo;
SELECT s.id,COUNT(p.id) FROM socios s LEFT JOIN pagos p ON p.socio_id=s.id AND p.estado='confirmado' GROUP BY s.id ORDER BY s.id;
SELECT s.id FROM socios s WHERE NOT EXISTS(SELECT 1 FROM pagos p WHERE p.socio_id=s.id) ORDER BY s.id;
SELECT id,estado FROM pagos ORDER BY id;
BEGIN;
UPDATE pagos SET estado='confirmado' WHERE id=3;
SELECT s.id,COUNT(p.id) FROM socios s LEFT JOIN pagos p ON p.socio_id=s.id AND p.estado='confirmado' GROUP BY s.id ORDER BY s.id;
ROLLBACK;
SELECT id,estado FROM pagos ORDER BY id;
~~~

**Por qué una respuesta incompleta no debe pasar:** LEFT JOIN con filtro WHERE estado='confirmado' pierde Eva y Tomás; COUNT(*) con filtro en ON da 1 incluso sin coincidencia. NOT EXISTS del pago (sin condición de estado) selecciona Eva; no confundir Tomás con Eva. Una modificación sin WHERE cambia varias filas y debe fallar el criterio de seguridad.

**Repetición independiente:** Segunda oportunidad: mañana M1,M1,M2; tarde M2,M3; socios 1 Luis,2 Sol,3 Río, pagos 1/1/pendiente,2/2/confirmado. Realiza la misma separación y revierte el 1.

[Regresa al módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2) · [Repasa el capítulo 09](../capitulos/09-edita-y-revierte-en-una-transaccion.md).

## Módulo 3

**10–15 · Informe de donaciones repetidas**

ROW_NUMBER por código con fila DESC selecciona 2 X,5 Y,7 Z. Vista solo muestra fila/estado; parámetro abierto devuelve 1,3,5,6; cerrado 2,4,7. Plan puede cambiar y salida no debe cambiar; la vista no sustituye protección del archivo ni API de acceso.

### Modelo que puedes reproducir

<!-- prueba-modulo-31-3 -->
~~~sql
CREATE TABLE donaciones(fila INTEGER,codigo TEXT,estado TEXT);
INSERT INTO donaciones VALUES(1,'X','abierto'),(2,'X','cerrado'),(3,'Y','abierto'),(4,'Z','cerrado'),(5,'Y','abierto'),(6,'Z','abierto'),(7,'Z','cerrado');
SELECT fila,codigo,ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY fila DESC) AS n FROM donaciones ORDER BY codigo,n;
WITH orden AS(SELECT fila,codigo,ROW_NUMBER() OVER(PARTITION BY codigo ORDER BY fila DESC) AS n FROM donaciones)
SELECT fila,codigo FROM orden WHERE n=1 ORDER BY codigo;
CREATE VIEW informe AS SELECT fila,estado FROM donaciones;
SELECT fila,estado FROM informe WHERE estado=?1 ORDER BY fila;
EXPLAIN QUERY PLAN SELECT fila,estado FROM informe WHERE estado='abierto';
CREATE INDEX ix_estado ON donaciones(estado);
EXPLAIN QUERY PLAN SELECT fila,estado FROM informe WHERE estado='abierto';
SELECT COUNT(*) FROM donaciones;
~~~

Para la consulta parametrizada, usa .parameter init y .parameter set ?1 con los valores de estado abierto y cerrado en la consola, o el enlazado de valores de tu API. El verificador enlaza ambas entradas con sqlite3; no ejecuta las órdenes de consola.

**Por qué una respuesta incompleta no debe pasar:** MIN(fila) o ROW_NUMBER ascendente selecciona la primera y falla para X/Y/Z; quitar PARTITION BY selecciona una sola fila total. El conjunto abierto no debe igualar cerrado. Una vista que expone código incumple minimización; una vista no da seguridad de archivo por sí sola.

**Repetición independiente:** Segunda oportunidad: filas 1/A/abierto,2/A/cerrado,3/B/abierto,4/B/cerrado,5/C/abierto. Repite selección de últimas y comparación de plan en una copia nueva.

[Regresa al módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Repasa el capítulo 15](../capitulos/15-practica-avanzada-auditoria-reproducible-de-prestamos.md).

**Comprobación técnica 3.1:** [verificador reproducible](verificar_modelos_31.py) extrae los bloques literalmente de estas tres evaluaciones y de las rectificaciones 02–15; 115 comprobaciones en conjunto, incluidas 12 consultas deliberadamente incompletas detectadas. Motor SQLite 3.55.0, Python 3.12.16, memoria aislada Linux; no prueba consola, tiempos ni otros motores.
