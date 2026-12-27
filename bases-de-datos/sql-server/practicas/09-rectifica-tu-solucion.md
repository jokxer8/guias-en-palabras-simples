# 09 · Rectifica tu solución

[← Enunciado](../capitulos/09-compara-lecturas-y-planes-con-un-indice.md)

Hay 990 unidades de Tinta. El plan puede diferir porque hay muchas coincidencias; incluso si el plan coincide, no implica que haga la misma cantidad de trabajo. No se exige un operador ni una cantidad fija de lecturas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Papel 10.
- **Intermedia:** Antes/después total10; comparar mensajes IO y plan observado, no inventar ahorro.
- **Difícil:** Tinta990; plan puede escanear por selectividad, registrar lecturas y versión reales.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

STATISTICS IO registra lecturas lógicas; índice puede cambiar plan. Elegir plan depende de selectividad; resultados idénticos son comprobación distinta.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
-- Prepara en sesión nueva la tabla #MovimientosLab09 de 1000 filas según el patrón del capítulo, sin crear todavía su índice.
SET STATISTICS IO ON;
SELECT SUM(unidades) AS total_papel FROM #MovimientosLab09 WHERE material=N'Papel';
CREATE INDEX ix_material_lab31 ON #MovimientosLab09(material);
SELECT SUM(unidades) AS total_papel FROM #MovimientosLab09 WHERE material=N'Papel';
SELECT SUM(unidades) AS total_tinta FROM #MovimientosLab09 WHERE material=N'Tinta';
SET STATISTICS IO OFF;
-- Para comparar Tinta antes/después, usa otra sesión idéntica sin índice y conserva las lecturas lógicas de ambas.
~~~
