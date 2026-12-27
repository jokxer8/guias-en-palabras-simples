# 15 · Práctica avanzada: recuperar el catálogo y verificarlo

[Inicio](../README.md) · [← Anterior](14-practica-intermedia-demanda-por-horario-y-mantenimiento.md) · [Índice](README.md) · [Fin del recorrido](../PLAN-MAESTRO.md)

Imagina que conservas una copia del catálogo de estaciones, pero no sabes si puede reconstruirse. Terminar la guía significa aprender a demostrarlo, no solo tener un archivo. La recuperación se hará exclusivamente entre dos bases nuevas de laboratorio, con datos ficticios y una copia creada por ti.

## Recupera y prepara

Recuerda catálogo, respaldo y controles separados. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. pg_restore --list muestra objetos, --exit-on-error detiene ante error; --no-owner y --no-privileges omiten propietarios y concesiones de origen.

**Predice antes de ejecutar:** El mismo total basta si se cambió un nombre de estación? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

Necesitas psql, pg_dump, pg_restore y createdb de una versión compatible con el servidor, acceso local de laboratorio autorizado para crear bases y una carpeta de práctica vacía. Si no tienes esos permisos, documenta el procedimiento y detente. Los comandos de creación y copia se ejecutan en la terminal, no dentro de psql. `createdb` crea una base nueva; no restaures sobre otra ya existente. `psql -d nombre` conecta a esa base (`-d` especifica el destino). `SELECT current_database()` devuelve el nombre activo; paréntesis vacíos indican una función sin argumentos. `CREATE TABLE` crea una tabla persistente en la base de práctica, `PRIMARY KEY` impide repetir el identificador. `text` e `integer` guardan texto y enteros. Comas separan columnas y valores; comillas simples delimitan texto; punto y coma termina instrucciones. `ORDER BY` ordena, `COUNT(*)` cuenta filas y `SUM` suma cantidades. `\q` sale de psql. `pg_dump -Fc` crea un archivo personalizado, `-f` nombra el archivo. `pg_restore --list` inspecciona el índice del archivo, no restaura. `--exit-on-error` detiene la restauración ante el primer error; `--no-owner --no-privileges` no reproduce propiedad ni permisos del origen, por lo que la autorización se comprueba aparte. Usa exclusivamente archivos creados por ti; restaurar copias ajenas puede ejecutar código.

## ¿Por qué?

La presencia de un respaldo no demuestra que los datos se puedan recuperar.

## ¿Para qué?

Para recuperar en un destino nuevo y comparar identificadores, valores, filas y totales sin destruir el origen.

## ¿Cómo?

![Origen ficticio → Copia propia → Destino nuevo](../assets/15-practica-avanzada-recupera-el-catalogo-y-verificalo.svg)

En la terminal crea dos bases con nombres libres exclusivamente del laboratorio. Si alguna existe, detente y elige otro par; sustituye todos los nombres de forma coherente. Conéctate al origen y comprueba el nombre antes de ejecutar SQL.

```bash
# Terminal
createdb bicicletas_cierre_origen
createdb bicicletas_cierre_destino
psql -d bicicletas_cierre_origen
```

En psql comprueba primero el nombre. Solo si es el origen previsto, continúa:
```sql
SELECT current_database();
CREATE TABLE estaciones (id integer PRIMARY KEY, nombre text, bicicletas integer);
INSERT INTO estaciones VALUES (1,'Plaza',4), (2,'Río',2), (3,'Norte',0);
SELECT id, nombre, bicicletas FROM estaciones ORDER BY id;
SELECT COUNT(*), SUM(bicicletas) FROM estaciones;
```
Sal con `\q`. Guarda las dos salidas. En la terminal, estando en una carpeta nueva y vacía:
```bash
pg_dump -Fc -f estaciones_cierre.dump bicicletas_cierre_origen
pg_restore --list estaciones_cierre.dump
pg_restore --exit-on-error --no-owner --no-privileges -d bicicletas_cierre_destino estaciones_cierre.dump
psql -d bicicletas_cierre_destino
```
Si hay cualquier error, no repitas sobre un destino parcialmente restaurado: reserva otro destino nuevo y conserva la evidencia. En psql, confirma que el nombre corresponde al destino y ejecuta:
```sql
SELECT current_database();
SELECT id, nombre, bicicletas FROM estaciones ORDER BY id;
SELECT COUNT(*), SUM(bicicletas) FROM estaciones;
```


Ambos listados deben contener exactamente las tres filas ordenadas, con sus mismos identificadores, nombres y cantidades: 3 filas, 6 bicicletas. Los nombres de base sí deben ser distintos. Un total igual por sí solo no prueba identidad de filas. Si el archivo no se abre, el destino tiene otra tabla o la comparación difiere, la restauración no está confirmada. Conserva la copia y el registro de errores; no uses opciones de limpieza o sustitución.

## ¿Cuándo usarlo?

Cuando quieres ensayar recuperación sin poner en riesgo una base en funcionamiento. Esto demuestra solo la recuperación ensayada del catálogo ficticio, no roles, otros servicios ni disponibilidad.

## Ensayo guiado

Repite con otro par de bases nuevas, estaciones Museo 1, Parque 0, Puerto 5 y Jardín 3, identificadores 11 a 14. Verifica catálogo y total, y genera un segundo listado de estaciones con más de una bicicleta en ambas bases. Explica qué permisos no se copiaron y qué prueba adicional necesitarías para acreditar un rol de lectura. No borres bases ni cambies permisos reales.

### Investiga y modifica

Compara fila por fila y no solo el total; explica un fallo simulado. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Dos bases de laboratorio nuevas; estaciones 1 Plaza 2, 2 Parque 3, 3 Río 0.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Respalda el origen a archivo nuevo y registra el inventario si hay entorno. |
| Intermedia | Restaura a destino vacío y comprueba contexto, filas, conteo y suma. |
| Difícil | Diseña evidencia de restauración y describe qué falta validar respecto a permisos y otros objetos; no conectes producción. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Origen nuevo estaciones 1 Monte/4,2 Valle/0,3 Río/1: inventario previo.
- **7 días:** Restaura copia a destino vacío y compara tres filas y total cinco.
- **30 días:** Simula copia donde falta Valle pero suma permanece 5; diseña comparación que detecte ausencia, y deja permisos no probados.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/15-pistas.md) · [Rectifica tu solución](../practicas/15-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental; ejecución en el motor y verificación del entorno pendientes. Los resultados descritos son esperados, no medidos.

[pg_dump](https://www.postgresql.org/docs/18/app-pgdump.html) · [pg_restore](https://www.postgresql.org/docs/18/app-pgrestore.html) · [createdb](https://www.postgresql.org/docs/18/app-createdb.html).

[← Anterior](14-practica-intermedia-demanda-por-horario-y-mantenimiento.md) · [Índice](README.md) · [Fin del recorrido](../PLAN-MAESTRO.md)

## Comprueba el módulo 3 antes de seguir

Ya exploraste Permiso por columna; pg_dump y pg_restore; Continuidad, recuperación y remoto; WHERE y agregación; Ventanas de tiempo semiabiertas; Recuperación comprobada. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 10–15](../EVALUACIONES-POR-MODULOS.md#módulo-3) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](10-limita-un-rol-a-los-datos-que-necesita.md) · [Continuidad del Plan Maestro](../PLAN-MAESTRO.md)
