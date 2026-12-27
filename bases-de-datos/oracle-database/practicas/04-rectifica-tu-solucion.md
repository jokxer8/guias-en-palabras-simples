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

## Diagnóstico de la regla y repetición breve

PK identidad única, NOT NULL obliga dato, CHECK valida dominio; secuencia suministra valores y puede dejar huecos.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~sql
CREATE TABLE visitas_lab(id NUMBER PRIMARY KEY, actividad VARCHAR2(40) NOT NULL,cantidad NUMBER CHECK(cantidad>=0));
INSERT INTO visitas_lab VALUES(1,'Lectura',0);
SELECT id,actividad,cantidad FROM visitas_lab;
COMMIT;
CREATE TABLE reservas_lab(id NUMBER PRIMARY KEY, actividad VARCHAR2(40) NOT NULL,cantidad NUMBER CHECK(cantidad>=0));
CREATE SEQUENCE seq_reservas_lab START WITH 10 INCREMENT BY 1;
INSERT INTO reservas_lab VALUES(seq_reservas_lab.NEXTVAL,'Museo',4);
INSERT INTO reservas_lab VALUES(seq_reservas_lab.NEXTVAL,'Danza',2);
COMMIT;
SELECT id,actividad,cantidad FROM reservas_lab ORDER BY id;
CREATE TABLE visitas_limite(id NUMBER PRIMARY KEY, actividad VARCHAR2(40) NOT NULL,cantidad NUMBER CHECK(cantidad>=0));
INSERT INTO visitas_limite VALUES(1,'Arte',0);
INSERT INTO visitas_limite VALUES(2,'Lectura',4);
COMMIT;
INSERT INTO visitas_limite VALUES(1,'Otra',2);
INSERT INTO visitas_limite VALUES(3,NULL,1);
INSERT INTO visitas_limite VALUES(4,'Teatro',-1);
SELECT id,actividad,cantidad FROM visitas_limite ORDER BY id;
~~~

Los tres INSERT al final son ensayos intencionalmente inválidos, ejecuta uno por uno en esquema desechable. Deben rechazar PK duplicada, obligatoria NULL y CHECK negativo. Antes de esos ensayos COMMIT de válidas; coteja las dos originales. Secuencia devuelve IDs diferentes sin prometer que sigan 10,11 tras fallos. CHECK acepta cero, no presupongas que rechaza NULL; si el requisito exige cantidad conocida añade NOT NULL solo en esquema nuevo autorizado.
