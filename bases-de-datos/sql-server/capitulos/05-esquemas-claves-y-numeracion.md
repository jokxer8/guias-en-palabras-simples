# 05 · Separa el esquema, las claves y la numeración

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Dos números con trabajos distintos

La orden necesita un ID interno. El comprobante tiene una numeración de negocio aparte. Vas a comprobar que ambos aparecen después de registrar dos órdenes, sin dejar objetos en el laboratorio.

## ¿Por qué?

Una orden y un comprobante necesitan identificadores distintos.

## ¿Para qué?

Separar el nombre de la tabla, la identificación de la fila y un número de negocio.

## ¿Cómo?

![Califica el objeto → Distingue los números → Comprueba la unicidad](../assets/05-recorrido.svg)

Califica los objetos con dbo. PRIMARY KEY identifica la fila; UNIQUE protege el comprobante. IDENTITY numera en la tabla; SEQUENCE es un objeto separado al que se le pide el próximo valor.

**Entorno:** SQL Server, con SSMS o sqlcmd y una base de laboratorio descartable. Abre una conexión nueva, sin transacción pendiente, en una base vacía y desechable llamada `Guias_SQLServer_Lab`.

**Antes de ejecutar:** `dbo` es el esquema que agrupa los objetos del ejemplo. `IDENTITY` asigna IDs en la tabla; `SEQUENCE` genera números que se piden con `NEXT VALUE FOR`. `PRIMARY KEY` identifica la orden y `UNIQUE` impide repetir el comprobante. Las dos comprobaciones iniciales detienen el bloque si no estás en el laboratorio vacío previsto. Predice qué pares de números saldrán antes de `ROLLBACK`.

```sql
IF DB_NAME() <> N'Guias_SQLServer_Lab'
    THROW 50001, 'Selecciona la base desechable Guias_SQLServer_Lab.', 1;
IF OBJECT_ID(N'dbo.OrdenGuia05') IS NOT NULL
   OR OBJECT_ID(N'dbo.ComprobanteGuia05') IS NOT NULL
    THROW 50002, 'La práctica requiere nombres libres; no borres objetos existentes.', 1;

SET XACT_ABORT ON;
BEGIN TRANSACTION;
CREATE SEQUENCE dbo.ComprobanteGuia05 AS int START WITH 1000 INCREMENT BY 1;
CREATE TABLE dbo.OrdenGuia05 (
  orden_id int IDENTITY(1,1) PRIMARY KEY,
  comprobante int NOT NULL UNIQUE,
  detalle nvarchar(60) NOT NULL
);
INSERT INTO dbo.OrdenGuia05 (comprobante, detalle)
VALUES (NEXT VALUE FOR dbo.ComprobanteGuia05, N'Revisión de pantalla');
INSERT INTO dbo.OrdenGuia05 (comprobante, detalle)
VALUES (NEXT VALUE FOR dbo.ComprobanteGuia05, N'Revisión de teclado');
SELECT orden_id, comprobante, detalle FROM dbo.OrdenGuia05 ORDER BY orden_id;
ROLLBACK TRANSACTION;
```

**Resultado esperado:** Verás 1/1000 y 2/1001. El ensayo revierte sus objetos. Una secuencia que ya existía puede dejar saltos al revertir una transacción que consumió números. Cierra la sesión al terminar.

## ¿Cuándo usarlo?

Cuando una regla de negocio exige unicidad independientemente de cómo se generó el valor. No prometas numeración sin saltos.

## Practica y comprueba

Antes de ROLLBACK, consulta si hay comprobantes repetidos. No insertes un duplicado en este bloque.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** Revisión documental; no ejecutado en SQL Server.

[Referencia técnica](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-sequence-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 15–16, 35, 53–58, 70, 78, 88 y 111.

[← Anterior](04-variables-fechas-y-decisiones.md) · [Siguiente →](06-combina-filas-y-resume-por-area.md)
