# 12 · Distingue disponibilidad, respaldo y acceso remoto

[Inicio](../README.md) · [← Anterior](11-restaura-una-copia-en-una-base-aislada.md) · [Índice](README.md)

Imagina dos estaciones de préstamos. Necesitas que el catálogo vuelva a estar disponible si un servidor se apaga, recuperar una versión anterior si borras datos por error y consultar información de otra sede. Son tres problemas distintos y no se resuelven con una sola herramienta.

## Recupera y prepara

Recuerda copia restaurada y mínimo acceso. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. Replicación transmite cambios; copia conserva otro momento; FDW accede a datos de otra sede y no es una copia.

**Predice antes de ejecutar:** Si se borra un dato válido, una reserva replicada puede compartir el error? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

Un servidor primario recibe normalmente las operaciones. Un servidor de reserva (standby) recibe cambios del primario; PostgreSQL puede transmitirle el registro de escritura anticipada (WAL), que registra modificaciones para recuperarlas. La replicación puede tener retraso. Un respaldo guarda información para restaurarla a otro momento. Una tabla externa presenta datos de otro servidor como tabla local; `postgres_fdw` permite consultar otro PostgreSQL mediante esa representación. La federación necesita red y permisos autorizados: no crea automáticamente una copia.

## ¿Por qué?

Si una supresión se replica, la reserva puede conservar el mismo error. Tener dos servidores no reemplaza un respaldo.

## ¿Para qué?

Para elegir el mecanismo adecuado para cada necesidad antes de montar infraestructura.

## ¿Cómo?

![Identifica el riesgo → Elige el mecanismo → Comprueba en laboratorio](../assets/12-distingue-disponibilidad-respaldo-y-acceso-remoto.svg)

1. Si el servidor principal se apaga, estudia una reserva y un procedimiento de recuperación probado; la promoción debe controlarse para no tener dos primarios escribiendo.
2. Si se borran registros por error, recupera una copia en una base aislada como en el capítulo 11. Comprueba las filas antes de decidir qué recuperar.
3. Si una consulta necesita datos de otra sede, estudia `postgres_fdw` con permisos mínimos. Una caída de red puede impedir la consulta. No instales extensiones ni conectes servidores reales para este capítulo.

La replicación asíncrona puede dejar cambios recientes pendientes; no prometas pérdida cero sin haber comprobado el objetivo de recuperación. Un respaldo tampoco implica automáticamente disponibilidad inmediata.

## ¿Cuándo usarlo?

Cuando planificas continuidad, recuperación o consultas remotas. Usa mecanismos complementarios según los riesgos.

## Ensayo guiado

Una biblioteca tiene un catálogo activo. Decide qué mecanismo estudiar si (A) falla el equipo, (B) se elimina un préstamo válido y (C) se necesita consultar los libros de una sede remota. Explica cómo verificarías cada resultado sin usar datos reales.

### Investiga y modifica

Cambia solo el supuesto de fallo físico a eliminación lógica; revisa mecanismo elegido. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Tres incidentes ficticios: apagón del servidor, borrado de una factura, caída del enlace a otra sede.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Relaciona apagón y continuidad con el mecanismo pertinente. |
| Intermedia | Distingue restauración de factura de acceso a información remota. |
| Difícil | Diseña tres pruebas de laboratorio sin instalar nada y describe retraso, tiempos y riesgos; no prometas pérdida cero. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Caso apagón de servidor de práctica: elige mecanismo de continuidad y límite.
- **7 días:** Una factura se borró; otra sede necesita catálogo remoto: diferencia recuperación de consulta remota.
- **30 días:** Tres expedientes: corte 5 min, copia de ayer, enlace caído 30 min. Define pruebas documentales y qué datos faltan para afirmar tiempo real.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutaron las consultas ni se comprobó el entorno del motor; los resultados son esperados.

[Servidor de reserva](https://www.postgresql.org/docs/18/warm-standby.html) · [Acceso a servidores PostgreSQL externos](https://www.postgresql.org/docs/18/postgres-fdw.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/) (27–29).

[← Anterior](11-restaura-una-copia-en-una-base-aislada.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 13](13-practica-facil-consulta-una-estacion.md).
