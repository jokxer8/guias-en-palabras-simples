# 15 · Práctica avanzada: respaldo restaurado y control de acceso con datos ficticios

[Inicio](../README.md) · [← Anterior](14-practica-intermedia-reporte-de-movimientos.md) · [Índice](README.md) · [Fin del recorrido](../PLAN-MAESTRO.md)

Un taller ficticio necesita recuperar su inventario y demostrar que el usuario de consulta no modifica información. Son dos evidencias diferentes: reconstrucción de datos y límites del acceso. Vamos a comprobarlas sin actuar sobre una instancia real.

## Recupera y prepara

Recuerda respaldo, restauración y permisos mínimos. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. Una copia restaurada debe compararse valor a valor; EXECUTE AS USER simula usuario, REVERT vuelve a original; HAS_PERMS_BY_NAME consulta permiso efectivo.

**Predice antes de ejecutar:** Que un usuario pueda leer demuestra que no puede modificar? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

Usa solo una instancia desechable autorizada y SSMS. Si no tienes permiso para crear bases, respaldo, restauración y usuario ficticio, no ejecutes: registra pendiente. Crea desde el Explorador de objetos (clic derecho en Bases de datos, Nueva base de datos) una base libre `TallerCierreOrigen` y selecciona esa base en el desplegable de la ventana de consulta. `DB_NAME()` muestra la base activa. `dbo` es el esquema; el punto une esquema y tabla. `CREATE TABLE` crea una tabla persistente; `PRIMARY KEY` evita duplicados; `int` y `nvarchar(40)` representan entero y texto Unicode. El prefijo `N` en una cadena conserva Unicode; las comas separan elementos, los paréntesis agrupan y `;` cierra cada sentencia. `SELECT`, `FROM`, `ORDER BY`, `COUNT(*)`, `SUM` permiten comprobar filas y cantidades. Para ensayar permisos, `CREATE USER ... WITHOUT LOGIN` crea una identidad local a la base, sin acceso directo al servidor. `GRANT SELECT ON ... TO` concede lectura de un objeto; `EXECUTE AS USER = '...'` adopta temporalmente esa identidad dentro de la base y `REVERT` vuelve al contexto anterior. `HAS_PERMS_BY_NAME` devuelve 1 si el usuario tiene el permiso indicado, 0 si no y NULL si el objeto o argumento no se reconoce. `UPDATE ... SET ... WHERE` representa una modificación; no la ejecutaremos, pues la comprobación de permiso no modifica datos. En `OBJECT::dbo.Piezas`, `OBJECT::` indica la clase de objeto protegido; los dos puntos dobles separan clase y nombre. Los tres argumentos de HAS_PERMS_BY_NAME nombran objeto, clase y permiso.

## ¿Por qué?

Un archivo íntegro no garantiza recuperación de filas y restaurar datos no demuestra que sus permisos sean apropiados.

## ¿Para qué?

Para realizar una copia restaurada a una base distinta, comparar resultados y verificar una identidad con lectura pero sin actualización.

## ¿Cómo?

![Respaldo nuevo → Restaura y compara → Comprueba permiso](../assets/15-practica-avanzada-respaldo-restaurado-y-control-de-acceso.svg)

En la ventana de origen confirma primero DB_NAME. Si coincide con la base de laboratorio recién creada, prepara catálogo y guarda resultados.

```sql
SELECT DB_NAME();
CREATE TABLE dbo.Piezas (id int PRIMARY KEY, nombre nvarchar(40), unidades int);
INSERT INTO dbo.Piezas VALUES (1,N'cable',8),(2,N'fusible',2),(3,N'soporte',4);
SELECT id,nombre,unidades FROM dbo.Piezas ORDER BY id;
SELECT COUNT(*) AS filas,SUM(unidades) AS total FROM dbo.Piezas;
```

**Respaldo y recuperación con SSMS.** En el Explorador de objetos, sobre TallerCierreOrigen selecciona Tareas → Copia de seguridad. Elige copia completa y un archivo .bak nuevo en una ubicación de laboratorio accesible para el servicio. No selecciones sobrescribir otros conjuntos. Activa comprobación de suma de comprobación de respaldo si está disponible. Tras guardar, sobre Bases de datos elige Restaurar base de datos → Dispositivo, agrega únicamente tu .bak. El destino será `TallerCierreDestino`, un nombre que no exista. Revisa Archivos y cambia las rutas de datos y registro a archivos nuevos exclusivos del destino (la reubicación evita colisiones con el origen). No habilites sobrescribir la base existente ni termines conexiones de otras bases. Si no puedes demostrar que archivos y nombre son nuevos, cancela. Restaura y registra el mensaje final. Abre otra ventana sobre el destino, confirma DB_NAME y repite las dos consultas de comparación anteriores.

