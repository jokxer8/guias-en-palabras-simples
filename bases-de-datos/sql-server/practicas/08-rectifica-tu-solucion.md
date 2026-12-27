# 08 · Rectifica tu solución

[← Enunciado](../capitulos/08-recibe-un-lote-en-un-procedimiento.md)

Cartón suma 7 y Tinta suma 3. No debe aparecer Papel: la primera variable no es una tabla permanente ni el procedimiento guarda lo recibido.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** A Papel5,Tinta1.
- **Intermedia:** B Cartón4,Tinta2, no Papel.
- **Difícil:** Entrada y salida suman 6 en cada caso; parámetro READONLY y variable declarada por llamada; no persiste almacenamiento.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

TVP READONLY es entrada de llamada; GROUP BY y SUM por material, tabla de variable nueva por lote. No reutilizar acumulador externo.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
-- Tras preparar el tipo y procedimiento del capítulo en base de laboratorio:
DECLARE @loteA dbo.LoteTallerLab08;
INSERT INTO @loteA(material,unidades) VALUES(N'Papel',2),(N'Papel',3),(N'Tinta',1);
EXEC dbo.ResumenTallerLab08 @lote=@loteA;
SELECT material,SUM(unidades) AS total FROM @loteA GROUP BY material ORDER BY material;
SELECT SUM(unidades) AS totalEntrada FROM @loteA;
DECLARE @loteB dbo.LoteTallerLab08;
INSERT INTO @loteB(material,unidades) VALUES(N'Cartón',4),(N'Tinta',2);
EXEC dbo.ResumenTallerLab08 @lote=@loteB;
SELECT material,SUM(unidades) AS total FROM @loteB GROUP BY material ORDER BY material;
SELECT SUM(unidades) AS totalEntrada FROM @loteB;
~~~
