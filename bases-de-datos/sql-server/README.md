# SQL Server desde cero

![En palabras simples · SQL Server desde cero](assets/portada-en-palabras-simples.svg)

[← Bases de datos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** Completa · 15 capítulos publicados.

Conoce el motor y su dialecto T-SQL.


**Empieza aquí:** [preparación desde cero](PREPARA-TU-ENTORNO.md). Distingue la modalidad conceptual de un laboratorio autorizado. No necesitas instalar software para aprender los primeros conceptos; la ejecución sin entorno queda pendiente.

## Antes de empezar

Una instancia de laboratorio accesible desde SSMS u otro cliente compatible. No practiques cambios en la base predeterminada del sistema.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-distingue-instancia-y-base.md).

**Último capítulo:** [15 · Práctica avanzada: respaldo restaurado y control de acceso con datos ficticios](capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md).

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

## Completa tu recorrido

La ruta editorial está completa. Practica de forma progresiva: [fácil](capitulos/13-practica-facil-consulta-el-catalogo.md), [intermedia](capitulos/14-practica-intermedia-reporte-de-movimientos.md) y [avanzada](capitulos/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.md). Guarda evidencia de cada ejecución real; las pruebas de motor aún están pendientes.

[Libro de referencia y secuencia](PLAN-MAESTRO.md) · [Referencia oficial del primer capítulo](https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql)

## Evaluación acumulativa por módulos

[Abre los tres retos de evaluación (01–04, 05–09 y 10–15)](EVALUACIONES-POR-MODULOS.md) · [Rectifica después de tu intento](practicas/rectifica-evaluaciones-modulos.md). Son controles de aprendizaje separados de los capítulos y no cambian su numeración.

## Recorrido recomendado de aprendizaje 3.1

[Preparación desde cero](PREPARA-TU-ENTORNO.md) · [Mapa de dependencias y evidencias](DEPENDENCIAS-APRENDIZAJE.md)

Avanza por cada tramo y prueba el encargo antes de continuar: [Evaluación 01–04](EVALUACIONES-POR-MODULOS.md#módulo-1) · [Evaluación 05–09](EVALUACIONES-POR-MODULOS.md#módulo-2) · [Evaluación 10–15](EVALUACIONES-POR-MODULOS.md#módulo-3). Si falta el motor, practica en modalidad conceptual; registra la ejecución como pendiente. Las evaluaciones no restringen la navegación ni cambian la numeración.
