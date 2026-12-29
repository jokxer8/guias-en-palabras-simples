# 11 · Cursores y procesamiento por lotes

[← Capítulo 10](10-procedimientos-y-funciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-excepciones-registros-de-error-y-paquetes.md)

## Antes de empezar: recupera y anticipa

Una cooperativa quiere numerar las entregas de una ruta y preparar una actualización conjunta sin confundir un registro con toda la tabla. Aprenderás a recorrer filas y distinguir una operación por fila de un conjunto. Recupera [consultas y orden](05-combinaciones-paginacion-y-cte.md), [bloques PL/SQL](08-bloques-plsql-y-variables.md) y [colecciones y bucles](09-decisiones-bucles-y-colecciones.md). Usa únicamente esquema desechable autorizado, o traza conceptual; activa salida DBMS_OUTPUT según capítulo 08. No necesitas objetos de producción.

## Las piezas antes de escribir código

- Un cursor es el contexto de una consulta y su resultado. `FOR fila IN (SELECT ... ORDER BY ...) LOOP` abre, obtiene una fila por vuelta y cierra automáticamente el cursor al terminar. `fila.id` accede a una columna del registro; el punto separa registro y campo. Si consulta vacía, no hay vueltas.
- Una consulta con ORDER BY fija el orden; si no hay un orden explícito, no presumas orden de salida. `WHERE` selecciona; `UNION ALL` combina filas sin eliminar coincidencias. DUAL permite fabricar datos pequeños sin crear tablas. El alias id da nombre a columna; `AS` asigna etiqueta, no altera datos.
- `BULK COLLECT INTO` carga varias filas en una colección PL/SQL; `TYPE ... IS TABLE OF NUMBER` declara tipo colección anidada y `ids tipo_ids;` una variable. `ids.COUNT` indica número de elementos; 0 en resultado vacío. `ids(i)` accede por índice; `1..ids.COUNT` es intervalo de índices. Guarda condición COUNT > 0 antes de operar.
- `FORALL i IN 1..ids.COUNT UPDATE ...` envía operaciones DML de colección en bloque. No es bucle genérico de impresión; el índice se usa en el DML. Para una actualización uniforme un único UPDATE con WHERE puede ser más sencillo. En volúmenes grandes no cargues todo sin límite: FETCH BULK COLLECT LIMIT es profundización; aquí solo tres filas.
- Una transacción sigue precisando confirmación o reversión. FORALL no implica COMMIT. Antes de practicar una operación de escritura comprueba autocommit y destino; este capítulo usa solo consultas y un diseño de lote, sin escritura.

## Observa, predice y comprueba

La lista de cajas tiene ID 3 con 2 unidades, 1 con 4 y 2 con 0. Predice qué identificadores aparecen si solo quieres cajas con al menos una unidad.
```sql
BEGIN
    FOR fila IN (
        SELECT id FROM (
            SELECT 3 AS id, 2 AS unidades FROM dual
            UNION ALL SELECT 1, 4 FROM dual
            UNION ALL SELECT 2, 0 FROM dual
        ) WHERE unidades >= 1 ORDER BY id
    ) LOOP
        DBMS_OUTPUT.PUT_LINE(fila.id);
    END LOOP;
END;
/
```
Ahora predice la cantidad en la colección:
```sql
DECLARE
    TYPE tipo_ids IS TABLE OF NUMBER;
    ids tipo_ids;
BEGIN
    SELECT id BULK COLLECT INTO ids FROM (
        SELECT 3 AS id FROM dual
        UNION ALL SELECT 1 FROM dual
        UNION ALL SELECT 2 FROM dual
    ) WHERE id >= 2 ORDER BY id;
    DBMS_OUTPUT.PUT_LINE(ids.COUNT);
    IF ids.COUNT > 0 THEN
        FOR i IN 1..ids.COUNT LOOP
            DBMS_OUTPUT.PUT_LINE(ids(i));
        END LOOP;
    END IF;
END;
/
```
<details><summary>Contrasta el resultado</summary>

Primera salida 1,3. Segunda 2 (cantidad),2,3 (IDs). Si cambias WHERE a id > 9, solo sale 0. Si una actualización de cada caja tuviera distintos valores precalculados, FORALL podría evitar viajes por fila entre motores PL/SQL y SQL; no ejecutaremos DML.

</details>

Una consulta vacía no necesita imprimir IDs inventados. Si sale una fila adicional, inspecciona WHERE antes del bucle; si salen los mismos IDs en otro orden, añade ORDER BY donde se seleccionan. Si necesitas un total, una consulta SUM puede ser suficiente sin cursor. Cuando solo deben cambiarse IDs concretos con distintos valores, planea un lote y comprueba todos los estados antes/después, sin confundir FORALL con confirmación.

<details><summary>Mapa visual después de tu predicción</summary>

![Selecciona filas → Recorre o agrupa → Verifica estado](../assets/11-recorrido.svg)

</details>

## Tres retos independientes

Usa únicamente los datos de cada caso. Registra primero tu predicción y su motivo. Entrega tus instrucciones o traza, resultado observado si hay entorno y justificación. No reutilices datos de otro reto.

### Fácil

Cajas 8/0, 6/3, 7/1. Escribe cursor que muestre IDs con unidades >=1 ordenados. Aceptación: excluye cero e incluye frontera e interior.

### Intermedia

Lista de IDs 9,4,5,2. Carga colección de IDs >=4 ordenados con BULK COLLECT. Entrega cantidad e IDs y repite condición >15. Aceptación: distingue cero filas de una fila con valor cero.

### Difícil

Diseña sin ejecutar un lote para cambiar unidades 10/3 a 10/8 y 12/2 a 12/9, sin cambiar 11/5. Compara una actualización uniforme de todos los registros con un FORALL parametrizado por IDs y valores; entrega tabla antes/después, qué verificar y si lote confirma automáticamente. Aceptación: conserva 11 y explica necesidad de controlar transacción.

[Pistas progresivas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 aún no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Esta escala no es una nota sobre 100; si no tienes motor, registra ejecución pendiente.

- **24 h:** IDs 1/0,2/1,3/4; filtra >=1.
- **7 días:** Carga IDs 4,8,12 con filtro >8 y luego >20; predice COUNT y contenido.
- **30 días:** Tres filas 1/4,2/5,3/8; decide si un UPDATE uniforme a 6 sirve para cambiar solo 1 y3 a 6.

Consulta las claves de recuperación en la rectificación solo después de tu intento.

La evaluación acumulativa 09–12 se aborda al terminar el capítulo 12; el repaso individual empieza ahora.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/11-rectifica-tu-solucion.md#contraprueba-de-diseño) describe el alcance. El aprendizaje con estudiantes aún no se ha medido.

[Cursor FOR LOOP](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/cursor-FOR-LOOP-statement.html) · [Bulk SQL y binding](https://docs.oracle.com/en/database/oracle/oracle-database/19/lnpls/bulk-sql-and-bulk-binding.html)

[← Capítulo 10](10-procedimientos-y-funciones.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](12-excepciones-registros-de-error-y-paquetes.md)
