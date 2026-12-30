# Evaluaciones acumulativas · En palabras simples 3.0

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Prepara datos ficticios diferentes; anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–04 | [Módulo 1](#módulo-1) · Colección de material de arte |
| 05–08 | [Módulo 2](#módulo-2) · Informe de reservas de salas |
| 09–12 | [Módulo 3](#módulo-3) · Caso integrado |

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
[Rectificación del módulo (solo después del intento)](RECTIFICA-EVALUACIONES.md#módulo-2) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 08](../capitulos/08-indices-y-planes-de-consulta.md) · [Refuerzo desde el capítulo 05](../capitulos/05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Siguiente capítulo 09](../capitulos/09-operaciones-por-lotes.md)

## Módulo 3

**Capítulos 09–12 · Biblioteca itinerante**

En dos colecciones nuevas parte de 61/original. Diseña lote de inserciones 62/nuevo,61/duplicado,63/final; compara ordered true y false, con los mismos datos iniciales en ambas. No reutilices el estado. Después evalúa puntos 71/[4,1] y 72/[1,4] en contorno horizontal [[0,0],[6,0],[6,2],[0,2],[0,0]]; una importación invierte ambos pares. Predice los dos conjuntos de IDs. En otro catálogo ficticio 81/unidades 0,82/unidades 5,83 ausente; diseña clasificación de lectura para esos IDs y fallo tras ping correcto. Finalmente dibuja tres miembros elegibles y votantes A,B,C; A falla y B,C comunican; después solo B. Decide cuándo pueden elegir primario, y si aumentar copias permite recuperar un borrado.

**Entrega y criterios esenciales:** tabla de estados y código/traza de lotes, IDs correctos e invertidos, cuatro respuestas de la aplicación y decisiones de arquitectura justificadas. No cambies infraestructura; no uses datos reales. La consulta fallida no equivale a ausencia, el conteo no sustituye identidad y el éxito parcial no es una transacción.

**Recuperación del módulo después del cierre:** 24 h: repite lote con 91 inicial,92/nuevo,91/dup,93/final. 7 días: 95/0,96/3,97 ausente y fallo; predice las cuatro respuestas y la pertenencia de 95/[1,4],96/[4,1] en el contorno original. 30 días: tres nodos, uno comunicado; dos IDs con tres copias y un borrado. Decide si comprar más almacenamiento resuelve elección o recuperación histórica.

**Nueva oportunidad:** cambia lote inicial a 101/x, órdenes 102/y,101/z,103/w; puntos 111/[5,1],112/[1,5]; aplicación 121/0,122/8,123 ausente y fallo; C solo tras caer A,B. Repite la entrega completa.

Abre las ayudas solo si las necesitas, una a una, y registra la ayuda.

<details><summary>Pista 1 · módulo 3</summary>

Separa identidad, estado y cantidad de copias.

</details>

<details><summary>Pista 2 · módulo 3</summary>

¿Qué estado queda en cada lote tras el ID que ya existe?

</details>

<details><summary>Pista 3 · módulo 3</summary>

Compara IDs 71 y72 antes y después de invertirlos; revisa también fallo de lectura y voto único.

</details>

<details><summary>Pista 4 · módulo 3</summary>

Completa una tabla: modo/lote/IDs; consulta/estado; votos disponibles/total. Justifica recuperación histórica aparte.

</details>

Antes de mirar la solución, entrega predicción y evidencia. Marca ayuda utilizada y entorno. Utiliza la rúbrica común, 80 puntos orientativos y requisitos esenciales de seguridad y funcionamiento; si falta ejecución, no emitas nota definitiva.

[Rectificación del módulo](RECTIFICA-EVALUACIONES.md#módulo-3) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 12](../capitulos/12-replica-particion-y-disponibilidad.md) · [Refuerzo desde 09](../capitulos/09-operaciones-por-lotes.md) · [Siguiente capítulo 13](../capitulos/13-autenticacion-autorizacion-y-tls.md)

## Módulo 4

**Capítulos 13–14 · Recuperación segura de un catálogo**

Un operador tiene read en archivo_lab, un editor readWrite solo en archivo_lab y ambos usan certificado confiable e identidad válida. Traza operador/consulta, operador/escritura, editor/escritura y editor/consulta en otra base sin permisos. Después, editor con certificado no confiable. A las 08:00 la copia inmóvil del catálogo tiene 51/3 numérico,52/7 numérico. A las 11:00 se compara el destino aislado 51/3,53/7 y luego 51/3,52/"7" texto. Propón evidencia y orden para una actualización cuya compatibilidad no está confirmada.

**Entrega y criterios esenciales:** tabla por acción y barrera, comparación de identidades y tipos, revisión de metadatos/consultas y secuencia de recuperación/actualización. No desactives TLS ni restaures sobre el origen; no declares éxito por conteo.

**Recuperación del módulo después del cierre:** 24 h: read en A e identidad válida, TLS confiable: escritura en A, lectura en A. 7 días: origen 71/1,72/2; destino 71/1,73/2; señala falta y sobra. 30 días: restauración no probada, versión compatible sin confirmar; ordena controles.

**Nueva oportunidad:** lectura y escritura por usuario readWrite solo en B, y lectura en C; otra sesión identidad inválida, TLS confiable. Copia 81/4,82/8 numéricos frente a destino 81/4,82/"8". Repite comparación, control de metadatos y orden de actualización.

<details><summary>Pista 1 · módulo 4</summary>

Separa identidad, autorización y transporte.

</details>

<details><summary>Pista 2 · módulo 4</summary>

Qué recurso tiene el rol asignado y cuál no?

</details>

<details><summary>Pista 3 · módulo 4</summary>

Comprueba primero IDs y después tipos; detente si no hay evidencia de compatibilidad.

</details>

<details><summary>Pista 4 · módulo 4</summary>

Tabla: acción/recurso/puerta; copia/ID/tipo; destino/controles/decisión.

</details>

Registra ayuda y entorno. Usa la rúbrica común y 80 puntos orientativos, superando criterios esenciales de seguridad y funcionamiento. Si falta motor, conserva pruebas técnicas pendientes y no emitas nota definitiva.

[Rectificación del módulo](RECTIFICA-EVALUACIONES.md#módulo-4) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 14](../capitulos/14-copia-restauracion-y-actualizacion.md) · [Refuerzo desde 13](../capitulos/13-autenticacion-autorizacion-y-tls.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
