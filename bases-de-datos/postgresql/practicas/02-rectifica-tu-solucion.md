# 02 · Rectifica tu solución

[Volver al capítulo](../capitulos/02-elige-tipos-exactos-y-booleanos.md)

```sql
WITH estaciones(nombre, tarifa, abierta) AS (
  VALUES ('Centro', 1.20::numeric(5,2), true),
         ('Parque', 0.80::numeric(5,2), false),
         ('Río',    1.00::numeric(5,2), NULL::boolean)
)
SELECT nombre, tarifa FROM estaciones WHERE abierta IS FALSE;
```

**Comprobación esperada:** Una fila: Parque, 0.80. Río no está confirmada como cerrada. IS NOT TRUE sí incluiría a Río; esa condición responde otra pregunta.


## Rectificación de los tres retos independientes

Contrasta estas respuestas con tu hipótesis, no con la forma exacta de escribir el SQL. Una consulta distinta es válida si respeta las restricciones, devuelve lo mismo y conserva los datos cuando corresponde. Los resultados nuevos son esperados por análisis, no nuevas ejecuciones.

- **Fácil:** Tarifas 2.20,1.70,2.00.
- **Intermedia:** abierta IS TRUE Centro; IS NULL Río.
- **Difícil:** Parque IS FALSE; Río pendiente. No sustituir NULL por false sin criterio.

Si no coincide, reconstruye los datos originales en una sesión desechable, comprueba cada condición por separado y repite. Conserva la evidencia de lo que cambiaste y qué no cambió; una solución leída no demuestra autonomía.

## Diagnóstico de la regla y repetición breve

IS TRUE, IS FALSE, IS NULL representan tres grupos; no uses NOT TRUE como reemplazo de cerrado. numeric con escala y conversión ::.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Modelo desarrollado de la rectificación

Los resultados del apartado anterior son razonados, no una ejecución registrada. Solo usa un entorno desechable autorizado. Las líneas que empiezan con comentarios describen pasos de papel o terminal; las que tienen SQL se escriben en el cliente del motor. Cuando se indique preparar el ejemplo, conserva su estructura, en sesión nueva, y carga únicamente datos de la práctica. No uses nombres existentes en bases compartidas.

~~~sql
WITH estaciones(nombre,tarifa,abierta) AS (VALUES ('Centro',2.00::numeric(5,2),true),('Parque',1.50::numeric(5,2),false),('Río',1.80::numeric(5,2),NULL::boolean))
SELECT nombre,tarifa+0.20::numeric AS ajustada FROM estaciones;
WITH estaciones(nombre,tarifa,abierta) AS (VALUES ('Centro',2.00::numeric(5,2),true),('Parque',1.50::numeric(5,2),false),('Río',1.80::numeric(5,2),NULL::boolean))
SELECT nombre,abierta,abierta IS TRUE AS confirma_abierta,abierta IS NULL AS pendiente,abierta IS FALSE AS confirma_cerrada FROM estaciones;
~~~
