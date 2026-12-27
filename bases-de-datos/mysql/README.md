# MySQL desde cero

![En palabras simples · MySQL desde cero](assets/portada-en-palabras-simples.svg)

[← Bases de datos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** Recorrido editorial completo · 15 capítulos publicados.

Trabaja con el motor MySQL.


**Empieza aquí:** [preparación desde cero](PREPARA-TU-ENTORNO.md). Distingue la modalidad conceptual de un laboratorio autorizado. No necesitas instalar software para aprender los primeros conceptos; la ejecución sin entorno queda pendiente.

## Antes de empezar

Un cliente mysql y acceso autorizado a un servidor de práctica. Usa solo registros inventados.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-identifica-tu-servidor-y-tu-base.md).

**Último capítulo:** [15 · Práctica avanzada: restauración verificada con InnoDB](capitulos/15-practica-avanzada-restauracion-verificada-con-innodb.md).

## Tu ruta de aprendizaje

![Comprueba versión y base → Modela precios y pedidos → Verifica una restauración](assets/mapa-del-recorrido.svg)

1. Comprueba versión y base.
2. Modela precios y pedidos.
3. Verifica una restauración.

**Meta del recorrido:** Organizar pedidos con tipos adecuados, revisar permisos y comprobar una restauración de prueba.

## Una prueba para aterrizarlo

Una cafetería de práctica tiene precios de 78,50 y 62,25. Al elegir el tipo de dato, la prueba no es solo que se guarden: el total exacto debe ser 140,75. El tipo de dato se desarrolla en el [capítulo 02](capitulos/02-elige-tipos-para-precios-texto-y-datos-ausentes.md).

**Evidencia que puedes guardar al terminar:** Un catálogo que conserva bien sus importes, consultas por pedidos y una restauración en una base desechable.

## Qué comprobarás en el primer capítulo

**Resultado esperado:** La primera columna muestra la versión del servidor, no la del cliente. Si no habías seleccionado una base, DATABASE() devuelve NULL; después de USE debe indicar cafeteria_lab.

**Práctica:** Abre una sesión sin base predeterminada y otra con tu base de práctica seleccionada. Compara las dos primeras consultas sin modificar tablas.

[Pistas](practicas/01-pistas.md) · [Rectifica tu solución](practicas/01-rectifica-tu-solucion.md)

## Qué viene después

El recorrido de 15 capítulos está publicado. Completa las tres prácticas integradoras, conserva tus evidencias y vuelve a los capítulos que necesites reforzar. La ejecución en MySQL de laboratorio sigue pendiente de verificación.

[Libro de referencia y secuencia](PLAN-MAESTRO.md) · [Referencia oficial del primer capítulo](https://dev.mysql.com/doc/refman/8.4/en/information-functions.html)

## Evaluación acumulativa por módulos

[Abre los tres retos de evaluación (01–04, 05–09 y 10–15)](EVALUACIONES-POR-MODULOS.md) · [Rectifica después de tu intento](practicas/rectifica-evaluaciones-modulos.md). Son controles de aprendizaje separados de los capítulos y no cambian su numeración.

## Recorrido recomendado de aprendizaje 3.1

[Preparación desde cero](PREPARA-TU-ENTORNO.md) · [Mapa de dependencias y evidencias](DEPENDENCIAS-APRENDIZAJE.md)

Avanza por cada tramo y prueba el encargo antes de continuar: [Evaluación 01–04](EVALUACIONES-POR-MODULOS.md#módulo-1) · [Evaluación 05–09](EVALUACIONES-POR-MODULOS.md#módulo-2) · [Evaluación 10–15](EVALUACIONES-POR-MODULOS.md#módulo-3). Si falta el motor, practica en modalidad conceptual; registra la ejecución como pendiente. Las evaluaciones no restringen la navegación ni cambian la numeración.
