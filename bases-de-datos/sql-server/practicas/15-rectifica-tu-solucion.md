# 15 · Rectifica tu solución

[Capítulo](../capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md) · [Pistas](15-pistas.md)

Sigue el flujo con nombres libres `TallerFinalOrigen`, `TallerFinalDestino`, archivo `taller_final.bak` y rutas nuevas de datos y log. Inserta `(11,N'arandela',3),(12,N'tuerca',5),(13,N'tornillo',1),(14,N'perno',6)`. Resultado esperado: cuatro filas, 15 unidades; los identificadores y nombres deben coincidir. Crea `lector_final WITHOUT LOGIN` con CREATE USER en el destino, GRANT SELECT al objeto dbo.Piezas, adopta esa identidad con EXECUTE AS USER, repite la consulta y HAS_PERMS_BY_NAME para SELECT y UPDATE, y REVERT. Esperado: 1 y 0. Guarda versión, origen/destino, archivo, rutas revisadas, mensaje de restauración, listado completo y resultado de permisos; una evidencia no realizada se anota pendiente. No uses WITH REPLACE ni fuerces una restauración.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.
