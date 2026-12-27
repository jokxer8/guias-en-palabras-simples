# Evaluaciones acumulativas · postgresql

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## Módulo 1

**01–04 · Registro de turnos**

**Escenario y datos:** Sesión psql autorizada. Datos ficticios: 1/“  Elisa  ”/tarifa 1.20/true, 2/“ ”/2.00/false, 3/NULL/1.50/NULL. Instante 2026-12-27 23:45:00−04:00, duración 30 min.

**Datos y condiciones adicionales:** Los datos de tiempo son un instante explícito con desplazamiento −04:00; usa TIMESTAMPTZ como en capítulo 03. La tabla de papel contiene ID, nombre, tarifa y estado; puedes usar CTE VALUES preparada si aún no has creado tabla por tu cuenta.

**Reto y entregables:** Entrega (1) base y rol identificados; (2) ajuste de tarifa +0.10 exacto y clasificación true/false/NULL; (3) nombre recortado y representación UTC/local del instante y retorno. Demuestra que texto vacío y valor ausente no son iguales en origen.

**Aceptación:** Exige que la tabla de resultados incluya marca era_nulo de nombre original y estado; sumar 0.10 a cada tarifa, conservar true/false/NULL. Entrega hora inicial UTC y local, y retorno en ambos formatos; registra si cambia la fecha local.

**Nueva oportunidad (después de rectificar):** 1/'Ana '/1.50/true,2/' '/2.30/false,3/NULL/0.00/NULL; inicio 2027-01-01 23:55−04 y retorno 15 min después.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-1) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 04](capitulos/04-tablas-texto-y-null.md) · [Refuerzo desde el capítulo 01](capitulos/01-ubicate-en-una-sesion-de-psql.md) · [Siguiente capítulo 05](capitulos/05-altas-y-cambios-con-returning.md)

## Módulo 2

**05–09 · Seguimiento de entrega de paquetes**

**Escenario y datos:** Entregas con identidad: Mapa/estante D, Regla/estante E. Eventos JSONB 1 zona este tipo sensor, 2 zona este sin tipo, 3 zona sur tipo sensor. Ventas 1/este/20,2/este/20,3/sur/30. Estaciones para CSV: Este 2, Sur 3, Norte 0.

**Datos y condiciones adicionales:** Añade ventas en orden de entrada 2/este/20,1/este/20,3/sur/30,4/sur/5. Define traslado de Regla de E a F, revierte. Para evaluar también disparador de capítulo 08, prepara estaciones 1 Este2,2 Sur3,3 Norte0 usando la función/disparador del ejemplo: omite estado al insertar, cambia 2 a 0 y revierte.

**Reto y entregables:** Entrega (1) INSERT RETURNING y cambio reversible de ubicación; (2) conteo de sensores y ranking por zona con desempate ID; (3) exporta con mínimo 2 mediante el patrón de filtro del capítulo 09, compara CSV con consulta preparada. No sobrescribas archivo.

**Aceptación:** Presenta ranking completo y primer puesto por zona (empatadas Este por ID). Coteja JSONB tipo ausente del evento 2. Estaciones: predice las etiquetas tras inserción y tras actualización; vuelve a la etiqueta inicial al revertir. Reutiliza mínimo 2 y prueba mínimo 4 y compara si quedan filas.

**Nueva oportunidad (después de rectificar):** dos ventas Norte 1/15 y 7/15, Sur 5/20; estaciones 1 Norte0,2 Sur1,3 Este4. Cambia Este a 0, revierte y exporta mínimo1.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-2) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 09](capitulos/09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md) · [Refuerzo desde el capítulo 05](capitulos/05-altas-y-cambios-con-returning.md) · [Siguiente capítulo 10](capitulos/10-limita-un-rol-a-los-datos-que-necesita.md)

## Módulo 3

**10–15 · Recuperación de catálogo cultural**

**Escenario y datos:** Dos bases nuevas autorizadas, catálogo con datos 1/Libro/5,2/Póster/1,3/Revista/0. Tabla separada de materiales con titulo y contacto ficticio. Tres riesgos: apagón, borrado por error y consulta de otra sede.

**Datos y condiciones adicionales:** Materiales contiene 1/Título A/contacto ficticio y catálogo independiente. El rol limitado no debe iniciar sesión por sí mismo; usa el rol de prueba autorizado y comprueba identidad antes de leer.

**Reto y entregables:** Entrega (1) diseña permiso de lectura solo de titulo y prueba de contacto denegado; (2) respaldo, restauración en destino vacío y comparación de filas/total; (3) relaciona los tres riesgos con mecanismos de continuidad, copia y acceso remoto y explica límites.

**Aceptación:** Prueba lectura de contacto denegada en transacción separada y lectura de título permitida. Copia 3 registros, incluye Revista con cero y conserva su fila. Explica si usas --no-owner/--no-privileges: no certificas ACL/propietario original.

**Nueva oportunidad (después de rectificar):** 1/Mapa/0,2/Libro/2,3/Revista/8; copia parcial sin Mapa y rol que puede leer ambos campos. Diseña rechazo con evidencia.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-3) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 15](capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md) · [Refuerzo desde el capítulo 10](capitulos/10-limita-un-rol-a-los-datos-que-necesita.md) · [Continuidad del Plan Maestro](PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
