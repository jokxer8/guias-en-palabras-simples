# 04 · Tablas, claves, restricciones y secuencias

[← Capítulo 03](03-fechas-texto-y-null.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Necesitas cliente SQL y una sesión autorizada de Oracle Database de prueba. Usa un esquema desechable y verifica conexión antes de escribir. Para DML desactiva autocommit; no experimentes en producción.

Sin consultar el capítulo anterior: Qué diferencia hay entre consulta y dato persistente? Qué identifica una fila? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** CREATE TABLE define estructura; PRIMARY KEY exige identidad única no nula; CHECK limita valores, NOT NULL exige dato; sequence.NEXTVAL obtiene siguiente valor no necesariamente consecutivo; COMMIT confirma.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Ya puedes consultar valores. Ahora una sala de lectura debe guardar varias reservas, identificar cada una de forma única y garantizar que el número de asistentes sea positivo. Oracle ofrece tablas para organizar filas, restricciones para rechazar datos incorrectos y secuencias para producir números.

## ¿Por qué?

Si la base acepta identificadores repetidos o cantidades negativas, los informes pueden dar resultados incoherentes aun cuando el programa que los consulta esté bien escrito.

## ¿Para qué?

Crear una tabla desechable con reglas de integridad, insertar un registro con identificador generado y comprobar qué datos quedaron registrados.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Una secuencia genera un identificador, la tabla verifica sus reglas y la consulta comprueba la fila.](../assets/04-recorrido.svg)

</details>

### Antes de crear nada

Este capítulo escribe objetos. Usa únicamente un esquema de laboratorio vacío y autorizado donde tengas permiso de crear tablas y secuencias. Si usas FreeSQL, requiere un esquema propio que permita escribir; si solo dispones de acceso para consultas, estudia el código sin ejecutarlo. Usa objetos nuevos y no borres objetos de otras prácticas. En Oracle, las instrucciones DDL como CREATE pueden confirmar transacciones implícitamente: no pruebes DDL en una sesión con trabajo ajeno pendiente.

### Entiende cada pieza

- Una tabla organiza filas (registros) y columnas (atributos). `CREATE TABLE nombre (...)` crea la tabla y define columnas y reglas dentro de paréntesis, separadas por comas. Cada columna tiene nombre y tipo. Los nombres con guion bajo son identificadores, no operaciones.
- `NUMBER` es numérico, y `VARCHAR2(40)` guarda texto de hasta 40 unidades según la semántica de longitud; en el ejemplo usamos texto corto. `DATE` conserva valores de fecha.
- Una restricción `PRIMARY KEY` identifica de forma única cada fila y no admite NULL. `NOT NULL` exige un valor. `CHECK (asistentes > 0)` exige una condición; `>` significa estrictamente mayor que. CHECK por sí solo puede aceptar un valor desconocido, por eso se combina con NOT NULL.
- `CREATE SEQUENCE nombre START WITH 1 INCREMENT BY 1` crea un generador numérico que empieza en 1 y aumenta de uno en uno. El punto de `reservas_seq_lab.NEXTVAL` separa el nombre de la secuencia de la propiedad que pide el siguiente valor. No garantiza numeración sin huecos (por ejemplo, un número consumido puede no llegar a convertirse en una fila). La secuencia no sustituye la clave primaria.
- `INSERT INTO tabla (columnas) VALUES (valores)` indica dónde se escribe y qué valores corresponden en ese mismo orden. Los textos se escriben con comillas simples y DATE con la forma vista en el capítulo anterior. `SELECT` comprueba columnas; WHERE filtra, `=` compara igualdad. No confundas el nombre de la columna con su valor. El punto y coma termina una sentencia.
- La vista `user_objects` describe los objetos de tu esquema; `object_name` y `object_type` son las columnas de nombre y tipo. `OR` significa que basta cumplir una de las condiciones de búsqueda. Oracle guarda en mayúsculas los identificadores no entrecomillados de este ejemplo. El signo menos delante de un número, como `-1`, indica una cantidad negativa.
- `COMMIT` confirma las escrituras pendientes en la sesión; `ROLLBACK` revierte las escrituras todavía no confirmadas, no elimina las tablas creadas. En nuestro ejemplo deja el primer registro confirmado antes de probar entradas inválidas.

### Paso 1: comprueba que los nombres son nuevos

```sql
SELECT object_name, object_type
FROM user_objects
WHERE object_name = 'RESERVAS_LAB'
   OR object_name = 'RESERVAS_SEQ_LAB';
```

