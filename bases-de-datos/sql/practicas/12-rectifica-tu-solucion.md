# 12 · Rectifica tu solución

[← Capítulo](../capitulos/12-consulta-con-parametros-y-permisos-minimos.md) · [Pistas](12-pistas.md)

En sqlite3 ejecuta `.parameter set ?1 "'pendiente'"` y repite el SELECT. Resultado: ninguna fila. Un resultado vacío no es un fallo de sintaxis ni un registro con NULL.

Vuelve al capítulo y compara tu predicción. Explica qué cambió sin limitarte a copiar la consulta.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Las consultas y criterios numéricos de esta rectificación se contrastaron con SQLite 3.55.0 en memoria. Los procesos manuales y otros motores no están certificados.

- **Fácil:** El enlace de pendiente devuelve 4.
- **Intermedia:** Abierto devuelve 1,3,5; el inexistente no filas.
- **Difícil:** Enlace de dato separado de SQL; acceso de lectura al archivo y política de la aplicación protegen la escritura; SQLite no tiene GRANT por usuario.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
