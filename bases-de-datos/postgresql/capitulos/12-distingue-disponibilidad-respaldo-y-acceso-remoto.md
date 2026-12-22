# 12 · Distingue disponibilidad, respaldo y acceso remoto

[Inicio](../README.md) · [← Anterior](11-restaura-una-copia-en-una-base-aislada.md) · [Índice](README.md) · [Siguiente →](13-practica-facil-consulta-una-estacion.md)

Imagina dos estaciones de préstamos. Necesitas que el catálogo vuelva a estar disponible si un servidor se apaga, recuperar una versión anterior si borras datos por error y consultar información de otra sede. Son tres problemas distintos y no se resuelven con una sola herramienta.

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

## Práctica

Una biblioteca tiene un catálogo activo. Decide qué mecanismo estudiar si (A) falla el equipo, (B) se elimina un préstamo válido y (C) se necesita consultar los libros de una sede remota. Explica cómo verificarías cada resultado sin usar datos reales.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Validación:** revisión documental. No se ejecutaron las consultas ni se comprobó el entorno del motor; los resultados son esperados.

[Servidor de reserva](https://www.postgresql.org/docs/18/warm-standby.html) · [Acceso a servidores PostgreSQL externos](https://www.postgresql.org/docs/18/postgres-fdw.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/) (27–29).

[← Anterior](11-restaura-una-copia-en-una-base-aislada.md) · [Índice](README.md) · [Siguiente →](13-practica-facil-consulta-una-estacion.md)