Espera cero filas; si aparece algún objeto, no ejecutes CREATE con estos nombres: utiliza otros nuevos y cambia todas las referencias de la práctica.

### Paso 2: crea los objetos y guarda una reserva

```sql
CREATE TABLE reservas_lab (
    id NUMBER PRIMARY KEY,
    actividad VARCHAR2(40) NOT NULL,
    dia DATE NOT NULL,
    asistentes NUMBER NOT NULL CHECK (asistentes > 0)
);
CREATE SEQUENCE reservas_seq_lab START WITH 1 INCREMENT BY 1;
INSERT INTO reservas_lab (id, actividad, dia, asistentes)
VALUES (reservas_seq_lab.NEXTVAL, 'Lectura', DATE '2027-01-06', 3);
COMMIT;
SELECT id, actividad, asistentes
FROM reservas_lab;
```

<details>
<summary>Abre después de registrar tu predicción</summary>

Ejecuta cada sentencia por separado. En una colección de objetos nuevos y sin otros usos de la secuencia, se espera una fila con identificador 1, actividad Lectura y asistentes 3. Si CREATE informa que el nombre ya existe, detente: no lo borres.

</details>

### Paso 3: prueba una regla

```sql
INSERT INTO reservas_lab (id, actividad, dia, asistentes)
VALUES (reservas_seq_lab.NEXTVAL, 'Pintura', DATE '2027-01-08', -1);
```

Espera que Oracle rechace la fila por CHECK; no debe aparecer Pintura. Comprueba en la tabla:

```sql
ROLLBACK;
SELECT id, actividad, asistentes
FROM reservas_lab;
```

Lectura con tres asistentes sigue confirmada; nadie borró una fila válida. La secuencia pudo consumir el número 2 aunque el intento no entró en la tabla. No confundas una secuencia consecutiva de solicitudes con una lista consecutiva de filas guardadas. No ejecutes las prácticas en producción.

## ¿Cuándo usarlo?

Al definir formularios, catálogos o registros con reglas que deben cumplirse incluso fuera del programa que usa la base.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | En esquema desechable crea tabla visitas_lab(id PRIMARY KEY, actividad NOT NULL, cantidad no negativa); inserta (1, Lectura, 0). | Tabla desechable contiene una fila válida con identidades y restricción verificables. |
| Intermedio | Usa secuencia nueva para dos reservas ficticias Museo/4 y Danza/2, confirma y verifica IDs distintos. | Dos reservas confirmadas tienen IDs distintos; no exige continuidad de secuencia. |
| Difícil | Usa copia desechable con dos válidas (1, Arte, 0), (2, Lectura, 4). Intenta 1/Otra/2 (ID duplicado), 3/NULL/1, 4/Teatro/−1, por separado; registra regla y confirma que las válidas siguen. | Identifica motivo de cada rechazo y confirma que las filas válidas siguen intactas. |

[Pistas progresivas](../practicas/04-pistas.md) · [Rectifica tus resultados](../practicas/04-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. CREATE TABLE define estructura. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

En reservas_lab tal como quedó, inserta una nueva reserva de "Debate" para el 9 de enero de 2027 con cuatro asistentes usando la secuencia. Comprueba la nueva fila y confirma. Después intenta insertar una fila con identificador 1, actividad válida y un asistente. Predice cuál regla la rechaza. Revierte esa operación no confirmada y demuestra que quedaron dos filas válidas, sin exigir que el segundo identificador sea exactamente 2.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales; ejecución en Oracle pendiente. Resultados esperados.

[CREATE TABLE](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/CREATE-TABLE.html) · [Restricciones](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/constraint.html) · [CREATE SEQUENCE](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/CREATE-SEQUENCE.html)

[← Capítulo 03](03-fechas-texto-y-null.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Diseña visitas(id,cantidad >=0,actividad obligatoria); inserta 1/0/Museo en esquema desechable.
- **7 días:** Dos filas con secuencia; compara IDs distintos, sin exigir consecutivos.
- **30 días:** Prueba duplicado ID, cantidad -1 y actividad NULL por separado; verifica dos filas válidas sin DDL en prueba DML.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

## Comprueba el módulo 1 antes de seguir

Ya exploraste Instancia, servicio, esquema y usuario; DUAL, cálculo, CAST y alias; DATE, concatenación y NVL; PK, NOT NULL, CHECK y secuencia. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 01–04](../evaluaciones/EVALUACIONES.md#módulo-1) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](01-instancia-servicio-esquema-y-conexion.md) · [Continuar después: capítulo 05](05-combinaciones-paginacion-y-cte.md)
