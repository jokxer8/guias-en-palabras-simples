# 12 · Rectifica tu solución

[← Capítulo](../capitulos/12-crea-una-cuenta-con-acceso-de-lectura.md) · [Pistas](12-pistas.md)

Usa una identidad nueva y concede SELECT únicamente sobre la tabla autorizada. Verifica SHOW GRANTS como administrador, consulta esa tabla desde la nueva sesión y confirma que la lectura de la tabla fuera de alcance sea denegada. Una captura de permisos nunca debe incluir contraseñas. Si no tienes laboratorio TLS autorizado, conserva el diseño como ejercicio documental.

Vuelve al capítulo y compara tu predicción. Explica qué cambió sin limitarte a copiar la consulta.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** GRANT SELECT ON cafeteria_lab_permiso.catalogo TO lector restringido a localhost; consulta solo catálogo.
- **Intermedia:** GRANT SELECT ON cafeteria_lab_permiso.facturas TO una segunda cuenta; pedidos deben denegarse.
- **Difícil:** Probar conexión cifrada e identidad según cliente, SELECT autorizado y no autorizado; SHOW GRANTS con administrador, sin secretos. No ejecutar sobre producción.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

GRANT SELECT por objeto, prueba desde cuenta limitada, SHOW GRANTS para revisar alcance; no global ni claves en comando.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Diseño exclusivamente de papel salvo laboratorio autorizado para GRANT:
GRANT SELECT ON cafeteria_lab_permiso.catalogo TO 'lector_catalogo'@'localhost';
GRANT SELECT ON cafeteria_lab_permiso.facturas TO 'lector_facturas'@'localhost';
-- Desde las sesiones limitadas, no del administrador:
SELECT CURRENT_USER();
SELECT * FROM cafeteria_lab_permiso.catalogo;
SELECT * FROM cafeteria_lab_permiso.pedidos_internos; -- denegación esperada lector_catalogo
-- lector_facturas: SELECT * FROM cafeteria_lab_permiso.facturas (permitido).
-- lector_facturas: SELECT * FROM cafeteria_lab_permiso.pedidos_internos (denegado).
SHOW SESSION STATUS LIKE 'Ssl_cipher';
~~~
