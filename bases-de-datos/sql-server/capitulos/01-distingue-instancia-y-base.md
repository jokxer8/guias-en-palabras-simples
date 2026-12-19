# 01 · Distingue la instancia y la base de datos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Una **instancia** de SQL Server es el motor al que se conecta tu herramienta; dentro puede haber varias **bases de datos**. La ventana de consultas de SSMS no es ninguna de las dos: es donde escribes. Usarás `SERVERPROPERTY('ProductVersion')` para identificar la versión del motor y `DB_NAME()` para comprobar qué base está activa. No necesitas crear ni modificar tablas.

## ¿Por qué?

En el taller ficticio, abrir SQL Server Management Studio no garantiza que estés mirando el inventario de prueba. El cliente y el motor son programas distintos.

## ¿Para qué?

Separar ventana de consulta, versión del motor y base activa.

## ¿Cómo?

![Cliente → instancia de SQL Server → base activa](../assets/01-recorrido.svg)

En una instancia desechable o de práctica, abre una consulta en SSMS o un cliente que ejecute T-SQL. Selecciona `taller_lab` en el selector solo si ya existe. Ejecuta este bloque: no necesita GO y no crea ni modifica tablas.

```sql
SELECT
  SERVERPROPERTY('ProductVersion') AS version_motor,
  DB_NAME() AS base_actual;
```

**Resultado esperado:** La primera columna muestra la versión del motor. La segunda muestra la base activa de esa ventana. Puede ser master si esa es tu base predeterminada; no la uses para practicar cambios.

## ¿Cuándo usarlo?

Antes de ejecutar un ejemplo de T-SQL o de comparar resultados entre dos instancias. La sintaxis de esta conexión no corresponde a MySQL ni a PostgreSQL.

### Practica y comprueba

Ejecuta el bloque en dos ventanas del mismo servidor, cada una sobre una base de laboratorio distinta, si tienes ambas disponibles.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Validación:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Trabaja con tipos, conversiones y texto Unicode](02-tipos-conversiones-y-texto-unicode.md).
