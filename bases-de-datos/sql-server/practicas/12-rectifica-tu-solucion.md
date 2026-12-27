# 12 · Rectifica tu solución

[Capítulo](../capitulos/12-separa-roles-privacidad-y-operacion.md) · [Pistas](12-pistas.md)

Vista con `codigo` y `existencias`; un SELECT sobre ella debe responder, y leer la tabla con `precio` debe fallar. Si el usuario de prueba ya tiene acceso general a datos, la prueba no demuestra aislamiento. Anota usuario, rol, objeto y resultado; mantén separadas las pruebas de restauración y auditoría.

Compara primero con tu predicción. Los resultados son esperados, no pruebas realizadas.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** CREATE VIEW dbo.insumos_almacen AS SELECT codigo,existencias FROM dbo.insumos; lote independiente.
- **Intermedia:** Con permiso SELECT sobre vista, consultar vista debe pasar y consultar coste_interno de tabla debe denegarse.
- **Difícil:** Revisar identidad, roles, permisos efectivos y propiedad con administrador; no usar administrador como lector; cifrado y respaldos son controles distintos.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

GRANT SELECT a vista no implica revocar permisos de tabla otorgados en otro lugar; comprobar identidad y consulta denegada; no administrador.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Este procedimiento es una resolución documental. Ejecuta solo si dispones de base desechable autorizada, confirma identidad y conserva las restricciones de la lección. Las instrucciones de papel o de preparación se mantienen como comentarios; adapta únicamente nombres y ubicaciones de tu propio laboratorio.

~~~sql
-- Diseño exclusivo para esquema y usuario de laboratorio desechable nuevo:
-- La tabla de origen tiene codigo,existencias,coste_interno.
CREATE VIEW dbo.insumos_almacen AS SELECT codigo,existencias FROM dbo.insumos;
-- En lote separado, permiso de lectura solo vista al usuario limitado autorizado.
GRANT SELECT ON OBJECT::dbo.insumos_almacen TO lector_insumos_lab;
-- Desde identidad limitada:
SELECT USER_NAME();
SELECT codigo,existencias FROM dbo.insumos_almacen;
SELECT coste_interno FROM dbo.insumos; -- debe denegarse.
-- Si no se deniega, comprueba membresías y permisos efectivos en papel con administrador autorizado.
~~~
