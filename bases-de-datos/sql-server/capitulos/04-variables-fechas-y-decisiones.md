# 04 · Guarda una fecha y clasifica un plazo

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De la fecha de recepción al estado del plazo

El taller recibe un equipo el día 10 y promete terminar en tres días naturales. Calcularás el vencimiento y le pondrás un estado que pueda entender alguien que solo mira el informe.

## ¿Por qué?

Un taller promete revisar un equipo tres días después de recibirlo.

## ¿Para qué?

Explicar si la revisión está en plazo, vence hoy o se atrasó, con fechas fáciles de reproducir.

## ¿Cómo?

![Declara las fechas → Calcula el vencimiento → Clasifica el plazo](../assets/04-recorrido.svg)

DECLARE guarda valores en el lote. DATEFROMPARTS evita depender del formato de fecha de la sesión; DATEADD suma días. CASE devuelve una etiqueta, no ejecuta bloques como IF.

**Entorno:** SQL Server, con SSMS o sqlcmd y una base de laboratorio descartable. 

**Antes de ejecutar:** `DECLARE` crea variables del lote, nombres que aquí comienzan con `@` y sirven para guardar valores. `DATEFROMPARTS` construye una fecha de año, mes y día. `DATEADD` suma días; `CASE` elige qué etiqueta devuelve la consulta. Calcula primero el día de vencimiento en papel y luego decide qué prueba de `CASE` se cumple para el día 14.

```sql
DECLARE @recepcion date = DATEFROMPARTS(2026, 12, 10);
DECLARE @control date = DATEFROMPARTS(2026, 12, 14);
DECLARE @plazo int = 3;
DECLARE @vence date = DATEADD(day, @plazo, @recepcion);
SELECT @vence AS vencimiento,
       CASE WHEN @control > @vence THEN N'Vencido'
            WHEN @control = @vence THEN N'Vence hoy'
            ELSE N'En plazo' END AS estado;
```

**Resultado esperado:** 2026-12-13 | Vencido. Cuenta días naturales, no laborables.

## ¿Cuándo usarlo?

Para mostrar el estado de un plazo sin modificar registros. Ejecuta el ejemplo en un solo lote, sin GO entre la definición y el uso.

## Practica y comprueba

Cambia el control al día exacto y al día anterior, sin cambiar la recepción.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** Revisión documental; no ejecutado en SQL Server.

[Referencia técnica](https://learn.microsoft.com/en-us/sql/t-sql/functions/dateadd-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 8–10, 12–14, 20–21 y 42.

[← Anterior](03-consultas-alias-orden-y-paginacion.md) · [Siguiente →](05-esquemas-claves-y-numeracion.md)
