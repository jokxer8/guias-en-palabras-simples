# 13 · Práctica fácil: lista préstamos

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Llegamos a la primera práctica integradora. Una biblioteca quiere ordenar su lista de préstamos por fecha y por ID. Antes de añadir consultas más complejas, vamos a comprobar que entendemos columnas, filtros, orden y totales.

### Antes de escribir

`SELECT` indica las columnas, `FROM` la tabla, `WHERE` conserva filas, y `ORDER BY fecha,id` ordena primero por fecha y desempata por ID. Las fechas de este ejercicio se guardan como texto con formato año-mes-día para que su orden alfabético coincida con el cronológico. `COUNT(*)` cuenta filas del conjunto, y `GROUP BY` reúne filas por estado. El asterisco cuenta todas las filas; la coma separa columnas. `CREATE TABLE` y `INSERT ... VALUES` fueron enseñados en el capítulo 08. Los paréntesis agrupan los valores de cada fila.

![Elige columnas → Filtra y ordena → Comprueba conteos](../assets/13-recorrido.svg)

## Recupera y prepara

Recuerda WHERE, ORDER BY, COUNT y columnas de texto. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. La coma separa criterios de orden; COUNT(*) cuenta filas; GROUP BY agrupa estados.

**Predice antes de ejecutar:** Qué fecha manda cuando el ID es mayor pero la fecha es anterior? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Una lista estable permite detectar préstamos y revisar el mismo resultado sin depender del orden de inserción.

## ¿Para qué?

Construir una consulta, comprobar el filtro, el desempate y los totales. Es el primer repaso general, no una operación de producción.

## ¿Cómo?

Prepara otra sesión SQLite vacía y anota los IDs esperados antes de ejecutar cada bloque.

```sql
CREATE TABLE prestamos(id INTEGER, estado TEXT, fecha TEXT);
INSERT INTO prestamos VALUES (1,'abierto','2026-12-02'),(2,'cerrado','2026-12-01'),(3,'abierto','2026-12-01');
SELECT id,fecha FROM prestamos WHERE estado='abierto' ORDER BY fecha,id;
SELECT estado,COUNT(*) FROM prestamos GROUP BY estado ORDER BY estado;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

El listado abierto contiene 3 y 1, en ese orden; el resumen contiene abierto/2 y cerrado/1. Si los IDs parecen invertidos, revisa la primera columna del ORDER BY. Si el total no coincide, lee toda la tabla antes de corregir.

</details>

## ¿Cuándo usarlo?

Cuando necesitas un informe simple que otra persona pueda verificar.

## Ensayo guiado

Añade 4/abierto/2026-12-01 y 5/cerrado/2026-12-02. Sin copiar el ejemplo literalmente, construye un listado por estado y ordena por fecha e ID. ¿Qué IDs salen para abierto y cerrado? Cuenta cada grupo. Conserva la consulta y sus resultados como evidencia.

### Repaso de toda la ruta

Además del listado, resuelve estos retos breves. Si todavía no dominas alguno, vuelve al bloque indicado. Las tareas administrativas son propuestas de laboratorio, no instrucciones para tocar datos reales.

| Reto | Capítulos | Entrega esperada |
|---|---|---|
| S1 | 01–04 | Explica por qué NULL no equivale a cero; conserva solo préstamos abiertos y calcula cuántos hay. |
| S2 | 05–07 | Una tabla de lectores incluye a Ana sin préstamos. Explica cómo unir dos listas sin repetir y cómo conservar a Ana; elige una comprobación de existencia. |
| S3 | 08–10 | En una base desechable, añade un préstamo, ensaya un cambio y revierte la transacción. Si aparecen dos filas con el mismo ID, explica cómo ordenar para elegir una sin borrarlas. |
| S4 | 11–12 | Propón una vista de préstamos abiertos, un índice para el filtro y un parámetro de estado. Indica qué permiso necesita una cuenta de lectura. |

### Investiga y modifica

Invierte solo el desempate de IDs y compara las filas iguales en fecha. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Una tabla reservas con misma estructura que prestamos: (6,abierto,2026-12-03),(7,cerrado,2026-12-01),(8,abierto,2026-12-01),(9,abierto,2026-12-01).

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista abiertos ordenados por fecha e ID. |
| Intermedia | Resume cada estado y compara con conteo global. |
| Difícil | Presenta abiertos y cerrados en informes separados y demuestra que todas las filas del conjunto aparecen una vez en la suma de grupos. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Reservas 1/abierto/2027-01-02,2/cerrado/2027-01-01,3/abierto/2027-01-01: ordena abiertas.
- **7 días:** Agrupa por estado y compara conteo de cada grupo con consulta global.
- **30 días:** Entrega dos listados y añade 4/pendiente/2027-01-02. Decide si abiertos y cerrados cubren el catálogo completo.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ocho resultados comprobados en SQLite 3.55.0 mediante enlace de parámetros y consultas en memoria; revisión documental de la CLI y otros motores.

[Documentación oficial](https://www.sqlite.org/lang_select.html) · [Referencia complementaria](https://goalkicker.com/SQLBook/) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](12-consulta-con-parametros-y-permisos-minimos.md)

**Siguiente, después de practicar:** [Capítulo 14](14-practica-intermedia-informes-multi-tabla.md).
