# Evaluaciones acumulativas · mysql

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## Módulo 1

**01–04 · Catálogo de víveres**

**Escenario y datos:** Confirma contexto autorizado en MySQL. Crea en un esquema nuevo desechable tabla víveres con id, nombre VARCHAR(60), precio DECIMAL(7,2) NULL y recibido DATETIME(3); datos 1/Pan/15.50, 2/Agua/0.00, 3/Jugo/NULL, 4/Pan integral/15.50; usa 2026-12-27 08:00:00.125 como fecha ficticia.

**Datos y condiciones adicionales:** Añade fila 5/Pan dulce/15.50 a la tabla; carga las filas en orden 5,4,2,1,3 deliberadamente. Todos llevan la fecha indicada. Usa nombres sin acentos como viveres_lab si tu entorno los requiere; ID único, nombre VARCHAR, precio DECIMAL NULL y recibido DATETIME(3).

**Reto y entregables:** Entrega (1) identificación de servidor/base y motivo para conservar DECIMAL y NULL; (2) primera página de dos productos cuyo nombre empieza por Pan, ordenados por precio e ID; (3) añade columna nota opcional y comprueba que los cinco registros permanecen.

**Aceptación:** Presenta las dos páginas del patrón Pan (tamaño dos) y lista completa ordenada por precio e ID; conserva 0 y NULL distintos. Añade una columna nota opcional y verifica que ahora hay cinco registros, no cuatro.

**Nueva oportunidad (después de rectificar):** IDs 8/Pan corto/12.50,6/Pan largo/12.50,7/Agua/0,9/Jugo/NULL,10/Pan mini/12.50, en orden descendente al insertar. Repite páginas y añade nota.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-1) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 04](capitulos/04-disena-y-modifica-una-tabla.md) · [Refuerzo desde el capítulo 01](capitulos/01-identifica-tu-servidor-y-tu-base.md) · [Siguiente capítulo 05](capitulos/05-cambia-filas-y-verifica.md)

## Módulo 2

**05–09 · Taller de bicicletas**

**Escenario y datos:** Clientes 1/Luisa,2/Noé,3/Ana; pedidos 1/1/25.00,2/1/15.00,3/2/10.00; hora de pedido de prueba 2026-12-27 03:30 UTC; fichas JSON 1 con banco B-1, 2 sin banco. Usa tablas del modelo del capítulo correspondiente.

**Datos y condiciones adicionales:** El pedido a cambiar es ID3, de 10.00 a 12.00 dentro de transacción, luego revierte. Las fichas de detalle son ID 1 {"banco":"B-1"}, ID 2 {} y consulta de ID 99 (inexistente).

**Reto y entregables:** Entrega (1) informe de conteos e importe por cliente con cero; (2) conversión de instante a UTC−04 y su día; (3) consulta preparada de ficha con y sin banco, y ensayo de cambio de pedido dentro de transacción que reviertes. Conserva SQL fijo y estado de datos.

**Aceptación:** Usa LEFT JOIN y conteo del ID de pedido, no COUNT(*). Después de UPDATE, compara el total de Noé durante el ensayo y al revertir. La consulta preparada del capítulo 09 debe usar el mismo texto para tres entradas 1,2,99.

**Nueva oportunidad (después de rectificar):** clientes 1 Sol,2 Mar,3 Luna; pedidos 1/1/8,2/1/4,3/2/0; hora 2027-01-02 03:59 UTC; ficha 1 banco A1, ficha 2 {}, ID99 ausente. Cambia importe 3 a 6 y revierte.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-2) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 09](capitulos/09-reutiliza-consultas-y-lee-json.md) · [Refuerzo desde el capítulo 05](capitulos/05-cambia-filas-y-verifica.md) · [Siguiente capítulo 10](capitulos/10-diagnostica-una-base-local.md)

## Módulo 3

**10–15 · Recuperación de existencias**

**Escenario y datos:** Dos bases de laboratorio nuevas y vacías; catálogo con productos 1/Manzana,2/Pera; movimientos 1/1/3,2/2/2,3/1/4. Motor InnoDB y clave externa. Caso de papel si no hay servidor autorizado.

**Datos y condiciones adicionales:** Especifica las columnas productos(id,nombre), movimientos(id,producto_id,unidades). El destino debe ser nuevo, vacío y autorizado, no el origen. Prueba rechazo de movimiento 4/99/1 en destino desechable si hay motor; es un caso de verificación de la clave externa.

**Reto y entregables:** Entrega (1) verifica base y definición; (2) vuelca a archivo nuevo, restaura destino vacío, compara filas y totales; (3) diseña lector limitado a catálogo con prueba positiva y negativa sobre movimientos. No concedas permiso global ni sobrescribas copia.

**Aceptación:** Compara registros ordenados y SHOW CREATE TABLE, no solo la suma global. La cuenta limitada puede leer productos y debe recibir denegación para movimientos. Si falta autorización, entrega diseño y mensajes esperados sin afirmar ejecución.

**Nueva oportunidad (después de rectificar):** productos 1 Té,2 Pan; movimientos 1/1/0,2/2/2,3/1/1, y copia ficticia sin fila 1. Define verificación que detecte omisión y acceso indebido.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-3) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 15](capitulos/15-practica-avanzada-restauracion-verificada-con-innodb.md) · [Refuerzo desde el capítulo 10](capitulos/10-diagnostica-una-base-local.md) · [Continuidad del Plan Maestro](PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
