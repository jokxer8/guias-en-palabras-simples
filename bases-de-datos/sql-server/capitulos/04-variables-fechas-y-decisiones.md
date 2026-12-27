# 04 · Guarda una fecha y clasifica un plazo

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda tipo date y variables del entorno T-SQL. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. DECLARE @ identifica una variable; DATEFROMPARTS genera fecha, DATEADD suma plazo; CASE elige una expresión según condiciones.

**Predice antes de ejecutar:** Un control exactamente en el vencimiento produce qué etiqueta? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## De la fecha de recepción al estado del plazo

El taller recibe un equipo el día 10 y promete terminar en tres días naturales. Calcularás el vencimiento y le pondrás un estado que pueda entender alguien que solo mira el informe.

## ¿Por qué?

Un taller promete revisar un equipo tres días después de recibirlo.

## ¿Para qué?

Explicar si la revisión está en plazo, vence hoy o se atrasó, con fechas fáciles de reproducir.

## ¿Cómo?

![Declara las fechas → Calcula el vencimiento → Clasifica el plazo](../assets/04-recorrido.svg)

**Entorno:** SQL Server, con SSMS o sqlcmd y una base de laboratorio descartable. 

**Antes de ejecutar:** `DECLARE` crea variables del lote, nombres que aquí comienzan con `@` y sirven para guardar valores. `DATEFROMPARTS` construye una fecha de año, mes y día. `DATEADD` suma días; `CASE` elige qué etiqueta devuelve la consulta. Calcula primero el día de vencimiento en papel y luego decide qué prueba de `CASE` se cumple para el día 14.

`DATEFROMPARTS` evita depender del formato de fecha de la sesión. `CASE` devuelve un valor; no ejecuta bloques de instrucciones como `IF`.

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

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** 2026-12-13 | Vencido. Cuenta días naturales, no laborables.

</details>

## ¿Cuándo usarlo?

Para mostrar el estado de un plazo sin modificar registros. Ejecuta el ejemplo en un solo lote, sin GO entre la definición y el uso.

## Ensayo guiado

Cambia el control al día exacto y al día anterior, sin cambiar la recepción.

### Investiga y modifica

Cambia solo control un día antes y otro después de vencimiento. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Recepción 2026-12-20, plazo 2 días, controles 21,22,23 dic.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Calcula fecha de vencimiento. |
| Intermedia | Clasifica tres fechas de control sin cambiar recepción ni plazo. |
| Difícil | Diseña tres pruebas límite para demostrar que CASE no confunde vencer hoy con vencido; entrega fecha y etiqueta. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Recepción 2027-01-30, plazo 2 días: calcula vencimiento.
- **7 días:** Clasifica 31 enero,1 y 2 febrero en plazo/vence hoy/vencido.
- **30 días:** Un programa marca vencido el 1 febrero. Distingue = de > comparando las tres fechas y fija texto esperado.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; no ejecutado en SQL Server.

[Referencia técnica](https://learn.microsoft.com/en-us/sql/t-sql/functions/dateadd-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 8–10, 12–14, 20–21 y 42.

[← Anterior](03-consultas-alias-orden-y-paginacion.md)

## Comprueba el módulo 1 antes de seguir

Ya exploraste Instancia, cliente y base activa; Unicode, decimal y TRY_CONVERT; ORDER BY, OFFSET y FETCH; DATEADD y CASE. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 01–04](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](01-distingue-instancia-y-base.md) · [Continuar después: capítulo 05](05-esquemas-claves-y-numeracion.md)
