# Rutas de aprendizaje e integración profesional

[Catálogo](../../README.md) · [Niveles](NIVELES-DE-COMPETENCIA.md)

Cada guía se puede comenzar desde cero con la preparación que indica. Para conectar tecnologías, demuestra primero las capacidades requeridas. Estas rutas y proyectos están **planificados**, no entregados ni certificados; no se crean repositorios o dependencias por el mero hecho de incluirlos aquí.

| Ruta | Requisitos orientativos | Encargo ficticio y aceptación |
|---|---|---|
| Python + SQL + Git | Funciones, archivos, consultas, historial | Inventario de aula: importar datos ficticios, rechazar registros inválidos, consulta contrastada y una entrega versionada. |
| Linux + Bash + Git | Terminal segura, permisos, archivos, ramas | Informe de un servicio de práctica: diagnóstico desconocido, corrección mínima, verificación y registro. |
| C# + .NET + SQL | Tipos, clases, persistencia, consultas | Mesa de ayuda local: estados válidos, datos aislados, búsqueda y prueba de transición. |
| Python + SQL + Excel | CSV, reglas, agregación y hoja de cálculo | Reporte de préstamos: explicar diferencias entre totales y verificar un caso duplicado. |
| Python + Linux + automatización | Archivos, estados de salida, permisos de lectura | Auditoría de archivos de prueba: informe, errores controlados, repetición sin cambios del origen. |
| TypeScript + bases de datos + GitHub | Tipos, módulos, consultas y PR | Catálogo ficticio: datos simulados, interfaz con validación, pruebas y revisión de cambio. |

## Contrato común del proyecto

1. Cliente ficticio y necesidad; requisitos funcionales y restricciones.
2. Plan y criterios de aceptación antes de construir; datos ficticios.
3. Implementación y pruebas de casos normales, límite y fallo; documentación y versiones.
4. Incidencia o modificación de requisitos posterior que obliga a comprender código existente.
5. Entrega reproducible, mantenimiento y justificación. Conserva evidencia de decisiones y nivel de ayuda; evalúa con [rúbrica](RUBRICAS-DE-EVALUACION.md). No afirmes nivel 3 o 4 sin entregable independiente y comprobación.

## Python: después de los 18 capítulos

Los 18 actuales forman la ruta base que aspira a nivel 2 en el alcance de scripts sencillos. Se mantiene numeración y diseño. La continuación profesional se diseña como módulos adicionales, no como duplicación del recorrido.

| Módulo planificado | Capacidades | Evaluación independiente prevista |
|---|---|---|
| P1 · Diagnóstico y mantenimiento | Leer código ajeno, depurar, trazar y corregir con pruebas de regresión. | Reparar una herramienta ficticia de importación sin conocer la causa. |
| P2 · Diseño y organización | Objetos, responsabilidades, proyecto, dependencias y entornos reproducibles. | Reorganizar una utilidad con requisitos nuevos y pruebas. |
| P3 · Datos y comunicaciones | Base de datos local, API/HTTP simulado, errores y secretos fuera del código. | Importar registros de servicio ficticio y entregar consultas comprobables. |
| P4 · Colaboración y entrega | Git, revisión, documentación, integración, seguridad básica. | Presentar un cambio verificable con instrucciones, pruebas y explicación. |
| P5 · Proyecto profesional | Integrar capacidades anteriores, gestionar incidencias y mantenimiento. | Encargo nuevo, evaluación 100 puntos, casos límite y cambio solicitado posterior. |

No se ha iniciado la publicación de estos módulos. El diseño se revisará al completar el piloto de mejora y según la progresión real; se mantiene la secuencia de las otras guías autorizadas.


## Proyecto integrado prioritario · Inventario de aula (diseño, no implementación)

**Estado: planificación educativa autorizada.** No se crea un sistema, repositorio, infraestructura ni módulo de publicación nuevo hasta la autorización específica de implementación. No es el inventario del Laboratorio ni usa datos reales.

### Puerta de entrada

