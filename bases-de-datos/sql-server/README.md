# SQL Server desde cero

![En palabras simples · SQL Server desde cero](assets/portada-en-palabras-simples.svg)

[← Bases de datos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** En desarrollo · 5 capítulos publicados.

Conoce el motor y su dialecto T-SQL.

## Antes de empezar

Una instancia de laboratorio accesible desde SSMS u otro cliente compatible. No practiques cambios en la base predeterminada del sistema.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-distingue-instancia-y-base.md).

**Último capítulo:** [05 · Separa el esquema, las claves y la numeración](capitulos/05-esquemas-claves-y-numeracion.md).

## Tu ruta de aprendizaje

![Distingue cliente e instancia → Consulta el stock del taller → Comprueba el respaldo y el acceso](assets/mapa-del-recorrido.svg)

1. Distingue cliente e instancia.
2. Consulta el stock del taller.
3. Comprueba el respaldo y el acceso.

**Meta del recorrido:** Consultar movimientos, preparar un informe y verificar el acceso y la restauración en un taller ficticio.

## Una prueba para aterrizarlo

Abre dos ventanas de consulta en la misma instancia de prueba. La versión del motor debe coincidir; la base activa puede variar. Esa diferencia explica por qué el mismo nombre de tabla puede referirse a datos distintos.

**Evidencia que puedes guardar al terminar:** Un inventario de prueba con un informe de movimientos y controles independientes de restauración y permisos.

## Qué comprobarás en el primer capítulo

**Resultado esperado:** La primera columna muestra la versión del motor. La segunda muestra la base activa de esa ventana. Puede ser master si esa es tu base predeterminada; no la uses para practicar cambios.

**Práctica:** Ejecuta el bloque en dos ventanas del mismo servidor, cada una sobre una base de laboratorio distinta, si tienes ambas disponibles.

[Pistas](practicas/01-pistas.md) · [Rectifica tu solución](practicas/01-rectifica-tu-solucion.md)

## Qué viene después

**02 · Trabaja con tipos, conversiones y texto Unicode** (pendiente). El Plan Maestro pone los temas en orden y reserva las prácticas fácil, intermedia y avanzada para el final.

[Libro de referencia y secuencia](PLAN-MAESTRO.md) · [Referencia oficial del primer capítulo](https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql)
