# Evaluaciones acumulativas · En palabras simples 3.0

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Prepara datos ficticios diferentes; anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–04 | [Módulo 1](#módulo-1) · Colección de material de arte |
| 05–08 | [Módulo 2](#módulo-2) · Informe de reservas de salas |

## Módulo 1
**Capítulos 01–04 · Colección de material de arte**

En mongosh conectado exclusivamente a un motor de prueba selecciona una base nueva. En colección nueva registra inicialmente cuatro fichas (_id, título, existencias, prestado): 11/Papel/4/false, 12/Pincel/1/false, 13/Tinta/8/true, 14/Lápiz/0/false. Filtra existencias desde 1 hasta 5 sin incluir prestado true; proyecta títulos y existencias. Después presta una unidad de 11 con actualización puntual e inspecciona la misma consulta.

**Datos y condiciones adicionales:** Asegura colección materiales_lab nueva, utiliza IDs numéricos, campo prestado booleano; añade quinta ficha 15/Cartulina/6/false fuera de límite superior y sexta 16/Regla/2/true dentro del rango pero prestada. Se requieren seis documentos ahora.

**Criterios de aceptación:** Registra nombre de base, predicción, IDs devueltos, cantidad de documentos antes/después y contadores. No uses datos reales ni filtros vacíos para escritura. Confirma consulta completa al terminar y demuestra que el resto no cambia.

**Comprobación exigida:** Rango [1,5] incluye 1 y excluye 0 y 6; además filtra prestado false. Proyecta título y existencias sin _id; para verificar IDs usa consulta de comprobación separada. Comprueba cómo queda el documento 11, cuáles fichas satisfacen el filtro y la cantidad de documentos.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |



**Nueva oportunidad (después de rectificar):** 21/Tela/1/false,22/Papel/5/false,23/Tinta/6/false,24/Lápiz/0/false,25/Brocha/3/true; cambia 22 a 4 y comprueba rango.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](RECTIFICA-EVALUACIONES.md#módulo-1) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 04](../capitulos/04-actualiza-documentos-con-operadores.md) · [Refuerzo desde el capítulo 01](../capitulos/01-documentos-colecciones-y-conexion-local.md) · [Siguiente capítulo 05](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md)

## Módulo 2
**Capítulos 05–08 · Informe de reservas de salas**

En colecciones nuevas registra autor ficticio (id A1) y reservas con sala/cupo/confirmada: Norte/2/true, Norte/4/true, Sur/3/true y Sur/8/false. Incluye referencia al autor, crea con upsert una reserva nueva de Sur/1/true, repite con mismo ID y cambia cupo a 2 sin sobrescribir sala. Consulta metadatos y agrega solo confirmadas por sala. Compara la misma consulta por sala antes y después de índice y elimina exclusivamente la nueva tras consultar su ID.

**Datos y condiciones adicionales:** Usa autor {_id:'A1', nombre:'Ada'}; reservas ID 11/Norte/2/true,12/Norte/4/true,13/Sur/3/true,14/Sur/8/false, campo autor_id 'A1'. Nueva reserva ID 15: upsert sala Sur, cupo1, confirmada true; repite con cupo2 y sesión conserva sala aunque $setOnInsert diga Este.

**Criterios de aceptación:** Entrega IDs y conteos del upsert, total y número de reservas confirmadas por sala, resultados/métricas del plan, y conteo tras eliminación. No esperes un plan particular; ninguna eliminación fuera del ID de prueba.

**Comprobación exigida:** Comprueba colección de reservas antes y después de repetir: sin duplicar el ID de la reserva; confirma referencia a A1 mediante consulta manual. Agrega solo confirmadas: después del cambio y antes de borrado, compara suma y conteo por sala, antes y después de borrar únicamente 15. No fuerces plan.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |



**Nueva oportunidad (después de rectificar):** reservas 21/Oeste/2/true,22/Este/4/true,23/Este/9/false; nueva 24/Oeste/1/true, luego cupo3 y $setOnInsert Norte. Agrega, compara y elimina solo 24.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](RECTIFICA-EVALUACIONES.md#módulo-2) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 08](../capitulos/08-indices-y-planes-de-consulta.md) · [Refuerzo desde el capítulo 05](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
