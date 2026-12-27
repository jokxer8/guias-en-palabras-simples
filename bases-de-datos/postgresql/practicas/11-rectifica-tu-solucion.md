# 11 · Rectifica tu solución

[Capítulo](../capitulos/11-restaura-una-copia-en-una-base-aislada.md) · [Pistas](11-pistas.md)

La copia anterior devuelve dos filas; la copia creada después del nuevo INSERT devuelve tres. Verifica los nombres con ORDER BY y no mezcles los destinos.

Compara primero con tu predicción y explica qué condición hizo cambiar, o no, el resultado.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** createdb origen/destino nuevos; pg_dump -Fc -f archivo nuevo origen; pg_restore -d destino archivo.
- **Intermedia:** SELECT id,nombre ... ORDER BY id y COUNT(*) coinciden; compara definición de tabla.
- **Difícil:** Origen cuatro, destino tres; no demuestra cuentas del clúster, archivos externos ni recuperación total.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
