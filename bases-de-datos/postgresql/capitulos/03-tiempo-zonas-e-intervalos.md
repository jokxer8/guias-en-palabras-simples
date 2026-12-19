# 03 · Tiempo, zonas e intervalos

[← Anterior](02-elige-tipos-exactos-y-booleanos.md) · [Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## El mismo retiro visto en dos relojes

Una bicicleta se retira a las 9:00 de Santo Domingo. El reloj de otro lugar puede marcar una hora distinta sin que se trate de otro retiro. También calcularás la devolución después de 90 minutos.

## ¿Por qué?

La hora que marca el reloj al retirar una bicicleta depende del lugar. El instante de retiro no cambia aunque lo leas desde otra zona.

## ¿Para qué?

Guardar un instante sin ambigüedad, mostrarlo en una zona concreta y sumar una duración.

## ¿Cómo?

![Instante inequívoco → Suma 90 minutos → Muestra hora local](../assets/03-recorrido.svg)

Abre una sesión en la base de práctica del capítulo anterior. Este ejemplo no crea ni modifica tablas.

timestamptz representa un instante y no conserva el nombre de la zona original. AT TIME ZONE aplicado a ese tipo devuelve un timestamp sin zona: la hora del reloj solicitada. Un timestamp sin zona por sí solo describe una fecha y hora de calendario, no un instante único. INTERVAL representa una duración; en este ejercicio usamos minutos para no mezclar el cálculo con días de calendario o cambios de horario.

**Antes de ejecutar:** `TIMESTAMPTZ` representa un instante; `-04:00` identifica el desplazamiento en la entrada. `AT TIME ZONE` muestra ese instante en el reloj de la zona indicada e `INTERVAL` representa lo que se suma. Antes de ejecutar, calcula a mano la hora UTC y la devolución local: son dos operaciones diferentes.

```sql
WITH reserva AS (
  SELECT TIMESTAMPTZ '2026-12-17 09:00:00-04:00' AS retirada
)
SELECT retirada AT TIME ZONE 'UTC' AS hora_utc,
       retirada AT TIME ZONE 'America/Santo_Domingo' AS hora_local,
       (retirada + INTERVAL '90 minutes')
         AT TIME ZONE 'America/Santo_Domingo' AS devolver_local
FROM reserva;
```

**Resultado esperado:** 2026-12-17 13:00:00 en UTC, 2026-12-17 09:00:00 en Santo Domingo y 2026-12-17 10:30:00 de devolución local. La conversión explícita evita depender de la zona elegida en la sesión.

## ¿Cuándo usarlo?

En reservas, registros y eventos que ocurren en un instante real. Si necesitas recordar la zona elegida por la persona para eventos futuros, guárdala aparte.

### Practica y comprueba

Añade 45 minutos, no 90, y devuelve solo la hora de devolución en UTC.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** contraste documental; ejecución pendiente en un servidor PostgreSQL.

[Tipos de fecha y hora](https://www.postgresql.org/docs/18/datatype-datetime.html) · [AT TIME ZONE](https://www.postgresql.org/docs/18/functions-datetime.html#FUNCTIONS-DATETIME-ZONECONVERT) · [Índice de referencia GoalKicker, capítulo 3](https://goalkicker.com/PostgreSQLBook/)

[04 · Crea una tabla y reconoce datos ausentes →](04-tablas-texto-y-null.md)
