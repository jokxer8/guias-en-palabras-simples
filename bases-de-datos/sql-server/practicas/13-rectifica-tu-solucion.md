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

## Diagnóstico de la regla y repetición breve

Usa <5, >=5 como complementarios para valores no NULL; CASE puede clasificar explícitamente NULL si se admite.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
CREATE TABLE #piezas31(nombre nvarchar(40),existencias int);
INSERT INTO #piezas31 VALUES(N'cable',5),(N'fusible',0),(N'soporte',3),(N'tornillo',8);
SELECT nombre,existencias FROM #piezas31 WHERE existencias<5 ORDER BY nombre;
SELECT COUNT(*),SUM(existencias) FROM #piezas31;
SELECT nombre,existencias FROM #piezas31 WHERE existencias>=5 ORDER BY nombre;
SELECT COUNT(*) FROM #piezas31 WHERE existencias<5;
SELECT COUNT(*) FROM #piezas31 WHERE existencias>=5;
~~~
