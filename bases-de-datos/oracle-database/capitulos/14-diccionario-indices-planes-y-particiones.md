# 14 · Diccionario, índices, planes y particiones

[← Capítulo 13](13-objetos-jerarquias-y-disparadores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Contexto, SQL dinámico parametrizado, enlaces y permisos

## Antes de empezar: recupera y anticipa

Un inventario empieza a crecer. Alguien propone crear un índice sin medir y otra persona quiere dividir la tabla. Recupera [consultas](05-combinaciones-paginacion-y-cte.md) y [objetos de esquema](13-objetos-jerarquias-y-disparadores.md). Veremos qué información consultar antes de decidir; no se modificará la estructura de una base real.

## Las piezas antes de escribir código

- El diccionario de datos describe estructuras: las vistas USER_TABLES y USER_INDEXES muestran tablas e índices del esquema propio; ALL_TABLES muestra las tablas accesibles al usuario; DBA_TABLES exige privilegios adecuados y no es necesaria para la práctica. Metadatos son datos sobre las estructuras, no filas del inventario.
- Un índice es una estructura de acceso que puede evitar examinar todas las filas. Ocupa espacio y mantenerlo durante escrituras cuesta trabajo. No garantiza que el optimizador lo elija ni modifica el resultado lógico de una consulta.
- El plan de ejecución describe cómo se espera ejecutar una consulta. EXPLAIN PLAN FOR permite obtener una estimación; DBMS_XPLAN.DISPLAY muestra el plan guardado. No acredita latencia medida ni uso real. Un plan de un cursor ejecutado y estadísticas disponibles pueden aportar evidencia distinta; no hay permisos ni ejecución en esta práctica.
- Una partición divide los datos de una tabla según una regla (por ejemplo, rangos); sigue siendo una tabla lógica. En partición por rango el límite superior VALUES LESS THAN excluye la igualdad. El optimizador puede omitir particiones ajenas al filtro si procede; no garantiza mejora ni sustituye una copia. No confundir con índice o privilegio.

## Observa, predice y comprueba

En una tabla ficticia de solicitudes, la distribución por rango de ID es A: ID menor que 100, B: ID menor que 200 y desde 100. Para consultar índices del propio esquema (los nombres de objetos sin comillas se normalizan habitualmente a mayúsculas):

```sql
SELECT index_name, table_name
FROM user_indexes
WHERE table_name = 'SOLICITUDES';
```

SELECT elige columnas, FROM indica la vista y WHERE limita las filas. No inventes resultados del diccionario. En papel, coloca IDs 60,99,100,150 en A o B. Si una consulta filtra ID=100, predice qué rango es pertinente. Una persona afirma que un plan estimado con índice demuestra 1 ms; decide si es evidencia suficiente.

<details><summary>Resultado esperado y explicación</summary>

A:60,99. B:100,150. El ID 100 corresponde a B; un filtro compatible puede permitir omitir A. La consulta de metadatos indica qué índices existen, no sus tiempos ni cuál usó el motor. El plan estimado no demuestra 1 ms.

</details>

Si la regla de rango usa menor o igual que 100, ubica 100 en A, contradiciendo el límite superior exclusivo. Restáurala y reintenta con 100 y 101. Si alguien propone un índice duplicado, pide medir un caso equivalente con el entorno autorizado antes de cambiar estructuras.

<details><summary>Mapa visual después de tu predicción</summary>

![Diccionario; Plan e índice; Partición](../assets/14-recorrido.svg)

</details>

## Tres retos independientes

Trabaja con datos ficticios de cada caso, sin utilizar instalaciones de producción. Entrega predicción, decisiones, traza y evidencia si cuentas con un entorno desechable autorizado. No confundas la traza con ejecución real.

### Fácil

Necesitas saber qué índices tiene una tabla propia INVENTARIO. Elige una vista y escribe la consulta de dos columnas del ejemplo adaptada. Aceptación: filtra el nombre correcto sin pedir privilegios DBA.

### Intermedia

Rango A: ID <50; B: 50 <= ID <100. Coloca 0,49,50,99 y señala el rango pertinente para ID=50. Aceptación: trata ambas fronteras, no afirma velocidad.

### Difícil

Una consulta devuelve IDs 21 y22 sin índice; con un índice reporta IDs 21 y23; EXPLAIN muestra acceso de índice, sin tiempos medidos. Decide si la comparación es válida y qué exigir antes de optimizar. Aceptación: rechaza conteo igual con identidades distintas y separa plan estimado de medición.

[Pistas progresivas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Registra el entorno y qué queda pendiente; no confundas nota con independencia.

- **24 h:** Consulta de índices propios: vista?
- **7 días:** Rangos A<20, B desde 20: ubica 19 y20.
- **30 días:** Mismo número de filas, IDs distintos: acepta optimización?

Consulta las claves de recuperación en la rectificación solo después del intento.

**Validación documental:** fuentes oficiales cotejadas; motor y ejecución real pendientes. [Contraprueba de diseño](../practicas/14-rectifica-tu-solucion.md#contraprueba-de-diseño).

[Diccionario](https://docs.oracle.com/en/database/oracle/oracle-database/26/cncpt/data-dictionary-and-dynamic-performance-views.html) · [Planes](https://docs.oracle.com/en/database/oracle/oracle-database/26/tgsql/generating-and-displaying-execution-plans.html) · [Particiones](https://docs.oracle.com/en/database/oracle/oracle-database/26/vldbg/partition-intro.html)

[← Capítulo 13](13-objetos-jerarquias-y-disparadores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 15 · Contexto, SQL dinámico parametrizado, enlaces y permisos
