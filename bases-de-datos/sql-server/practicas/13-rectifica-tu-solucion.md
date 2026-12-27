# 13 · Rectifica tu solución

[Capítulo](../capitulos/13-practica-facil-consulta-el-catalogo.md) · [Pistas](13-pistas.md)

Solo aparece tornillo 1; hay 3 filas y 9 unidades en total. Repaso: identifica instancia/base (01), confirma Unicode (02), ordena y nombra columnas (03), clasifica una fecha (04), define una clave por pieza (05), combina y suma movimientos ficticios (06), compara campos extraídos de JSON/XML (07), define entrada y salida de un procedimiento (08), compara resultado y plan antes/después de índice (09), ensaya reversión en laboratorio (10), verifica archivo y distingue recuperación (11), comprueba permiso permitido y rechazado (12). Guarda consultas y resultados; documentar un caso no demuestra que se ejecutó.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Fusible0, soporte3.
- **Intermedia:** COUNT(*)=4,SUM(existencias)=16.
- **Difícil:** Complemento cable5,tornillo8; 2+2=4 y sumas 3+13=16.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
