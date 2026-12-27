# 15 · Rectifica tu solución

[← Capítulo](../capitulos/15-practica-avanzada-restauracion-verificada-con-innodb.md) · [Pistas](15-pistas.md)

Después de preparar el caso de práctica como indica el capítulo, compara tus consultas con esta propuesta:

```sql
INSERT INTO productos VALUES (3,'Jugo');
INSERT INTO movimientos VALUES (4,3,4),(5,3,6);
SELECT id,nombre FROM productos ORDER BY id;
SELECT id,producto_id,cantidad FROM movimientos ORDER BY id;
SELECT p.id,COUNT(*) AS filas,SUM(m.cantidad) AS unidades
FROM productos AS p JOIN movimientos AS m ON p.id=m.producto_id GROUP BY p.id ORDER BY p.id;
SELECT COUNT(*),SUM(cantidad) FROM movimientos;
```

En origen y destino: productos 1/Agua, 2/Té, 3/Jugo; movimientos 1/1/5, 2/1/2, 3/2/3, 4/3/4, 5/3/6. Resumen 1/2/7, 2/1/3, 3/2/10, total 5/20. Tras repetir los comandos del capítulo con los nombres y archivo nuevos, ejecuta en el destino `INSERT INTO movimientos VALUES (99,999,1);`: debe producir un error de clave externa, y los cinco movimientos deben permanecer. Si acepta la fila, el control de integridad falló. Contrasta SHOW CREATE TABLE de ambos orígenes (los nombres automáticos de restricciones pueden variar); revisa motor y relación, no solo el tamaño del archivo. El volcado de una base no recupera automáticamente usuarios, permisos, configuraciones ni archivos externos.

Explica el resultado con tus palabras y guarda la evidencia. Los resultados son esperados; no se certificó ejecución en servidor.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Producto1 2 filas/5 unidades, producto2 1/7; total 3/12. Exporta con mysqldump --single-transaction --no-tablespaces, archivo nuevo.
- **Intermedia:** Importa con mysql y comprueba SHOW CREATE TABLE y SELECT ordenado; iguales.
- **Difícil:** INSERT de producto inexistente se rechaza; registro de versión, resultado, cuentas y archivos fuera de alcance.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

SHOW CREATE TABLE conserva FK; dato inválido se prueba con restricción activa, no desactivándola. Conteo igual sin cotejar filas no es suficiente.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Base origen desechable nueva; si hay entorno autorizado.
CREATE TABLE productos(id INT PRIMARY KEY,nombre VARCHAR(40)) ENGINE=InnoDB;
CREATE TABLE movimientos(id INT PRIMARY KEY,producto_id INT NOT NULL,cantidad INT NOT NULL,FOREIGN KEY(producto_id) REFERENCES productos(id)) ENGINE=InnoDB;
INSERT INTO productos VALUES(1,'Pan'),(2,'Jugo');
INSERT INTO movimientos VALUES(1,1,2),(2,1,3),(3,2,7);
SELECT producto_id,COUNT(*),SUM(cantidad) FROM movimientos GROUP BY producto_id ORDER BY producto_id;
SELECT COUNT(*),SUM(cantidad) FROM movimientos;
-- Terminal: mysqldump --single-transaction --no-tablespaces -u alumno_lab -p origen_lab > copia-nueva.sql
-- Terminal: mysql -u alumno_lab -p destino_lab < copia-nueva.sql
-- En destino vacío restaurado, confirmar DATABASE() y cotejar las mismas consultas y SHOW CREATE TABLE movimientos;
-- Solo en destino ficticio, prueba inválida: INSERT INTO movimientos VALUES(4,99,1); espera rechazo y vuelve a SELECT.
~~~
