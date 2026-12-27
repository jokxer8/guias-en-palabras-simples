# 15 · Rectifica tu solución

[Capítulo](../capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md) · [Pistas](15-pistas.md)

Sigue el flujo con nombres libres `TallerFinalOrigen`, `TallerFinalDestino`, archivo `taller_final.bak` y rutas nuevas de datos y log. Inserta `(11,N'arandela',3),(12,N'tuerca',5),(13,N'tornillo',1),(14,N'perno',6)`. Resultado esperado: cuatro filas, 15 unidades; los identificadores y nombres deben coincidir. Crea `lector_final WITHOUT LOGIN` con CREATE USER en el destino, GRANT SELECT al objeto dbo.Piezas, adopta esa identidad con EXECUTE AS USER, repite la consulta y HAS_PERMS_BY_NAME para SELECT y UPDATE, y REVERT. Esperado: 1 y 0. Guarda versión, origen/destino, archivo, rutas revisadas, mensaje de restauración, listado completo y resultado de permisos; una evidencia no realizada se anota pendiente. No uses WITH REPLACE ni fuerces una restauración.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT id,nombre,unidades ... ORDER BY id; COUNT3 SUM7.
- **Intermedia:** Respaldo nuevo verificado/restaurado en otra base, repetir las filas y definiciones; no basta VERIFYONLY.
- **Difícil:** CREATE USER sin login de laboratorio; GRANT SELECT ON OBJECT::dbo.Piezas; EXECUTE AS USER, lectura permitida, HAS_PERMS_BY_NAME SELECT1 UPDATE0, REVERT. No probar en cuenta administradora.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

Comparar suma sin IDs no detecta fila cero omitida; RESTORE en base distinta y prueba positiva/negativa. Vuelve identidad original.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
-- Base origen autorizada nueva:
CREATE TABLE dbo.Piezas(id int PRIMARY KEY,nombre nvarchar(40),unidades int);
INSERT INTO dbo.Piezas VALUES(1,N'Cable',5),(2,N'Fusible',2),(3,N'Soporte',0);
SELECT DB_NAME();
SELECT id,nombre,unidades FROM dbo.Piezas ORDER BY id;
SELECT COUNT(*) AS filas,SUM(unidades) AS total FROM dbo.Piezas;
-- Diseño de respaldo con COPY_ONLY/CHECKSUM, VERIFYONLY/FILELISTONLY y RESTORE a base nueva sin REPLACE.
-- En destino, repetir contexto/filas/conteo/definición.
-- Solo si cuenta desechable y administrador de laboratorio autorizados:
CREATE USER lector_piezas_lab WITHOUT LOGIN;
GRANT SELECT ON OBJECT::dbo.Piezas TO lector_piezas_lab;
EXECUTE AS USER='lector_piezas_lab';
SELECT id,nombre,unidades FROM dbo.Piezas ORDER BY id;
SELECT HAS_PERMS_BY_NAME('dbo.Piezas','OBJECT','SELECT') AS puede_leer,HAS_PERMS_BY_NAME('dbo.Piezas','OBJECT','UPDATE') AS puede_editar;
REVERT;
-- SELECT1 y UPDATE0 son esperados; no ejecutes UPDATE para comprobar en producción.
~~~
