# 04 · Rectifica tu solución

[Volver al capítulo](../capitulos/04-disena-y-modifica-una-tabla.md) · [Volver a las pistas](./04-pistas.md)

`ALTER TABLE guia_turnos ADD COLUMN nota VARCHAR(60) NULL;` y `SELECT id, cupos, nota FROM guia_turnos;` → 101, 1, NULL.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** CREATE TABLE reservas_lab(id INT PRIMARY KEY,nombre VARCHAR(40) NOT NULL,estado ENUM('solicitado','confirmado') NOT NULL DEFAULT 'solicitado') ENGINE=InnoDB; INSERT columnas id,nombre para 1 y explícito para 2.
- **Intermedia:** ALTER TABLE reservas_lab ADD COLUMN cupos INT NOT NULL DEFAULT 1; ambos cupos 1.
- **Difícil:** ALTER TABLE reservas_lab ADD COLUMN nota VARCHAR(60); inserta 3 con cupos 2, nota NULL; antiguas notas NULL. SHOW COLUMNS y SELECT verifican.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

INSERT omite columna para usar DEFAULT; NULL explícito no es DEFAULT. ALTER puede confirmar transacciones; verificar SHOW CREATE TABLE y filas.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
CREATE TABLE reservas_lab(id INT PRIMARY KEY,nombre VARCHAR(40) NOT NULL,estado ENUM('solicitado','confirmado') NOT NULL DEFAULT 'solicitado') ENGINE=InnoDB;
INSERT INTO reservas_lab(id,nombre) VALUES(1,'Sala A');
INSERT INTO reservas_lab(id,nombre,estado) VALUES(2,'Sala B','confirmado');
SELECT * FROM reservas_lab ORDER BY id;
ALTER TABLE reservas_lab ADD COLUMN cupos INT NOT NULL DEFAULT 1;
SELECT * FROM reservas_lab ORDER BY id;
ALTER TABLE reservas_lab ADD COLUMN nota VARCHAR(60);
INSERT INTO reservas_lab(id,nombre,cupos) VALUES(3,'Sala C',2);
SHOW COLUMNS FROM reservas_lab;
SELECT * FROM reservas_lab ORDER BY id;
~~~