Antes de comenzar, demuestra mediante los ejercicios de [Python 10](../../programacion/python/capitulos/10-lee-una-tabla-csv.md), [Python 14](../../programacion/python/capitulos/14-comprueba-las-reglas-con-pruebas.md), [Python 18](../../programacion/python/capitulos/18-practicas-avanzadas.md), [SQL (recorrido y evaluaciones)](../../bases-de-datos/sql/README.md) y [Git (recorrido y evaluaciones)](../../control-de-versiones/git/README.md) que sabes leer un CSV, validar y probar reglas, seleccionar/filtrar/agrupar filas y conservar historial y recuperación. La puerta pide un caso autónomo de cada capacidad; si falta alguna, refuerza esos capítulos y repite. **Auxiliar aún no enseñado:** conexión Python a SQLite mediante `sqlite3`, parámetros, transacciones y control del archivo; preparar una lección/puente específico más adelante antes de exigirlo. No exigir tecnología futura como requisito oculto.

### Encargo independiente

La institución ficticia Aula Norte necesita consultar cuánto material tiene disponible y detectar movimientos inválidos sin perder los datos anteriores. Se trabajará en una carpeta aislada, con CSV y una base SQLite local de prueba, no servidores ni información institucional. El conjunto ficticio debe incluir identificadores únicos, existencias iniciales, movimientos válidos, cantidad cero o no entera, producto ausente, un retiro que supera existencias, empate de resultados y un movimiento repetido. Especificar las reglas de repetición antes de evaluar (ID del movimiento identifica un evento, ID de producto puede repetirse legítimamente).

| Fase de diseño | Entregable y criterio de aceptación previsto |
|---|---|
| 1. Interpretar requisitos | Reformulación de reglas, límites y criterios de aceptación; separar supuestos y preguntas pendientes. |
| 2. Planificar | Esquema, flujo de importación, criterios de error y plan de pruebas con predicciones antes de ejecutar. |
| 3. Importar y validar | CSV sintético preparado; filas válidas reconocidas, inválidas identificadas y originales intactos. |
| 4. Gestionar fallos | Informe con motivo y registro; archivo ausente, formato erróneo, fila vacía y errores posteriores a filas válidas tienen comportamiento definido. |
| 5. Persistir | Base local aislada; consultas al reabrir en proceso nuevo, transacción coherente, nada se altera si la operación debe rechazarse. |
| 6. Consultar | Existencias por material, totales y excepciones; prueba manual con resultados comprobables, ausencia distinta de cero. |
| 7. Versionar | Historial Git reproducible de cambios reales, ramas según necesidad, instrucciones para consultar y recuperar sin borrar historia. |
| 8. Entregar | README con entorno, comandos, datos sintéticos, pruebas, estados, limitaciones y evidencia de reproducción desde copia limpia. |
| 9. Cambiar requisitos | Recibir un encargo nuevo después de entregar: p. ej., admitir reserva de materiales sin confundir reserva con retirada. Actualizar criterios y prevenir doble conteo. |
| 10. Mantenimiento | Recibir un caso de incidencia con síntoma, datos y salida sin revelar la causa; diagnosticar con evidencia, corregir, verificar regresiones y defender decisión. |

### Evaluación prevista

Se aplica la [rúbrica de 100 puntos](RUBRICAS-DE-EVALUACION.md) con sus siete criterios. Requisitos esenciales: identificar datos inválidos, no dejar saldo negativo ni pérdida/sobrescritura accidental de fuentes, persistencia reproducible, informes correctos y prueba de regresión del cambio. Una omisión esencial impide declarar competente aunque la suma supere 80. Ante cada requisito se prepara una variante defectuosa discriminante: aceptar cero, confundir duplicidad de producto/evento, perder filas válidas ante error, saldo negativo, consulta sin filtro, agregado duplicado, deshacer historial ajeno. La variante correcta y el mutante se verifican con resultados y estado de datos reales en ambiente aislado cuando se autorice construir el proyecto.

Para valorar nivel profesional inicial, la persona entrega planificación, fuente, instrucciones, datos, evidencia de pruebas y explicación independiente; para aproximar nivel aplicado debe además mantener una solución no conocida, cambiar requisitos y demostrar regresión y preservación. El diseño queda pendiente de implementación y observación. No da por adquiridas competencias ni adelanta capítulos de Python.
