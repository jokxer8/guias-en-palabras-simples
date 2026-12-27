# 14 · Práctica intermedia: demanda por horario y mantenimiento

[Inicio](../README.md) · [← Anterior](13-practica-facil-consulta-una-estacion.md) · [Índice](README.md)

Una estación de bicicletas recibe solicitudes en distintos horarios. Queremos saber cuándo concentra la demanda y si coincide con una ventana de mantenimiento. Un total diario puede ocultar una hora crítica. Hoy conectaremos fechas, agrupaciones y decisiones de mantenimiento en un informe reproducible.

## Recupera y prepara

Recuerda hora, intervalo y suma agrupada. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. date_trunc('hour', momento) agrupa por hora; >= inicio y < fin forma intervalo semiabierto sin contar dos veces el límite.

**Predice antes de ejecutar:** Una solicitud exactamente a las 10:00 pertenece al tramo 09:00–10:00? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

En psql, abre una sesión nueva en una base de laboratorio. `CREATE TEMP TABLE` crea una tabla que se elimina al terminar la sesión; `timestamp` guarda fecha y hora sin zona y aquí todas representan la misma hora local ficticia (no mezcles zonas). `integer` guarda enteros. `INSERT INTO … VALUES` agrega filas; las comillas simples encierran valores de texto y fecha, los paréntesis agrupan valores o argumentos, las comas los separan, el punto y coma termina una sentencia. `date_trunc('hour', momento)` redondea hacia abajo al inicio de la hora, no al valor más cercano. `AS` da un nombre a un resultado; `SUM` suma valores por grupo. `GROUP BY` agrupa filas de la misma hora, `ORDER BY` las ordena. `>=` incluye el límite inferior y `<` excluye el superior; `AND` exige ambas condiciones. Así una solicitud justo a las 10:00 no pertenece a las 09:00.

## ¿Por qué?

Una ventana de mantenimiento elegida sin conocer la demanda puede dejar usuarios sin servicio.

## ¿Para qué?

Para identificar la hora de mayor demanda y contar las solicitudes coincidentes con una ventana concreta.

## ¿Cómo?

![Hora de solicitud → Agrupa y suma → Ventana con límites](../assets/14-practica-intermedia-demanda-por-horario-y-mantenimiento.svg)

Primero identifica la hora de cada fila. Después suma cantidades por hora. Antes de ejecutar el tercer bloque, predice qué cantidad quedará dentro de la ventana 09:00–10:00.

```sql
CREATE TEMP TABLE solicitudes (momento timestamp, cantidad integer);
INSERT INTO solicitudes VALUES
 ('2026-12-23 08:40', 2), ('2026-12-23 09:05', 4),
 ('2026-12-23 09:55', 3), ('2026-12-23 10:00', 1);

SELECT date_trunc('hour', momento) AS hora, SUM(cantidad) AS demanda
FROM solicitudes GROUP BY date_trunc('hour', momento)
ORDER BY hora;

SELECT SUM(cantidad) AS afectadas FROM solicitudes
WHERE momento >= '2026-12-23 09:00'
  AND momento < '2026-12-23 10:00';
```

El informe devuelve 08:00 → 2, 09:00 → 7 y 10:00 → 1. La ventana afecta 7 solicitudes. Si devuelve 8, probablemente incluiste el límite superior. Si aparece una fila por minuto, revisa el agrupamiento. Evita trasladar este resultado a un horario real: aquí no hay zona horaria ni medidas de disponibilidad reales.

## ¿Cuándo usarlo?

Cuando necesitas decidir una ventana de mantenimiento a partir de datos comparables y comprobar los límites de un intervalo.

## Ensayo guiado

En otra sesión, prepara una tabla temporal con solicitudes de la estación Museo el 24 de diciembre: 07:50 (2), 08:00 (5), 08:30 (1), 09:00 (3), 09:45 (1). Agrupa por hora, elige la hora completa de menor demanda entre las tres observadas y cuenta cuántas solicitudes coinciden con tu ventana. Luego explica si 08:00 pertenece a una ventana que termina exactamente a esa hora, y qué dato adicional necesitarías para decidir si el mantenimiento es aceptable. Guarda las consultas, sus salidas y tu decisión razonada.

### Investiga y modifica

Desplaza solo la ventana a 10:00–11:00 y contrasta. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Solicitudes 08:59/2,09:00/3,09:59/4,10:00/5 el 24 dic 2026.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Agrupa demanda por hora y ordena. |
| Intermedia | Cuenta demanda afectada de 09:00 a 10:00, sin incluir extremo final. |
| Difícil | Compara la ventana 09:00–10:00 y la 10:00–11:00 (ambos extremos superiores excluidos) con suma global e identifica fila fuera de ambas. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Demandas 08:55/2,09:00/4,09:30/5,10:00/1 el 25/12/26: agrupa por hora.
- **7 días:** Suma tramo desde 09:00 hasta antes de 10:00.
- **30 días:** Compara tramos 09–10 y 10–11; identifica dato de 08:55 fuera y concilia con suma 12.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental; ejecución en el motor y verificación del entorno pendientes. Los resultados descritos son esperados, no medidos.

[Funciones de fecha y hora de PostgreSQL 18](https://www.postgresql.org/docs/18/functions-datetime.html) · [SELECT](https://www.postgresql.org/docs/18/sql-select.html).

[← Anterior](13-practica-facil-consulta-una-estacion.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 15](15-practica-avanzada-recupera-el-catalogo-y-verificalo.md).
