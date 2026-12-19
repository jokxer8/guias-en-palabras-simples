# 07 · Convierte JSON y XML en filas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Dos formatos, la misma lista de pedidos

Un sistema entrega dos pedidos en JSON y otro en XML. El informe necesita las mismas dos columnas, `id` y `total`, sin importar de dónde vino la ficha.

## ¿Por qué?

Un sistema puede entregar pedidos en JSON y otro en XML. Antes de sumar, necesitas extraer los mismos campos de ambos.

## ¿Para qué?

`OPENJSON` convierte elementos JSON a filas con columnas declaradas; `nodes()` separa nodos XML y `value()` extrae un valor tipado.

## ¿Cómo?

![JSON o XML → Extrae campos → Compara las filas](../assets/07-recorrido.svg)

Usa una base de práctica de SQL Server 2016 o posterior con nivel de compatibilidad 130 o superior para `OPENJSON`. Ejecuta todo como un lote. No modifiques la compatibilidad de una base compartida; verifica `SELECT compatibility_level FROM sys.databases WHERE name = DB_NAME();` si no conoces el nivel.

**Antes de ejecutar:** `DECLARE` guarda cada documento para ensayarlo. `OPENJSON` lee los elementos de la lista y su `WITH` dice qué campo y tipo usar para cada columna. En XML, `nodes()` encuentra los elementos `pedido` y `value()` extrae sus atributos con el tipo indicado. Antes de ejecutar, apunta los dos pares de valores que deberían coincidir en ambos resultados.

```sql
DECLARE @j nvarchar(max)=N'[{"id":1,"total":12},{"id":2,"total":8}]';
SELECT id,total FROM OPENJSON(@j)
WITH (id int '$.id', total decimal(8,2) '$.total') ORDER BY id;

DECLARE @x xml=N'<pedidos><pedido id="1" total="12"/><pedido id="2" total="8"/></pedidos>';
SELECT p.n.value('(@id)[1]','int') AS id,
       p.n.value('(@total)[1]','decimal(8,2)') AS total
FROM @x.nodes('/pedidos/pedido') AS p(n) ORDER BY id;
```

**Resultado esperado:** Ambas consultas muestran 1/12.00 y 2/8.00. En XML, `@total` es un atributo y `[1]` indica que se toma un solo valor.

## ¿Cuándo usarlo?

Al importar documentos de terceros o migrar una integración. Comprueba campos y tipos antes de guardar; `ISJSON` verifica la sintaxis, no que tus campos tengan todos los valores válidos.

## Practica y comprueba

Calcula el total del ejemplo JSON y compáralo con la suma esperada.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en SQL Server pendiente.

[Referencia técnica](https://learn.microsoft.com/es-es/sql/t-sql/functions/openjson-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 26–32.

[← Anterior](06-combina-filas-y-resume-por-area.md) · [Lo que sigue →](../PLAN-MAESTRO.md)
