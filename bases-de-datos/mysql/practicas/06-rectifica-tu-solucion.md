# 06 · Rectifica tu solución

[Volver al capítulo](../capitulos/06-resume-pedidos-y-clientes.md) · [Pistas](./06-pistas.md)

Antes de ORDER BY, agrega `HAVING COUNT(p.id) >= 2`. Solo sale Marta.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Marta 2, Luis 2, Ana 0, Noa 0.
- **Intermedia:** GROUP BY cliente HAVING COUNT(p.id)>=2: Marta 40, Luis 22.
- **Difícil:** 4 clientes, 2 sin pedidos; suma 4 pedidos, importe 62; COUNT(*) da 1 para cliente vacío.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.
