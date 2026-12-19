# 02 · Trabaja con tipos, conversiones y texto Unicode

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](01-distingue-instancia-y-base.md) · [Siguiente →](03-consultas-alias-orden-y-paginacion.md)

## Un nombre con ñ y un precio que tal vez no se puede convertir

El taller recibe «Piñón» como nombre y dos textos donde espera importes. Aprenderás a conservar el nombre y a identificar qué texto puede convertirse en un número.

## ¿Por qué?

Si el taller guarda los importes como texto, no siempre podrá sumarlos. Y un nombre como «Piñón» no debería depender de que la página de códigos reconozca el acento.

## ¿Para qué?

Elige un tipo según lo que representa el dato. Usa `decimal(8,2)` para un importe con dos decimales (ocho dígitos en total, seis antes del punto) y `nvarchar` para almacenar nombres en Unicode. En T-SQL, escribe el prefijo `N` en los literales Unicode, como `N'Piñón'`.

## ¿Cómo?

![Nombre o importe → tipo y conversión → valor o NULL](../assets/02-recorrido.svg)

Ejecuta en una conexión de laboratorio de SQL Server. No crea ni cambia tablas:

**Antes de ejecutar:** `N` indica un literal Unicode; `CAST` convierte una expresión a un tipo indicado y `AS` también se usa fuera de `CAST` para poner una etiqueta a la salida. `TRY_CONVERT` devuelve `NULL` si una conversión admitida no se logra. Antes de ejecutar, clasifica `N'24.50'` y `N'por revisar'`: ambos son texto al entrar, pero solo uno representa un importe.

```sql
SELECT N'Piñón' AS pieza,
       CAST(24.50 AS decimal(8,2)) AS precio,
       TRY_CONVERT(decimal(8,2), N'24.50') AS importe_valido,
       TRY_CONVERT(decimal(8,2), N'por revisar') AS importe_invalido;
```

**Comprueba:** la pieza conserva su nombre, las dos primeras expresiones de importe valen 24.50 y la última devuelve `NULL`. Con `CAST` o `CONVERT`, un texto de este ejemplo que no representa un decimal daría error. `TRY_CONVERT` devuelve `NULL` cuando falla una conversión admitida; una conversión explícitamente prohibida puede dar error de todos modos.

## ¿Cuándo usarlo?

Al diseñar una columna o importar filas. Conserva el texto original si necesitas distinguir entre un valor ausente y uno inválido: ambos pueden acabar como `NULL` después de la conversión.

### Practica y comprueba

Convierte dos textos de una lista de precios: `N'19.90'` y `N'pendiente'`. Conserva lo recibido al lado del importe convertido.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental; ejecución pendiente en SQL Server.

[Tipos decimal y numeric](https://learn.microsoft.com/en-us/sql/t-sql/data-types/decimal-and-numeric-transact-sql) · [nchar y nvarchar](https://learn.microsoft.com/en-us/sql/t-sql/data-types/nchar-and-nvarchar-transact-sql) · [TRY_CONVERT](https://learn.microsoft.com/en-us/sql/t-sql/functions/try-convert-transact-sql)
