# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-cambia-filas-y-verifica.md) · [Volver a las pistas](./05-pistas.md)

`START TRANSACTION; INSERT INTO guia_prestamos VALUES (24,'Guía',1); SELECT id,unidades FROM guia_prestamos WHERE id=24; COMMIT;`. La consulta final lista 21/2, 22/4 y 24/1. No repitas con el mismo ID.
