# Rectifica evaluaciones acumulativas · sql

[Evaluaciones](../EVALUACIONES-POR-MODULOS.md) · [Portada](../README.md)

Los resultados son referencias razonadas, no evidencia de ejecución de estos nuevos casos. Una consulta alternativa es válida si respeta criterios y restricciones. Compara la evidencia, registra qué ayuda necesitaste y repite con otro conjunto antes de afirmar autonomía.

## Módulo 1

**01–04 · Reporte de becas para un centro cultural**

La selección conserva las ocho filas; música IDs 2, 4 y 12. El 12 tiene 1 hora (interior), 2 y 4 tienen 3 (límite), 6 tiene 4 (excede el límite) y 13 tiene NULL (dato desconocido; no se puede afirmar que tiene hasta 3 horas). Arte tiene 3 filas, 2 mediciones y suma 2; música 5 filas, 4 mediciones y suma 11. En SQLite como aquí se utiliza, dos NULL aparecen primero, ordenados por ID; ORDER BY horas,id también ordena los empatados de 3 horas por ID. Cero y NULL son distintos.

### Modelo que puedes reproducir

<!-- prueba-modulo-31-1 -->
~~~sql
CREATE TEMP TABLE becas(id INTEGER, area TEXT, horas INTEGER);
INSERT INTO becas VALUES(4,'música',3),(1,'arte',0),(2,'música',3),(3,'arte',NULL),(5,'arte',2),(6,'música',4),(12,'música',1),(13,'música',NULL);
SELECT id,area,horas FROM becas ORDER BY horas,id;
SELECT id FROM becas WHERE area='música' AND horas<=3 ORDER BY id;
SELECT area,COUNT(*),COUNT(horas),SUM(horas) FROM becas GROUP BY area ORDER BY area;
~~~

**Por qué una respuesta incompleta no debe pasar:** La tabla muestra cuatro defectos razonables y las filas que los hacen visibles. La secuencia correcta de IDs es 2, 4, 12.

| Error | Resultado del filtro equivocadamente | Prueba discriminante |
|---|---|---|
| Igualdad (=3) en vez de incluir valores interiores | 2, 4 | No aparece 12 |
| Desigualdad estricta (<3) | 12 | Desaparecen 2 y 4 |
| Sin filtro de horas | 2, 4, 6, 12, 13 | Se incluye el valor superior 6 y el desconocido 13 |
| Convertir NULL a cero mediante COALESCE | 2, 4, 12, 13 | Se incluye incorrectamente el 13 |

Una respuesta que use COUNT(*) para mediciones también falla: arte tendría 3 en vez de 2, música 5 en vez de 4. Una que omita el ID secundario no garantiza el orden. En el caso de ensayo se ve primero el 4 antes del 2 si falta ese criterio; los resultados de otras ejecuciones no garantizan orden sin ORDER BY completo. Verifica las pruebas con el modelo restaurado después de probar cada defecto.

**Repetición independiente:** [vuelve al segundo intento del módulo](../EVALUACIONES-POR-MODULOS.md#módulo-1) y entrega la consulta sin mirar este bloque. Después compara.

<details>
<summary>Rectificación del segundo intento: abre solo después de resolver</summary>

<!-- prueba-modulo-31-1-repeticion -->
~~~sql
CREATE TEMP TABLE becas(id INTEGER, area TEXT, horas INTEGER);
INSERT INTO becas VALUES(8,'arte',NULL),(7,'arte',0),(10,'música',2),(9,'música',2),(11,'música',3),(14,'música',1),(15,'música',NULL);
SELECT id,area,horas FROM becas ORDER BY horas,id;
SELECT id FROM becas WHERE area='música' AND horas<=2 ORDER BY id;
SELECT area,COUNT(*),COUNT(horas),SUM(horas) FROM becas GROUP BY area ORDER BY area;
~~~

Orden de IDs del listado: 8, 15, 7, 14, 9, 10, 11. Filtro: 9, 10, 14. Arte tiene 2 filas, 1 medición y suma 0; música 5 filas, 4 mediciones y suma 8. Con igualdad (=2) se pierde 14; con desigualdad estricta (<2) se pierden 9 y 10. Si se omite el filtro entran 11 y 15; si se trata NULL como cero entra 15. Si COUNT(*) se confunde con mediciones, se cuentan indebidamente los valores desconocidos en ambos grupos.

</details>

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

**Comprobación técnica 3.1 (histórica, antes de añadir las filas discriminantes):** [verificador reproducible](verificar_modelos_31.py) extrae los bloques literalmente de estas tres evaluaciones y de las rectificaciones 02–15; 115 comprobaciones en conjunto, incluidas 12 consultas deliberadamente incompletas detectadas. Motor SQLite 3.55.0, Python 3.12.16, memoria aislada Linux; no prueba consola, tiempos ni otros motores.

**Contraprueba 3.2 (27/12/2026):** el mismo [verificador](verificar_modelos_31.py) compara las dos preparaciones literales con los modelos, prueba ambas oportunidades y restaura cada consulta correcta tras seis mutaciones por conjunto. Resultado total: 152 comprobaciones agrupadas, 29 detecciones deliberadamente incorrectas (incluidos el repaso del capítulo 03 y las 12 históricas; el total cuenta controles repetidos, no competencias diferentes). SQLite 3.55.0/Python 3.12.16/Linux, conexiones desechables. Sin ejecución de otros motores ni observación pedagógica.
