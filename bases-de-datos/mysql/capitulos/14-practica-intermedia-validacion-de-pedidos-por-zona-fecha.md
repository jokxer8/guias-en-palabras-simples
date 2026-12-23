# 14 · Práctica intermedia: validación de pedidos por zona/fecha

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Una cafetería cierra sus ventas por día local, pero guarda el momento de cada pedido en UTC. Un pedido de madrugada en UTC puede pertenecer al día anterior en una zona de cuatro horas menos. Aprenderemos a comprobar esos límites antes de sumar.

### Antes de escribir

`DATETIME` guarda una fecha y hora sin conversión automática de zona; aquí acordamos que `instante_utc` contiene UTC. `CONVERT_TZ(instante_utc,'+00:00','-04:00')` convierte del desplazamiento UTC al destino fijo UTC−04:00. La coma separa sus tres argumentos; los signos en las cadenas representan desplazamientos, no una operación aritmética SQL. `DATE(...)` extrae la fecha. `DECIMAL(8,2)` conserva dinero con dos decimales. `SUM(total)` suma importes; `COUNT(*)` cuenta filas. `GROUP BY` agrupa por fecha, `ORDER BY` ordena; `AS dia_local` nombra la columna calculada. `PRIMARY KEY`, comillas, paréntesis y punto y coma funcionan como en capítulos anteriores. No uses un desplazamiento fijo para regiones con horario de verano; las zonas nombradas requieren tablas de zonas horarias cargadas.

![Hora UTC → Convierte primero → Agrupa fecha local](../assets/14-recorrido.svg)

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

## Practica y comprueba

Añade 4/2026-12-02 03:59:00/10.00 y 5/2026-12-02 04:00:00/15.00. Construye un informe con conteo y total por día local; compara con la suma global. Después usa destino UTC+02:00 para una segunda zona fija y explica las diferencias. No cambies la sesión ni el contenido almacenado.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Validación:** Revisión documental con el manual oficial de MySQL 8.4. Ejecución y restauración de laboratorio pendientes; los resultados indicados son esperados.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/date-and-time-functions.html) · [Referencia complementaria](https://dev.mysql.com/doc/refman/8.4/en/datetime.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/).

[← Anterior](13-practica-facil-organiza-el-catalogo.md) · [Siguiente →](15-practica-avanzada-restauracion-verificada-con-innodb.md)
