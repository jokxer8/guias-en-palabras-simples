# 14 · Práctica intermedia: validación de pedidos por zona/fecha

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Una cafetería cierra sus ventas por día local, pero guarda el momento de cada pedido en UTC. Un pedido de madrugada en UTC puede pertenecer al día anterior en una zona de cuatro horas menos. Aprenderemos a comprobar esos límites antes de sumar.

### Antes de escribir

`DATETIME` guarda una fecha y hora sin conversión automática de zona; aquí acordamos que `instante_utc` contiene UTC. `CONVERT_TZ(instante_utc,'+00:00','-04:00')` convierte del desplazamiento UTC al destino fijo UTC−04:00. La coma separa sus tres argumentos; los signos en las cadenas representan desplazamientos, no una operación aritmética SQL. `DATE(...)` extrae la fecha. `DECIMAL(8,2)` conserva dinero con dos decimales. `SUM(total)` suma importes; `COUNT(*)` cuenta filas. `GROUP BY` agrupa por fecha, `ORDER BY` ordena; `AS dia_local` nombra la columna calculada. `PRIMARY KEY`, comillas, paréntesis y punto y coma funcionan como en capítulos anteriores. No uses un desplazamiento fijo para regiones con horario de verano; las zonas nombradas requieren tablas de zonas horarias cargadas.

![Hora UTC → Convierte primero → Agrupa fecha local](../assets/14-recorrido.svg)

## Recupera y prepara

Recuerda conteo, suma y fecha convertida. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. CONVERT_TZ traduce una hora antes de DATE y GROUP BY reúne los días resultantes.

**Predice antes de ejecutar:** Dos pedidos separados por un minuto UTC pueden pertenecer a distintos días locales? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

El total por día puede quedar asignado al día incorrecto si usamos la fecha UTC como fecha local.

## ¿Para qué?

Validar un informe de ventas por fecha de operación sin cambiar los datos originales.

## ¿Cómo?

En un servidor MySQL de laboratorio autorizado crea una base con nombre nuevo. Si existe, elige otro; no la borres. Predice a qué día corresponde cada pedido antes de ejecutar.

```sql
CREATE DATABASE guia_zona_lab;
USE guia_zona_lab;
CREATE TABLE pedidos(id INT PRIMARY KEY, instante_utc DATETIME, total DECIMAL(8,2));
INSERT INTO pedidos VALUES (1,'2026-12-01 03:59:00',25.00),(2,'2026-12-01 04:00:00',40.00),(3,'2026-12-01 18:00:00',60.00);
SELECT id,CONVERT_TZ(instante_utc,'+00:00','-04:00') AS hora_local FROM pedidos ORDER BY id;
SELECT DATE(CONVERT_TZ(instante_utc,'+00:00','-04:00')) AS dia_local,COUNT(*) AS cantidad,SUM(total) AS importe
FROM pedidos GROUP BY dia_local ORDER BY dia_local;
```

ID 1 es 30 de noviembre, 23:59; ID 2 es 1 de diciembre, 00:00; ID 3 es 1 de diciembre, 14:00. El resumen devuelve 30/11 con 1 pedido y 25.00, y 01/12 con 2 pedidos y 100.00. Si CONVERT_TZ devuelve NULL, comprueba argumentos; las zonas nombradas no son equivalentes a desplazamientos fijos. Si la fila 1 cae el día 1, verifica que convertiste antes de extraer DATE.

## ¿Cuándo usarlo?

Al cerrar operaciones que se guardan en UTC y se presentan en una zona de negocio definida.

## Ensayo guiado

Añade 4/2026-12-02 03:59:00/10.00 y 5/2026-12-02 04:00:00/15.00. Construye un informe con conteo y total por día local; compara con la suma global. Después usa destino UTC+02:00 para una segunda zona fija y explica las diferencias. No cambies la sesión ni el contenido almacenado.

### Investiga y modifica

Compara UTC−04 y UTC+02 sin cambiar los instantes almacenados. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Pedidos nuevos 1/2026-12-03 03:59:00/12,2/2026-12-03 04:00:00/18,3/2026-12-03 18:00:00/10.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Muestra las horas y fechas locales en UTC−04. |
| Intermedia | Cuenta y suma por día local, compara suma global. |
| Difícil | Repite para UTC+02 y explica el cambio de grupos y el total conservado; verifica que fuente no cambió. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Pedidos 1/2027-01-04 03:59/5,2/04:00/7,3/18:00/8 UTC: muestra hora local -04.
- **7 días:** Resume monto por día local y compara total original.
- **30 días:** Repite +02 y explica cambio de grupos, conservando suma de 20, sin cambiar fuente.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con el manual oficial de MySQL 8.4. Ejecución y restauración de laboratorio pendientes; los resultados indicados son esperados.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/date-and-time-functions.html) · [Referencia complementaria](https://dev.mysql.com/doc/refman/8.4/en/datetime.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/).

[← Anterior](13-practica-facil-organiza-el-catalogo.md)

**Siguiente, después de practicar:** [Capítulo 15](15-practica-avanzada-restauracion-verificada-con-innodb.md).
