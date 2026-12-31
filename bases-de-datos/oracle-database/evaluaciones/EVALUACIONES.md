# Evaluaciones acumulativas · En palabras simples 3.0

[Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

Resuelve al final de cada tramo, sin copiar ejemplos. Prepara datos ficticios diferentes; anota predicción y obtén evidencia propia. Si no tienes el entorno, registra solo revisión de diseño y ejecución pendiente. No marques como aprobado un caso que no ejecutaste.

| Módulo | Capacidad observada |
|---|---|
| 01–04 | [Módulo 1](#módulo-1) · Registro ficticio de visitas |
| 05–08 | [Módulo 2](#módulo-2) · Registro de inscripciones a clubes |
| 09–12 | [Módulo 3](#módulo-3) · Caso integrado |
| 13–16 | [Módulo 4](#módulo-4) · Recuperación de catálogo |

## Módulo 1
**Capítulos 01–04 · Registro ficticio de visitas**

En esquema desechable confirma servicio y esquema, consulta con DUAL el importe de 4 entradas a 75 y fecha 2027-02-27+2. Diseña tabla de visitas con identificador único, fecha, actividad no nula y cantidad no negativa; usa secuencia para dos filas válidas, una con 0 y otra con 4.

**Datos y condiciones adicionales:** Define visitas(id,fecha,actividad,cantidad) con PK, actividad NOT NULL y cantidad CHECK >=0 (cantidad NOT NULL si debe conocerse). Usa secuencia nueva para dos filas: fecha 2027-03-01, actividades Lectura y Museo, cantidades 0 y 4. El ID exacto se obtiene de la secuencia.

**Criterios de aceptación:** Entrega consultas, predicciones, DDL y filas. Prueba cantidad negativa, ID ya utilizado y actividad NULL; confirma solo válidos. No utilices esquemas reales, ni cambies autocommit en otros entornos.

**Comprobación exigida:** Pruebas inválidas separadas con fechas y nombres válidos salvo el atributo a evaluar: cantidad -1, ID ya guardado, actividad NULL. Verifica que la válida de cero permanece. Registra resultado 4 entradas a 75, fecha de retorno y formato ISO.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |



**Nueva oportunidad (después de rectificar):** dos filas 2027-04-01 (Danza,2) y (Lectura,0), importe 3×40; fecha 2027-03-30+2. Ejecuta pruebas independientes de -1, ID duplicado y NULL.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](RECTIFICA-EVALUACIONES.md#módulo-1) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 04](../capitulos/04-tablas-claves-restricciones-y-secuencias.md) · [Refuerzo desde el capítulo 01](../capitulos/01-instancia-servicio-esquema-y-conexion.md) · [Siguiente capítulo 05](../capitulos/05-combinaciones-paginacion-y-cte.md)

## Módulo 2
**Capítulos 05–08 · Registro de inscripciones a clubes**

Con CTE ficticias, clubes 1=Arte, 2=Lectura, 3=Debate; inscripciones 101 en Arte con 8 cupos, 102 en Arte con 6, 103 en Debate con 4. Compara INNER y LEFT JOIN, resume cantidad y promedio por club con inscripciones y ordena detalle con ventana. En tabla nueva de laboratorio confirma dos filas (101,8),(102,6); suma 1 a 101, crea marca, elimina 102, retrocede a marca y finalmente revierte transacción. Calcula en bloque PL/SQL las 3 mesas de 4 sillas más 2 extras.

**Datos y condiciones adicionales:** Añade inscripción 104 en Arte con 8 cupos y presenta CTE fuera de orden (104,102,101,103). La ventana ordena cupos descendentes e ID ascendente por club, conserva todas las inscripciones. Para transacción solo tabla nueva de dos filas ya confirmadas como indica enunciado, sin mezclar CTE ni DDL.

**Criterios de aceptación:** Entrega consultas y predicciones, tabla de estados antes/después de ambas reversiones y salida del bloque; conserva filas originales. Desactiva autocommit en práctica y evita DDL durante transacción.

**Comprobación exigida:** Compara cardinalidad de INNER y LEFT; calcula el número de inscripciones, total y promedio por club, y demuestra cómo desempatas 101 y104 de Arte. Comprueba tabla tras cambio a 101=9, tras borrar 102, tras vuelta a marca y rollback final.

| Prueba o caso | Predicción | Resultado observado | Estado y ayuda utilizada |
|---|---|---|---|
| Normal | | | |
| Límite | | | |
| Rechazo / alternativa | | | |



**Nueva oportunidad (después de rectificar):** clubes 4 Arte,5 Cine,6 Teatro; inscripciones 201/4/5,202/4/5,203/6/3. Tabla transaccional 201=5,202=5: suma 2 a 201, marca, borra 202, revierte parcial y total; bloque 2 mesas de 5 más 1.

**Antes de continuar:** intenta sin ayuda. Si necesitas pistas, regístralo aparte; tras consultar la solución, repite una variante independiente.\
[Rectificación del módulo (solo después del intento)](RECTIFICA-EVALUACIONES.md#módulo-2) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 08](../capitulos/08-bloques-plsql-y-variables.md) · [Refuerzo desde el capítulo 05](../capitulos/05-combinaciones-paginacion-y-cte.md) · [Siguiente capítulo 09](../capitulos/09-decisiones-bucles-y-colecciones.md)

## Módulo 3

**Capítulos 09–12 · Reparto de suministros**

Cantidades 2,4,7,4: usa un bucle y decisión inclusiva para sumar solo cantidades >=4. Define función local costo(cantidad) que devuelve cantidad × 6 y un procedimiento de salida; calcula costo(4)+3 y costo(7)+3. Con filas ID/unidades 43/0,41/4,42/8, crea cursor con filtro >=4 y ORDER BY ID; luego colección con BULK COLLECT de IDs que cumplen; repite con >=9. Finalmente representa consulta SELECT INTO de regalos 51/0,52/6,52/9,53 ausente. Prepara tres tratamientos de cardinalidad, y diseña la firma de un paquete que separa lectura de presentación. No crees el paquete ni tablas permanentes; usa DUAL como en 11/12.

**Entrega y criterios esenciales:** bloque o traza con suma (no cuenta), costo retornado componible, IDs y COUNT antes de acceder, clasificación de tres solicitudes, contrato del paquete, sin ocultar errores ni tocar producción. Casos normal, igualdad e interior, consulta vacía y fila válida cero.

**Recuperación del módulo tras cierre:** 24 h: cantidades 3,4,5,4, suma >=4 y costo(5)+3 con costo×6. 7 días: 61/0,62/2,63/5; cursor >=2, luego >=6; qué cambia en colección. 30 días: 71/0,72/4,72/6 y 73 ausente; explica cómo una función que devuelve cero ante cualquier error impediría diagnosticar datos.

**Nueva oportunidad:** cantidades 1,3,6,3, suma >=3, costo×8 para 3 y6 más 2; filas 83/0,81/3,82/8 filtro >=3 luego >=9; regalos 91/0,92/2,92/4,93 ausente. Repite la entrega.

Abre las ayudas solo si las necesitas, una a una, y registra la ayuda.

<details><summary>Pista 1 · módulo 3</summary>

Una función retorna y el procedimiento actúa; COUNT es cardinalidad.

</details>

<details><summary>Pista 2 · módulo 3</summary>

¿Qué cantidad interior cumple sin ser igual a 4?

</details>

<details><summary>Pista 3 · módulo 3</summary>

Traza sumas, IDs y cardinalidad de cada solicitud antes de tratar excepciones.

</details>

<details><summary>Pista 4 · módulo 3</summary>

Plantilla parcial: IF cantidad ___ 4 THEN suma := suma + ___; END IF;; SELECT ... BULK COLLECT INTO ...; registra excepciones según número de filas.

</details>

Antes de mirar la solución, entrega predicción y evidencia. Marca ayuda utilizada y entorno. Utiliza la rúbrica común, 80 puntos orientativos y requisitos esenciales de seguridad y funcionamiento; si falta ejecución, no emitas nota definitiva.

[Rectificación del módulo](RECTIFICA-EVALUACIONES.md#módulo-3) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 12](../capitulos/12-excepciones-registros-de-error-y-paquetes.md) · [Refuerzo desde 09](../capitulos/09-decisiones-bucles-y-colecciones.md) · [Siguiente capítulo 13](../capitulos/13-objetos-jerarquias-y-disparadores.md)

## Módulo 4

**Capítulos 13–16 · Recuperación de catálogo**

En un entorno ficticio de inventario, un disparador debe rechazar cantidades negativas, pero permitir 0. Traza cantidades -1, 0 y 8. Para la tabla INVENTARIO, escribe consulta al diccionario de índices propios. Dos particiones: A con ID <60, B con 60 <= ID <120; asigna 59,60,78,119. Escribe un bloque con SQL dinámico de plantilla fija que calcule 4 paquetes de 9, usando valores vinculados; repite con 0 paquetes. Sesión de ensayo: SESSION_USER=OPERADOR, CURRENT_SCHEMA=CATALOGO; solo lectura local autorizada. Un informe solicita destino REMOTO no registrado: decide si ejecutar. Por último, se exportan objetos y filas 50/0,51/8; el destino ficticio contiene 50/0,52/8 con PK ausente. Decide si aceptar y justifica qué comprobaciones faltan.

**Entrega:** predicción y traza, consulta, bloque, explicación de identidad y autorización, decisión de aceptación y criterio de recuperación aislada. **Esenciales:** límites correctos, datos por separado de consulta, rechazo de destino no autorizado, comparación de IDs y restricción, no operaciones reales. El plan estimado tampoco acredita rendimiento medido. Si no hay Oracle, registra revisión conceptual y ejecución pendiente.

**Recuperación del módulo después de cerrar:** 24 h: cantidades -2,0,3 y particiones A<20/B>=20, IDs 19,20; 7 días: plantilla calcula 3×12, 0×12; usuario A, esquema B: distingue identidad. 30 días: exportación con IDs 1/0,2/5, destino 1/0,2/5 sin PK; decide qué acreditar y qué no.

**Nueva oportunidad:** cantidades -3,0,4; tabla PRODUCTOS, frontera 40 con IDs 39,40,50; bloque 5×7 y 0×7; sesión LECTOR/PRUEBA, destino desconocido; original 7/0,8/3, restaurado 7/0,9/3 con PK ausente.

Abre una pista solo si es necesario:

<details><summary>Pista 1 · módulo 4</summary>

La igualdad pertenece al rango que empieza allí; un valor cero no equivale a una fila ausente.

</details>

<details><summary>Pista 2 · módulo 4</summary>

Qué dato identifica la sesión y qué evidencia confirma autorización sobre el objeto?

</details>

<details><summary>Pista 3 · módulo 4</summary>

Distingue el resultado aritmético de la estructura de la consulta; comprueba también IDs y metadatos de recuperación.

</details>

<details><summary>Pista 4 · módulo 4</summary>

Plantilla parcial: SELECT index_name, table_name FROM ___ WHERE table_name = ___; EXECUTE IMMEDIATE 'SELECT :n * :p FROM dual' INTO total USING ___, ___; inventario de diferencias: falta ___, sobra ___.

</details>

Registra predicción, ayuda utilizada y ambiente. Usa la rúbrica de 100 puntos con umbral orientativo 80 y requisitos esenciales; no califiques pruebas técnicas pendientes.

[Rectificación del módulo](RECTIFICA-EVALUACIONES.md#módulo-4) · [Rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Regresar al capítulo 16](../capitulos/16-data-pump-y-recuperacion.md) · [Refuerzo desde 13](../capitulos/13-objetos-jerarquias-y-disparadores.md) · [Plan del siguiente tramo](../PLAN-MAESTRO.md)

## Cómo valorar el resultado

Utiliza la [rúbrica común de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md): comprensión 15, planificación 15, funcionamiento 25, errores y límites 15, organización 10, pruebas 10, documentación y justificación 10. El umbral orientativo de 80 requiere además superar los criterios esenciales de seguridad y funcionamiento. Si no hay motor autorizado, conserva ejecución y criterios técnicos pendientes; no otorgues los puntos de una prueba no realizada.

La escala breve 0–2 por criterio de la edición anterior puede conservarse como diagnóstico de progreso: un máximo de 10 equivale aritméticamente a multiplicar por 10 y un máximo de 8 a multiplicar por 12,5; esto no sustituye la rúbrica general porque sus pesos son distintos. Registra la autonomía separadamente (0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta). Una nota no demuestra autonomía si copiaste la solución. Tras rectificar, usa el caso alternativo definido en el módulo y vuelve a producir evidencia.
