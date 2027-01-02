# 19 · Práctica avanzada: recuperación y permisos

[← Capítulo 18](18-practica-intermedia-reglas-y-plsql.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Ruta completada editorialmente**

## Antes de empezar: recupera y anticipa

El archivo de una pequeña cooperativa debe quedar disponible después de recuperar una copia, sin que un lector pueda cambiarlo. Reúne lo aprendido en [tablas y restricciones](04-tablas-claves-restricciones-y-secuencias.md), [permisos](15-contexto-sql-dinamico-enlaces-y-permisos.md) y [Data Pump](16-data-pump-y-recuperacion.md). El reto es emitir un dictamen que se pueda comprobar, no ejecutar una restauración de producción.

## Las piezas antes de actuar

- Una exportación lógica contiene filas y metadatos de los objetos seleccionados; un archivo de exportación no prueba que se pueda importar. El corte es el instante al que pertenecen los datos. Una recuperación física completa requiere otros mecanismos; Data Pump no los sustituye.
- Para comparar filas, usa su clave primaria (ID), cada valor y el tipo. `NULL` representa ausencia; un cero numérico es un valor presente. Igual cantidad o suma de filas no garantiza igualdad.
- Un privilegio de objeto permite una acción concreta sobre una tabla. `SELECT` permite consultar; `UPDATE` permite modificar. `GRANT` concede privilegios y `REVOKE` los retira; no ejecutarás estas instrucciones. Un rol agrupa permisos. No supongas otros roles: las fichas ficticias aclaran si existen.
- El registro de importación permite investigar errores. Un índice comprobado no demuestra que exista una restricción de unicidad; hay que cotejar ambos y probar que no se acepten IDs duplicados en un ensayo autorizado separado.

## Observa, predice y comprueba

A las 08:00, el origen tiene ID/importe 1/0, 2/NULL, 3/5. Destino A tiene 1/0,2/0,3/5; B tiene 1/0,2/NULL,3/5. B declara índice presente pero no hay evidencia de clave primaria. El lector puede consultar y no modificar B. Predice qué comprobarías antes de dar por recuperado el archivo.

<details><summary>Resultado esperado y explicación</summary>

A pierde el significado de la ausencia. B conserva las filas y el permiso de lectura observado, pero la llave no se ha comprobado: falta revisar la definición y la prueba controlada de ID repetido. La misma cantidad de filas y suma no detectan el defecto de A. Si la clave estuviera comprobada y el registro de importación no tuviera errores pendientes, B superaría esos controles; no extenderíamos ese resultado a una recuperación física completa.

</details>


<details><summary>Mapa visual después de tu predicción</summary>

![Compara registros → Examina permisos → Decide si recuperó](../assets/19-recorrido.svg)

</details>

## Tres retos independientes


Registra predicción, razonamiento y resultados; trabaja con fichas de ensayo en papel o en tu laboratorio aislado ya autorizado, nunca en servidores reales.

### Fácil

Origen al corte 10:00: 11/2,12/NULL,13/0,14/4. Ensayo A: 11/2,12/NULL,13/0,15/4. B: 11/2,12/0,13/0,14/4. C: todas las filas iguales al origen. Tipos de la columna: NUMBER en los cuatro casos. Clasifica las diferencias por ID y por valor, señala qué candidato supera el control de filas, sin inferir otros controles. **Aceptación:** identifica sustitución y ausencia aunque haya conteo y suma iguales.

### Intermedia

En una base ficticia con tablas `catalogo` y `costos`, la política es que lector consulte catalogo solamente, y operador consulte y actualice catalogo solamente. No tienen privilegios adicionales. Registro observado: lector SELECT catalogo permitido, UPDATE catalogo denegado, SELECT costos permitido; operador SELECT catalogo permitido, UPDATE catalogo denegado, SELECT costos denegado. Construye tabla de política/observación para seis acciones, identifica desviaciones y diseña pruebas posteriores a una rectificación autorizada. **Aceptación:** distingue exceso de permiso de permiso faltante; no lo corrijas dando rol administrativo.

### Difícil

Una exportación lógica de la tabla de inventario a las 09:00 incluye ID 30/4,31/0,32/NULL. A las 09:40 se añadió ID 33/6 y el servicio falló a las 10:00. Candidato X registra importación finalizada y las tres filas al corte; su índice está documentado, clave primaria no comprobada, y la sesión lectora puede actualizar. Candidato Y conserva filas y ambas definiciones, pero el registro presenta un error sin investigar. Diseña un procedimiento de aceptación independiente: alcance temporal, inventario, metadatos, log, lectura y prueba negativa. Decide si alguno puede declararse restaurado integralmente y qué controles faltan. **Aceptación:** no equipara disponibilidad o número de filas con recuperación; no atribuye los datos posteriores a la copia ni autoriza escritura inesperada.

[Pistas progresivas](../practicas/19-pistas.md) · [Rectifica tu solución](../practicas/19-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. No es una nota acumulativa. Entrega las decisiones, comprobaciones y límites por escrito; si quieres medir el cierre, utiliza la [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

- **24 h:** origen 7/NULL,8/0; destino 7/0,8/0: identifica la diferencia.
- **7 días:** catálogo SELECT permitido a lector; costos SELECT permitido al mismo lector contra política. ¿Qué se debe rectificar y probar?
- **30 días:** exportación de 08:00 con 2/6; alta 3/1 a las 09:00; importación de 2/6 con clave no comprobada. ¿Qué afirmaciones puedes documentar?

Consulta las [claves de recuperación](../practicas/19-rectifica-tu-solucion.md#recuperación-después-del-intervalo) después del intervalo. Repite sin consultar la solución y registra qué cambió.

**Validación documental y contraprueba de diseño:** entorno específico pendiente; no se ejecutó el motor ni Framework 4.8. [Detalles](../practicas/19-rectifica-tu-solucion.md#contraprueba-de-diseño).

[Oracle Data Pump](https://docs.oracle.com/en/database/oracle/oracle-database/26/sutil/oracle-data-pump-overview.html) · [GRANT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/GRANT.html)

[← Capítulo 18](18-practica-intermedia-reglas-y-plsql.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Ruta completada editorialmente**
