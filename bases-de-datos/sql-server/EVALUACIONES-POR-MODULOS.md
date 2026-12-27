# Evaluaciones acumulativas · sql-server

[Portada](README.md) · [Plan Maestro](PLAN-MAESTRO.md) · [Rectificación separada](practicas/rectifica-evaluaciones-modulos.md)

Estas evaluaciones no son capítulos nuevos ni reemplazan las tres prácticas integradoras. Vuelve aquí al acabar cada bloque; trabaja con nombres de laboratorio nuevos, datos ficticios y los patrones de preparación de los capítulos. Las barras separan columnas y no forman instrucciones SQL. No uses producción, contraseñas en comandos ni datos reales. Si no tienes el motor o autorización, entrega el diseño de papel y marca explícitamente «sin ejecución». Escribe tu predicción antes de ejecutar; guarda consulta, salida, versión, contexto, caso normal y caso límite. Las soluciones se mantienen aparte.

## Módulo 1

**01–04 · Ventanilla de repuestos**

**Escenario y datos:** Instancia de laboratorio; datos 1/Piñón/10.00,2/Tuerca/10.00,3/Cable/15.50,4/Arandela/“por revisar”. Recepción 2026-12-27 y plazo 2 días.

**Datos y condiciones adicionales:** Carga los valores de ejemplo como texto Unicode en VALUES, en orden ID 2,1,4,3. No conviertas texto inválido antes de TRY_CONVERT. El resto de los datos de fechas ya está fijado.

**Reto y entregables:** Entrega (1) versión/base y conversión de importes Unicode con TRY_CONVERT; (2) lista de importes válidos ordenada por precio/ID, dos páginas de dos; (3) fecha de vencimiento y clasificación de controles 28,29,30 dic. Trabaja con VALUES y DECLARE según la lección.

**Aceptación:** Entrega tanto la fila inválida como las páginas de válidos; conserva texto original. Comprueba cómo quedan los IDs empatados y los límites de página. Distingue el día exacto de vencimiento de un día posterior.

**Nueva oportunidad (después de rectificar):** 4/Tapa/11.00,2/Piñón/11.00,5/Arandela/'sin dato',1/Cable/0.00; recepción 2027-01-30, plazo dos días, controles 31 ene,1 y 2 feb.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-1) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 04](capitulos/04-variables-fechas-y-decisiones.md) · [Refuerzo desde el capítulo 01](capitulos/01-distingue-instancia-y-base.md) · [Siguiente capítulo 05](capitulos/05-esquemas-claves-y-numeracion.md)

## Módulo 2

**05–09 · Solicitudes de reparación**

**Escenario y datos:** Áreas 1/Recepción,2/Taller,3/Archivo; tickets 1/1,2/1,3/2. Lote de consumos 1 Papel/3,2 Papel/2,3 Tinta/4; representaciones JSON y XML equivalentes de esos IDs e importes. Caso de papel para secuencias e índices si falta laboratorio autorizado.

**Datos y condiciones adicionales:** Fija nombres Materiales y Unidades para el lote; JSON debe representar [{"id":1,"material":"Papel","unidades":3}, ...] y XML <lote><item id="1" material="Papel" unidades="3" /> ...</lote>. Mantén IDs 2/3 y sus valores ya indicados. Define comprobante único y secuencia inicial 2000 incremento 1.

**Reto y entregables:** Entrega (1) bosquejo de tabla de órdenes con IDENTITY y comprobante único generado por SEQUENCE; (2) conteo por área incluyendo cero; (3) compara JSON/XML, agrupa lote por material mediante patrón del procedimiento y describe comparación de lectura con índice sin inventar rendimiento.

**Aceptación:** Compara las tres filas y suma en JSON/XML. Introduce discrepancia deliberada en copia XML: cambia ID2 de 2 a 5, conserva JSON. La solución debe localizar la fila discordante y cuantificar la diferencia de importes. Después restaura la fuente ficticia original.

**Nueva oportunidad (después de rectificar):** áreas A,B,C; tickets 1/A,2/C; lote 1/Tinta/2,2/Papel/3,3/Tinta/4. XML cambia ID3 a 1. Comprueba discrepancia y lote nuevo Cartón 1.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-2) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 09](capitulos/09-compara-lecturas-y-planes-con-un-indice.md) · [Refuerzo desde el capítulo 05](capitulos/05-esquemas-claves-y-numeracion.md) · [Siguiente capítulo 10](capitulos/10-agrupa-cambios-con-una-transaccion.md)

## Módulo 3

**10–15 · Existencias del almacén**

**Escenario y datos:** Base de laboratorio nueva; piezas 1/Cable/6,2/Tuerca/4,3/Fusible/0. Una operación ficticia mueve 2 unidades de Cable a Tuerca. Rol de lectura solo de código y existencias.

**Datos y condiciones adicionales:** La tabla de origen contiene id,nombre,existencias y coste_interno ficticio 10,4,7 respectivamente; la vista no muestra coste. Prueba positiva de SELECT sobre vista y negativas de coste y UPDATE desde rol limitado, en copia desechable.

**Reto y entregables:** Entrega (1) ensayo de cambio y ROLLBACK con cantidades iniciales/finales; (2) diseño de backup nuevo, VERIFYONLY, FILELISTONLY y restauración en otra base; (3) vista limitada y pruebas positiva y negativa con cuenta de laboratorio, sin usar administrador ni producción.

**Aceptación:** Comprueba cantidades de cada pieza antes, durante y después de rollback, no solo total. Describe verificación del archivo y restauración a base distinta, filas y acceso. No hagas cambios en servidor real.

**Nueva oportunidad (después de rectificar):** A/8,B/2,C/0; mover 3 de A a B, luego revertir. Copia ficticia sin C y cuenta que lee coste: documenta por qué no supera restauración y privacidad.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](practicas/rectifica-evaluaciones-modulos.md#módulo-3) · [Rúbrica de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 15](capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md) · [Refuerzo desde el capítulo 10](capitulos/10-agrupa-cambios-con-una-transaccion.md) · [Continuidad del Plan Maestro](PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
