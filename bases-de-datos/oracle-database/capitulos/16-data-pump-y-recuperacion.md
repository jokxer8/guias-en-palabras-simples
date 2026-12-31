# 16 · Data Pump y recuperación: panorama

[← Capítulo 15](15-contexto-sql-dinamico-enlaces-y-permisos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 17 · Práctica fácil: catálogo y consultas

## Antes de empezar: recupera y anticipa

Una organización necesita recuperar un catálogo y demostrar que sus consultas siguen funcionando. Recupera [restricciones](04-tablas-claves-restricciones-y-secuencias.md), [diccionario](14-diccionario-indices-planes-y-particiones.md) y [permisos](15-contexto-sql-dinamico-enlaces-y-permisos.md). Objetivo: elegir alcance y diseñar evidencia de recuperación lógica o física.

## Las piezas antes de escribir código

- Data Pump exporta datos y metadatos lógicos mediante el cliente expdp e importa mediante impdp; los archivos dump se gestionan en ubicaciones del servidor autorizadas mediante objetos DIRECTORY. El log registra el trabajo. No ejecutaremos clientes ni crearemos directorios de servidor; solo plan conceptual. RMAN gestiona respaldos físicos y recuperación de archivos de base de datos; no es equivalente a una exportación lógica.
- Una restauración aislada usa destino distinto y evita sobrescribir origen. Compara identificadores, valores, restricciones, permisos y consulta conocida. Un hash verifica bytes respecto de un manifiesto confiable, no funcionamiento. Las colas (Advanced Queuing / Transactional Event Queues según versión) conservan mensajes y permiten procesamiento; su entrega exige pruebas propias. Herramientas antiguas exp/imp son panorama histórico, no recomendación de nuevo diseño.

## Observa, predice y comprueba

Inventario original de una tabla ficticia: IDs 10/2, 11/0, PK verificada. Se presenta un informe de importación de ensayo: archivo existe, log sin error, dos filas 10/2,12/0, PK verificada.

En papel crea una tabla de verificación con pasos: inventario → exportación → destino aislado → importación → cotejo. No hay que crear un archivo ni conectarse a un servidor.

Predice si aprobarías la recuperación. Qué cambia si 12 se sustituye por 11 conservando valor 0? Qué falta para acreditar acceso?

<details><summary>Resultado esperado y explicación</summary>

No aprobar inicialmente: falta 11 y sobra 12. Si coincide el conjunto, la definición y los valores, pasa ese control; falta una consulta funcional y verificar permisos según el alcance.

</details>

No confundas un log exitoso con resultado funcional. El mutante de contar filas solamente acepta dos identidades distintas; compara IDs y valores antes de declarar cierre.

<details><summary>Mapa visual después de tu predicción</summary>

![Inventario lógico → Destino aislado → Cotejo y consulta](../assets/16-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con los datos completos de cada caso; si no tienes motor, escribe consulta o traza y marca ejecución pendiente. Nunca uses datos reales, infraestructura compartida ni credenciales. Entrega razonamiento y predicción antes de consultar rectificación; compara casos de aceptación con tu evidencia.

### Fácil

Se solicita duplicar una tabla ficticia con filas 1/0,2/5 y sus definiciones en un esquema de laboratorio. Selecciona Data Pump o RMAN y ordena inventario/exportación/importación aislada/verificación. Entrega lista de evidencias por etapa; caso negativo archivo presente pero fila 2 faltante.

### Intermedia

Origen ficticio esquema A con tabla pedidos IDs 10/4 y 11/0, restricción PK. Destino de ensayo trae 10/4 y 12/0, mismo conteo; sin PK. Decide si aceptar recuperación. Entrega diferencias, prueba de consulta y metadatos, y cómo conservar la copia original. Caso de control: restauración con IDs y valores exactos y PK comprobada.

### Difícil

Un servidor ficticio pierde archivos físicos, y otro necesita trasladar un catálogo pequeño. El equipo tiene una exportación lógica del lunes; una cola del martes aún no se procesó. Clasifica ambos encargos y qué no prueba la exportación. Entrega criterio para derivar recuperación física a un responsable autorizado y comprobar mensajes por separado.

[Pistas progresivas](../practicas/16-pistas.md) · [Rectifica tu solución](../practicas/16-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Separa entorno y alcance técnico; no es nota acumulativa.

- **24 h:** Origen 1/0 y2/7; destino 1/0 y3/7: acepta?
- **7 días:** Datos coinciden, PK falta: qué control queda?
- **30 días:** Archivo físico perdido y dump lógico reciente: decide qué pedir al administrador.

Consulta las claves de recuperación después del intento.

**Pausa de módulo 4 (13–16):** [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-4). Demuestra selección de metadatos, límites, parámetros, permisos y recuperación. Usa la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md); registra ayuda, ejecución pendiente y refuerza [desde 13](13-objetos-jerarquias-y-disparadores.md). Continúa al siguiente tramo tras rectificar.

**Validación documental:** referencias oficiales cotejadas; motor pendiente. [Contraprueba de diseño](../practicas/16-rectifica-tu-solucion.md#contraprueba-de-diseño).

[Data Pump Export](https://docs.oracle.com/en/database/oracle/oracle-database/26/sutil/starting-oracle-data-pump.export.html) · [Data Pump Import](https://docs.oracle.com/en/database/oracle/oracle-database/26/sutil/starting-oracle-data-pump-import.html) · [Recuperación](https://docs.oracle.com/en/database/oracle/oracle-database/26/bradv/introduction-backup-recovery.html)

[← Capítulo 15](15-contexto-sql-dinamico-enlaces-y-permisos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 17 · Práctica fácil: catálogo y consultas
