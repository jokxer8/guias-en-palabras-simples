# 03 · Tiempo, zonas e intervalos

[← Anterior](02-elige-tipos-exactos-y-booleanos.md) · [Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda tipos y valores de fecha. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. TIMESTAMPTZ representa un instante; AT TIME ZONE presenta su hora local; INTERVAL suma duración.

**Predice antes de ejecutar:** Al representar 09:00−04 en UTC qué hora cambia? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

**Antes de ejecutar:** `-04:00` identifica el desplazamiento en la entrada. Calcula a mano la hora UTC del retiro y la hora de devolución en Santo Domingo: son dos operaciones diferentes.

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

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** 2026-12-17 13:00:00 en UTC, 2026-12-17 09:00:00 en Santo Domingo y 2026-12-17 10:30:00 de devolución local. La conversión explícita evita depender de la zona elegida en la sesión.

</details>

## ¿Cuándo usarlo?

En reservas, registros y eventos que ocurren en un instante real. Si necesitas recordar la zona elegida por la persona para eventos futuros, guárdala aparte.

## Ensayo guiado

Añade 45 minutos, no 90, y devuelve solo la hora de devolución en UTC.

### Investiga y modifica

Cambia solo la duración de la reserva y compara la hora de devolución en ambas zonas. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Retirada 2026-12-18 23:30:00-04:00; duración 90 min.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Muestra hora UTC y Santo Domingo. |
| Intermedia | Calcula retorno local sumando la duración. |
| Difícil | Compara con otra presentación UTC y explica por qué atraviesa medianoche local; conserva el instante original. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Salida 2027-01-01 23:50−04, duración 20 min: presenta UTC.
- **7 días:** Calcula retorno en Santo Domingo con intervalo y fecha.
- **30 días:** Una entrega cruza medianoche local; muestra instante UTC y local al comienzo/final y explica por qué el instante no cambia al representar.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** contraste documental; ejecución pendiente en un servidor PostgreSQL.

[Tipos de fecha y hora](https://www.postgresql.org/docs/18/datatype-datetime.html) · [AT TIME ZONE](https://www.postgresql.org/docs/18/functions-datetime.html#FUNCTIONS-DATETIME-ZONECONVERT) · [Índice de referencia GoalKicker, capítulo 3](https://goalkicker.com/PostgreSQLBook/)

**Siguiente, después de practicar:** [Capítulo 04](04-tablas-texto-y-null.md).
