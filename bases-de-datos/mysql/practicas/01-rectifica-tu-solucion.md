# Rectifica tu solución · Identifica tu servidor y la base seleccionada

[Volver al capítulo](../capitulos/01-identifica-tu-servidor-y-tu-base.md) · [Pistas](01-pistas.md)

VERSION() devuelve la versión del motor en ambos casos; dos servidores distintos pueden devolver el mismo valor. DATABASE() respeta el contexto de cada sesión, y seleccionar una base no crea la base ni altera sus tablas.

Si no coincide, vuelve al ejemplo inicial y verifica el contexto antes de repetir el cambio.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** SELECT VERSION(), DATABASE(); puede mostrar NULL como base.
- **Intermedia:** Misma versión, base B cafeteria_lab, A NULL; si no hay dos sesiones, lectura.
- **Difícil:** La sesión C muestra la misma versión y cafeteria_lab, pero el perfil B-externo es distinto de A-laboratorio: detente. VERSION() y DATABASE() no autentican el destino; coteja host/puerto o perfil autorizado, sin revelar datos reales.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

VERSION() devuelve versión, no identidad; DATABASE() puede devolver NULL. USE selecciona una base autorizada existente, no concede acceso.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
SELECT VERSION() AS version_servidor,DATABASE() AS base_actual;
-- Caso de papel A: 8.4 / NULL; B: 8.4 / cafeteria_lab.
-- Si base_actual es distinta del laboratorio aprobado, detén la sesión.
~~~
