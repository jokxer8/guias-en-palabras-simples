# Rectifica tu solución · Ubícate en una sesión de psql

[Volver al capítulo](../capitulos/01-ubicate-en-una-sesion-de-psql.md) · [Pistas](01-pistas.md)

Debe cambiar el nombre de la base; el rol puede coincidir. current_user es el rol efectivo, no un nombre que se deba publicar ni una contraseña.

Si no coincide, vuelve al ejemplo inicial y verifica el contexto antes de repetir el cambio.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT current_database(),current_user; devuelve base y rol efectivos reales.
- **Intermedia:** Ambas fichas tienen bases y roles distintos; conninfo es orden del cliente psql, no SQL.
- **Difícil:** Contrasta conexión, base y rol contra autorización; si no coincide, detente y solicita datos correctos del laboratorio.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

\conninfo es comando de cliente, current_database() y current_user son expresiones del motor. Detente ante una base no autorizada.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
-- Dentro de psql: \conninfo (comando de cliente en su propia línea)
SELECT current_database() AS base_actual,current_user AS rol_efectivo;
-- Fichas A bicicletas_lab/lector_lab y B taller_lab/mantenedor_lab: compara los dos campos.
-- Si alguna no coincide con autorización, detente.
~~~
