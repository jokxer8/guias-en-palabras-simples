# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-esquemas-claves-y-numeracion.md) · [Volver a las pistas](./05-pistas.md)

`SELECT comprobante, COUNT(*) AS usos FROM dbo.OrdenGuia05 GROUP BY comprobante HAVING COUNT(*) > 1;` → cero filas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** IDENTITY para clave interna, comprobante int NOT NULL UNIQUE, detalle nvarchar.
- **Intermedia:** SEQUENCE AS int START WITH 2000 INCREMENT BY 1 y NEXT VALUE FOR; revisión esperada 2000,2001.
- **Difícil:** Comprueba GROUP BY comprobante HAVING COUNT(*)>1 vacío; rechazo duplicado en ensayo separado y rollback; no presupone reutilización de valores.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

IDENTITY genera identificador, UNIQUE aplica exclusividad, SEQUENCE obtiene valores independientes de persistencia; no asegurar números sin huecos.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
-- Diseño de papel, solo ejecutar en base desechable nueva con permisos específicos.
CREATE SEQUENCE dbo.SeqOrden31 AS int START WITH 2000 INCREMENT BY 1;
CREATE TABLE dbo.Orden31(orden_id int IDENTITY PRIMARY KEY,comprobante int NOT NULL UNIQUE,detalle nvarchar(60));
INSERT INTO dbo.Orden31(comprobante,detalle) VALUES(NEXT VALUE FOR dbo.SeqOrden31,N'Recepción');
INSERT INTO dbo.Orden31(comprobante,detalle) VALUES(NEXT VALUE FOR dbo.SeqOrden31,N'Entrega');
SELECT orden_id,comprobante,detalle FROM dbo.Orden31 ORDER BY orden_id;
SELECT comprobante,COUNT(*) FROM dbo.Orden31 GROUP BY comprobante HAVING COUNT(*)>1;
-- Ensayo separado en transacción: comprobar el valor real del primer comprobante antes de intentar repetirlo; espera rechazo y revierte.
~~~
