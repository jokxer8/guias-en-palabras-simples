# 14 · Copia, restauración y actualización

[← Capítulo 13](13-autenticacion-autorizacion-y-tls.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Práctica fácil: consulta un catálogo

## Antes de empezar: recupera y anticipa

Una eliminación accidental deja una colección incompleta. Recupera [identidades y metadatos](06-modela-colecciones-e-inspecciona-metadatos.md), [réplicas](12-replica-particion-y-disponibilidad.md) y [permisos](13-autenticacion-autorizacion-y-tls.md). Hoy aprenderás cómo decidir si una copia es realmente recuperable, sin modificar ninguna instalación.

## Las piezas antes de escribir código

- Un respaldo lógico conserva documentos y metadatos necesarios de las colecciones seleccionadas. MongoDB Database Tools incluye `mongodump` (exporta BSON, formato binario de documentos, y metadatos) y `mongorestore` (recupera el volcado). Son ejecutables separados del cliente. No los invocaremos contra bases reales.
- Copiar mientras cambian los datos puede producir estados inconsistentes; una ventana sin escrituras o una estrategia coherente compatible con la topología debe preceder al respaldo. El modo con registro de operaciones (`oplog`) tiene condiciones específicas de conjuntos de réplicas; no supongas que cualquier volcado lo admite.
- Restauración aislada: el destino es una instancia desechable, distinta del servicio original, con permisos mínimos. Conserva la copia y comprueba versión, alcance, fichas esperadas, tipos, índices y consultas; comparar únicamente cantidades no demuestra igualdad. No sobrescribas producción.
- Actualización: consulta notas de versión y compatibilidad de motor, controlador, herramientas y versión de compatibilidad de características (FCV); comprueba una ruta de actualización admitida. Antes, prueba respaldo y recuperación. Tras ella, repite consultas y controles. Una actualización no sustituye una restauración.

## Observa, predice y comprueba

El catálogo ficticio de origen tiene fichas {id: A, unidades: 2} y {id: B, unidades: 5}, ambas numéricas. Una restauración de prueba tiene A/2 y C/5. Otra tiene A/2 y B/5. Predice cuál conserva identidades y valores y qué otras pruebas faltan. Si se quiere cambiar de versión, ordena revisión de compatibilidad, respaldo probado y actualización en entorno aislado.

<details><summary>Resultado esperado y explicación</summary>

Los dos destinos tienen dos fichas; el primero sustituye B por C y no pasa. El segundo conserva los datos mostrados; aún hace falta verificar tipos, metadatos, índices y consultas pertinentes. Primero revisa ruta admitida y prueba respaldo/recuperación; después prueba actualización y repite los controles. No declares éxito de una instalación real.

</details>

Si la regla acepta por cantidad, la primera restauración se da por buena incorrectamente. Restablece comparación por ID, campo y tipo; cambia B/5 por B/"5" y comprueba de nuevo. Si faltan notas de versión, detén la decisión.

<details><summary>Mapa visual después de tu predicción</summary>

![Copia; Aislamiento; Validación](../assets/14-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con datos ficticios de cada caso, sin utilizar instalaciones de producción. Entrega predicción, decisiones, traza y evidencia si cuentas con un entorno desechable autorizado. No confundas la traza con ejecución real.

### Fácil

Origen 7/rojo,8/azul; destino 7/rojo,9/azul. Compara cantidad e identidad y decide si pasa. Aceptación: señala ID que falta y el que sobra.

### Intermedia

Origen 11/3 numérico,12/4 numérico; destino 11/3 numérico,12/"4" texto. Índice por unidades no comprobado. Predice si se puede declarar restauración validada. Aceptación: distingue tipo y metadato no comprobado.

### Difícil

Hay una copia a las 08:00, sin escrituras durante captura; a las 11:00 se quiere actualizar y se propone restaurar directamente sobre el origen. No está documentada la ruta entre versiones. Diseña cuatro condiciones de aceptación y orden seguro. Aceptación: rechaza sobrescritura, evita asumir compatibilidad y exige evidencia de recuperación.

[Pistas progresivas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Registra el entorno y qué queda pendiente; no confundas nota con independencia.

- **24 h:** Dos fichas de igual cantidad con IDs diferentes: acepta?
- **7 días:** Copia de datos correcta pero índice sin revisar: acredita recuperación completa?
- **30 días:** Ruta de versión desconocida y respaldo sin restaurar: ordena pasos.

Consulta las claves de recuperación en la rectificación solo después del intento.

**Pausa de módulo 4 (13–14):** [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-4). Usa la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md); registra ayuda y ejecución pendientes.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/14-rectifica-tu-solucion.md#contraprueba-de-diseño).

[mongodump](https://www.mongodb.com/docs/database-tools/mongodump/) · [mongorestore](https://www.mongodb.com/docs/database-tools/mongorestore/) · [Notas de versión](https://www.mongodb.com/docs/manual/release-notes/)

[← Capítulo 13](13-autenticacion-autorizacion-y-tls.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Práctica fácil: consulta un catálogo
