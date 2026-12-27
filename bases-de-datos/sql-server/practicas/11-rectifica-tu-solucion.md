# 11 · Rectifica tu solución

[Capítulo](../capitulos/11-comprueba-una-copia-antes-de-restaurar.md) · [Pistas](11-pistas.md)

Restaura cada copia con un nombre y archivos nuevos en el laboratorio; consulta el identificador del último turno. El resultado distingue las versiones aunque ambas copias se hayan verificado.

Compara primero con tu predicción y explica qué condición hizo cambiar, o no, el resultado.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** BACKUP DATABASE GuiasCopiaNueva TO DISK = N'ruta nueva' WITH COPY_ONLY,CHECKSUM; solo ruta servidor y laboratorio.
- **Intermedia:** RESTORE VERIFYONLY FROM DISK=... WITH CHECKSUM; RESTORE FILELISTONLY muestra archivos lógicos y físicos.
- **Difícil:** Destino nuevo no sobrescribir; comparar datos, definiciones, acceso positivo y negativo; VERIFYONLY no ejecuta consulta ni prueba restauración.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
