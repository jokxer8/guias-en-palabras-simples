# Evaluaciones acumulativas · sql

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## Módulo 1

**01–04 · Reporte de becas para un centro cultural**

**Escenario y datos:** Usa la preparación auxiliar siguiente y los datos ficticios que contiene. No se evalúa CREATE TABLE ni INSERT en este módulo.

**Datos y condiciones adicionales:** Para no exigir DDL antes de su capítulo, usa esta preparación auxiliar en SQLite en memoria. Copia solo este bloque o trabaja con la tabla en papel; no hace falta comprender CREATE/INSERT todavía. Se estudiarán en el capítulo 08. Registramos el ID sin PRIMARY KEY y presentamos las filas empatadas fuera de orden deliberadamente; en esta práctica los IDs de entrada son distintos.

<!-- datos-modulo-1-original -->
~~~sql
CREATE TEMP TABLE becas(id INTEGER, area TEXT, horas INTEGER);
INSERT INTO becas VALUES(4,'música',3),(1,'arte',0),(2,'música',3),(3,'arte',NULL),(5,'arte',2),(6,'música',4),(12,'música',1),(13,'música',NULL);
~~~

**Reto y entregables:** Entrega (1) listado de área y horas ordenado por horas e ID, explicando ausencia; (2) IDs de música con hasta 3 horas; (3) resumen por área con filas, mediciones numéricas y suma. Predice y comprueba el empate, el cero y NULL.

**Aceptación:** Conserva todas las filas. Incluye el identificador para comprobar el desempate; no uses un criterio de orden implícito. Verifica el valor interior, los dos empatados en el límite, el valor superior y la ausencia de horas dentro de música. Comprueba código de orden, no solo salida: el empate debe resolverse por ID. Registra 0 y NULL distintos; en el resumen coteja COUNT(*) frente a COUNT(horas).

**Nueva oportunidad (después de rectificar):** en otra conexión en memoria, usa este bloque de datos auxiliar. No hace falta conocer todavía CREATE TABLE ni INSERT.

<!-- datos-modulo-1-segundo-intento -->
~~~sql
CREATE TEMP TABLE becas(id INTEGER, area TEXT, horas INTEGER);
INSERT INTO becas VALUES(8,'arte',NULL),(7,'arte',0),(10,'música',2),(9,'música',2),(11,'música',3),(14,'música',1),(15,'música',NULL);
~~~

Cambia el umbral a 2 horas. Entrega listado ordenado, filtro, resumen y una explicación de por qué cada fila de música cruza o no el filtro. El registro de ausencia no equivale a cero.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-1) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 04](capitulos/04-agrupa-y-filtra-grupos.md) · [Refuerzo desde el capítulo 01](capitulos/01-elige-columnas-de-una-tabla.md) · [Siguiente capítulo 05](capitulos/05-combina-conjuntos.md)

## Módulo 2

**05–09 · Revisión de inscritos de un club**

**Escenario y datos:** Dos listas de códigos: mañana A1,A1,B2; tarde B2,C3. Además tabla socios(id,nombre): 1/Luz,2/Tomás,3/Eva; pagos(id,socio_id,estado): 1/1/confirmado,2/1/pendiente,3/2/pendiente. Prepara tablas temporales según los ejemplos.

**Datos y condiciones adicionales:** Aclara que las listas conservan repeticiones; los códigos no son IDs de socios. Prepara tablas mañana/tarde de texto. Añade socio 4/Noa y pago 4/4/confirmado. Noa tiene solo confirmado; Tomás tiene solo pendiente; Eva no tiene pago.

**Reto y entregables:** Entrega (1) códigos presentes en ambas listas y exclusivos de cada turno; (2) informe de pagos confirmados por socio, incluyendo ceros, más socios sin ningún pago; (3) modifica en transacción el estado de pago 3, compara filas y revierte. Registra que el resultado inicial sigue intacto.

**Aceptación:** Solicita además cantidad de apariciones de UNION ALL y el conjunto UNION. Antes y después del UPDATE de ID 3 a confirmado, calcula nuevamente el informe y comprueba cuáles socios cambian y cuáles permanecen. Registra estado de las cuatro filas antes/después de ROLLBACK.

**Nueva oportunidad (después de rectificar):** mañana M1,M1,M2; tarde M2,M3; socios 1 Luis,2 Sol,3 Río, pagos 1/1/pendiente,2/2/confirmado. Realiza la misma separación y revierte el 1.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-2) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 09](capitulos/09-edita-y-revierte-en-una-transaccion.md) · [Refuerzo desde el capítulo 05](capitulos/05-combina-conjuntos.md) · [Siguiente capítulo 10](capitulos/10-ordena-y-detecta-duplicados.md)

## Módulo 3

**10–15 · Informe de donaciones repetidas**

**Escenario y datos:** Tabla donaciones(fila INTEGER,codigo TEXT,estado TEXT): 1/X/abierto,2/X/cerrado,3/Y/abierto,4/Z/cerrado,5/Y/abierto. En SQLite en memoria.

**Datos y condiciones adicionales:** Añade datos 6/Z/abierto y 7/Z/cerrado al conjunto. La última fila se define por el valor mayor de fila, no por estado ni por nombre. Crea la vista de fila y estado; los valores de parámetro son abierto y cerrado. El índice a probar es sobre estado.

**Reto y entregables:** Entrega (1) ranking y una consulta que conserva la última fila por código sin borrarlas; (2) una vista con fila y estado y consulta parametrizada para dos estados; (3) compara planes de lectura antes/después de índice y redacta una conclusión sobre datos y acceso. No prometas mejora de rendimiento sin medición.

**Aceptación:** Impide pérdida de filas: presenta las siete filas numeradas, luego el reporte de solo las últimas; la tabla completa debe seguir con siete. Reutiliza el mismo SQL con ambos valores. Registra plan y resultado; no confundas un índice creado con uno usado ni un plan con tiempo medido.

**Nueva oportunidad (después de rectificar):** filas 1/A/abierto,2/A/cerrado,3/B/abierto,4/B/cerrado,5/C/abierto. Repite selección de últimas y comparación de plan en una copia nueva.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-3) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 15](capitulos/15-practica-avanzada-auditoria-reproducible-de-prestamos.md) · [Refuerzo desde el capítulo 10](capitulos/10-ordena-y-detecta-duplicados.md) · [Continuidad del Plan Maestro](PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