Solo después de confirmar la restauración, en el destino recién creado con una identidad administrativa de laboratorio, crea el usuario sin login y concede lectura. Ejecuta cada bloque en la misma ventana; si falla cualquier consulta bajo la identidad temporal, ejecuta REVERT antes de salir. No ejecutes otra operación mientras ese contexto siga activo.
```sql
CREATE USER lector_cierre WITHOUT LOGIN;
GRANT SELECT ON OBJECT::dbo.Piezas TO lector_cierre;
EXECUTE AS USER = 'lector_cierre';
SELECT id,nombre,unidades FROM dbo.Piezas ORDER BY id;
SELECT HAS_PERMS_BY_NAME('dbo.Piezas','OBJECT','SELECT') AS puede_leer,
       HAS_PERMS_BY_NAME('dbo.Piezas','OBJECT','UPDATE') AS puede_modificar;
REVERT;
```
La comprobación esperada es 1 para SELECT y 0 para UPDATE; NULL no es evidencia de una denegación. Si el usuario ya existe, no lo reutilices sin verificar sus permisos; reserva otra base nueva.

En origen y destino esperamos las mismas tres filas y un total de 14. El lector muestra el catálogo y sus indicadores son 1 y 0. Si aparece 1 en UPDATE, revisa permisos heredados del usuario y no declares separación confirmada. Un indicador de permisos no equivale a ejecutar una prueba de escritura rechazada; tampoco confirma autenticación externa. No pruebes escrituras reales ni uses credenciales reales.

## ¿Cuándo usarlo?

Antes de confiar en una recuperación o acreditar un control de acceso de laboratorio; conserva comprobaciones por separado.

## Ensayo guiado

Repite con otras bases nuevas y piezas diferentes: arandela 3, tuerca 5, tornillo 1, perno 6 (identificadores 11–14). Conserva archivo nuevo, verifica origen/destino fila por fila y suma; crea lector distinto únicamente en el destino, comprueba lectura y ausencia de UPDATE. Si falta entorno, prepara la tabla de evidencia y deja las pruebas sin ejecutar.

### Investiga y modifica

Separa prueba de lectura y prueba negativa de modificación usando usuario de laboratorio. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Caso de papel: origen ficticio de piezas 1 Cable 5,2 Fusible 2,3 Soporte 0. El destino comienza vacío y, si existe laboratorio autorizado, recibe únicamente esa copia.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Diseña comprobación de filas y total antes del respaldo. |
| Intermedia | Diseña recuperación a base nueva y comparación tras restaurar; registra contexto y filas ordenadas. |
| Difícil | Diseña prueba de usuario sin login con SELECT sobre Piezas y verificación de UPDATE no permitido; registra resultado y vuelve a identidad original. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Base de papel tiene A/5,B/2,C/0: inventario anterior al respaldo.
- **7 días:** Diseña restauración a nueva base y verifica 3 filas y total siete.
- **30 días:** Si falta C el total permanece siete; coteja identidad/filas. Diseña SELECT permitido y UPDATE denegado desde cuenta limitada.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental; ejecución en el motor y verificación del entorno pendientes. Los resultados descritos son esperados, no medidos.

[Restaurar una base a una ubicación nueva](https://learn.microsoft.com/en-us/sql/relational-databases/backup-restore/restore-a-database-to-a-new-location-sql-server) · [HAS_PERMS_BY_NAME](https://learn.microsoft.com/en-us/sql/t-sql/functions/has-perms-by-name-transact-sql) · [EXECUTE AS](https://learn.microsoft.com/en-us/sql/t-sql/statements/execute-as-transact-sql).

[← Anterior](14-practica-intermedia-reporte-de-movimientos.md) · [Índice](README.md) · [Fin del recorrido](../PLAN-MAESTRO.md)

## Comprueba el módulo 3 antes de seguir

Ya exploraste Transacción y distribución; BACKUP y recuperación; Vista y acceso; Filtro y total; Movimientos, neto y ausencia; Restauración y acceso comprobado. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 10–15](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](10-agrupa-cambios-con-una-transaccion.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)
