# 05 · Rectifica tu solución

[Volver al capítulo](../capitulos/05-cambia-filas-y-verifica.md) · [Volver a las pistas](./05-pistas.md)

`START TRANSACTION; INSERT INTO guia_prestamos VALUES (24,'Guía',1); SELECT id,unidades FROM guia_prestamos WHERE id=24; COMMIT;`. La consulta final lista 21/2, 22/4 y 24/1. No repitas con el mismo ID.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** START TRANSACTION; UPDATE ... WHERE id=22; SELECT; ROLLBACK; 22 vuelve a 4.
- **Intermedia:** START TRANSACTION; INSERT INTO guia_prestamos VALUES (24,'Guía',1); COMMIT; ID24 existe.
- **Difícil:** DELETE WHERE id=99 no afecta; DELETE WHERE id=21 se ve dentro y revierte; quedan 21,22,24.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
