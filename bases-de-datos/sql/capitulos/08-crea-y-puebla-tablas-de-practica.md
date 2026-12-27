# 08 · Crea y puebla tablas de práctica

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda el identificador y por qué NULL no sustituye un dato registrado. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. PRIMARY KEY identifica una fila; NOT NULL exige valor; ALTER TABLE ADD COLUMN amplía estructura sin insertar filas.

**Predice antes de ejecutar:** Si la nueva columna no tiene valor por defecto, qué ocurre con los registros antiguos? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de empezar

Un club presta materiales. Antes de contar los préstamos debes decidir qué guardará cada fila. Aquí creas una tabla temporal, anotas dos materiales y añades una columna de ubicación sin borrar las filas existentes.

Escribe las sentencias en el cuadro de consultas de una conexión SQLite desechable, no en la terminal de Windows ni en un archivo de datos.

### Las piezas que vas a usar

- **`CREATE TEMP TABLE`.** `CREATE` crea; `TEMP` limita la tabla a esta conexión; `TABLE` indica que vas a guardar filas. SQLite abre una base con un archivo o en memoria; no necesita `CREATE DATABASE` para este ejercicio.
- **Columnas y reglas.** Entre paréntesis escribes la lista de columnas; las comas las separan. `INTEGER` representa enteros y `TEXT`, palabras. `PRIMARY KEY` identifica cada fila; `NOT NULL` exige que se anote un valor.
- **`INSERT INTO … VALUES`.** `INTO` señala la tabla. La lista de columnas indica dónde va cada dato; `VALUES` contiene una lista de valores entre paréntesis por cada fila. Las comas separan columnas y filas según dónde estén.
- **`ALTER TABLE … ADD COLUMN`.** Cambia la estructura de la tabla y añade una columna. Como aquí no das valor inicial, las filas previas quedan con `NULL` en esa columna.
- **Consulta y signos.** `SELECT` elige qué mostrar; `FROM` de qué tabla; `ORDER BY` fija el orden. Las comillas simples rodean texto y cada punto y coma cierra una sentencia.

## ¿Por qué?

La estructura evita que cada persona anote cosas distintas: un código único permite encontrar un material sin depender de cómo escribieron su nombre.

## ¿Para qué?

Crear una tabla aislada, cargar ejemplos y comprobar por separado el contenido y una columna nueva.

## ¿Cómo?

![Define las columnas → Añade filas → Comprueba la ubicación](../assets/08-recorrido.svg)

1. Crea las columnas y añade las dos filas. Sigue el orden entre la lista de columnas y cada par de valores.
2. Añade una ubicación. Antes del último `SELECT`, predice si cambió el número de filas y qué dato aparecerá cuando no se haya anotado una ubicación.

~~~sql
CREATE TEMP TABLE materiales (
  id INTEGER PRIMARY KEY,
  nombre TEXT NOT NULL
);
INSERT INTO materiales (id, nombre)
VALUES (1, 'Cuerda'), (2, 'Brújula');
ALTER TABLE materiales ADD COLUMN ubicacion TEXT;
SELECT id, nombre, ubicacion FROM materiales ORDER BY id;
~~~

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Dos filas: `1 | Cuerda | NULL` y `2 | Brújula | NULL`. Tu herramienta puede mostrar una celda vacía para `NULL`; la fila sigue existiendo.

</details>

**Si no coincide:** Si dice que la tabla ya existe, estás en la misma conexión después de crearla. Usa una sesión nueva para reiniciar; no borres tablas de trabajo.

## ¿Cuándo usarlo?

Al diseñar una maqueta de datos o comprobar qué cambia al añadir una columna. La creación de bases y el ciclo de vida de tablas temporales varían por motor.

## Ensayo guiado

En la misma conexión, añade el material 3, «Linterna», con ubicación «Estante B». Antes de consultar, predice cuántos materiales tienen ubicación registrada.

### Investiga y modifica

Agrega una fila nueva con ubicación explícita y compara con las antiguas. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Diseña tabla temporal herramientas con columnas id,nombre y luego estante; datos 1 Martillo y 2 Llave, después 3 Lima con estante C.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Crea la tabla temporal y carga los dos primeros recursos; comprueba dos filas. |
| Intermedia | Añade estante opcional y registra Lima; identifica filas sin estante. |
| Difícil | Prueba la regla de identidad y la de nombre obligatorio mediante intentos separados en una copia nueva; comprueba que las filas válidas sigan allí. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Tabla herramientas(id,nombre): registra 10 Sierra y 20 Alicate, justifica identidad única.
- **7 días:** Añade estante opcional; registra 30 Lima con B. Detecta las dos ubicaciones desconocidas.
- **30 días:** Intenta repetir ID 20 y omitir nombre de ID 40 en copia desechable. Demuestra que siguen las tres filas válidas.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite 3.55.0 en memoria; dos resultados comprobados (ejemplo y práctica). No se probó en otros motores.

[CREATE TABLE (SQLite)](https://www.sqlite.org/lang_createtable.html) · [ALTER TABLE (SQLite)](https://www.sqlite.org/lang_altertable.html) · [INSERT (SQLite)](https://www.sqlite.org/lang_insert.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 20–21,25–26,49.

[← Anterior](07-pregunta-si-existe-una-fila.md)

**Siguiente, después de practicar:** [Capítulo 09](09-edita-y-revierte-en-una-transaccion.md).
