# 09 · Rectifica tu solución

[← Enunciado](../capitulos/09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md)

Con 3 solo queda Sur,4. El CSV tiene dos líneas: el encabezado nombre,plazas y esa fila. El archivo original conserva Norte y Sur.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** EXECUTE minimo_plazas_lab09 (3) da Oeste 3, Sur 4.
- **Intermedia:** \copy (SELECT nombre,plazas ... WHERE plazas>=3 ORDER BY nombre) TO archivo-nuevo.csv WITH (FORMAT csv, HEADER true); dos filas más encabezado.
- **Difícil:** Mínimo 5 devuelve cero; sólo encabezado es válido si coincide con consulta.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
