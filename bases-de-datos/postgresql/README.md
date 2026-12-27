# PostgreSQL desde cero

![En palabras simples · PostgreSQL desde cero](assets/portada-en-palabras-simples.svg)

[← Bases de datos](../README.md) · [Catálogo](../../README.md) · [Capítulos](capitulos/README.md) · [Plan Maestro](PLAN-MAESTRO.md)

**Estado:** Completa · 15 capítulos publicados.

Usa PostgreSQL desde psql.


**Empieza aquí:** [preparación desde cero](PREPARA-TU-ENTORNO.md). Distingue la modalidad conceptual de un laboratorio autorizado. No necesitas instalar software para aprender los primeros conceptos; la ejecución sin entorno queda pendiente.

## Antes de empezar

El cliente psql y una base de práctica a la que ya tengas acceso. El primer capítulo no modifica datos.

## Empieza aquí

[Abre el primer capítulo](capitulos/01-ubicate-en-una-sesion-de-psql.md).

**Último capítulo:** [15 · Práctica avanzada: recuperar el catálogo y verificarlo](capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md).

## Tu ruta de aprendizaje

![Comprueba base y rol → Resume por estación → Restaura y compara el catálogo](assets/mapa-del-recorrido.svg)

1. Comprueba base y rol.
2. Resume por estación.
3. Restaura y compara el catálogo.

**Meta del recorrido:** Preparar un catálogo de estaciones, generar un informe reproducible y recuperar una copia aislada.

## Una prueba para aterrizarlo

Puedes tener una tabla `estaciones` en dos bases. Antes de contar bicicletas, confirma la base activa y el rol de la sesión. Si el contexto no coincide, detente aunque el nombre de la tabla sea correcto.

**Evidencia que puedes guardar al terminar:** Un reporte de estaciones que se puede reconstruir, con controles de rol y una comparación después de recuperar una copia.

## Qué comprobarás en el primer capítulo

**Resultado esperado:** La primera línea describe la conexión. La segunda muestra, por ejemplo, bicicletas_lab y un rol de práctica. No esperes esos nombres si en tu instalación los elegiste distintos.

**Práctica:** Anota la base y el rol efectivo. Si tienes acceso a otra base de laboratorio del mismo servidor, abre otra sesión y repite la consulta.

[Pistas](practicas/01-pistas.md) · [Rectifica tu solución](practicas/01-rectifica-tu-solucion.md)

## Completa tu recorrido

La ruta editorial está completa. Practica de forma progresiva: [fácil](capitulos/13-practica-facil-consulta-una-estacion.md), [intermedia](capitulos/14-practica-intermedia-demanda-por-horario-y-mantenimiento.md) y [avanzada](capitulos/15-practica-avanzada-recupera-el-catalogo-y-verificalo.md). Guarda evidencia de cada ejecución real; las pruebas de motor aún están pendientes.

[Libro de referencia y secuencia](PLAN-MAESTRO.md) · [Referencia oficial del primer capítulo](https://www.postgresql.org/docs/18/app-psql.html)

## Evaluación acumulativa por módulos

[Abre los tres retos de evaluación (01–04, 05–09 y 10–15)](EVALUACIONES-POR-MODULOS.md) · [Rectifica después de tu intento](practicas/rectifica-evaluaciones-modulos.md). Son controles de aprendizaje separados de los capítulos y no cambian su numeración.

## Recorrido recomendado de aprendizaje 3.1

[Preparación desde cero](PREPARA-TU-ENTORNO.md) · [Mapa de dependencias y evidencias](DEPENDENCIAS-APRENDIZAJE.md)

Avanza por cada tramo y prueba el encargo antes de continuar: [Evaluación 01–04](EVALUACIONES-POR-MODULOS.md#módulo-1) · [Evaluación 05–09](EVALUACIONES-POR-MODULOS.md#módulo-2) · [Evaluación 10–15](EVALUACIONES-POR-MODULOS.md#módulo-3). Si falta el motor, practica en modalidad conceptual; registra la ejecución como pendiente. Las evaluaciones no restringen la navegación ni cambian la numeración.
