# 12 · Consulta con parámetros y permisos mínimos

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un bibliotecario quiere ver únicamente los préstamos abiertos sin escribir una consulta distinta cada vez. En vez de mezclar el valor con la instrucción, lo entregará por separado. Esto también ayuda a organizar una aplicación que solo necesita consultar datos.

### Antes de escribir

`SELECT id FROM prestamos` elige la columna y la tabla; `WHERE estado = ?1` compara un valor. En SQLite, `?1` identifica el primer parámetro: no es texto ni el nombre de una columna. Se suministra desde un cliente o una aplicación. En la consola SQLite, `.parameter init` prepara su tabla temporal y `.parameter set ?1` asigna el valor. El punto inicial identifica una orden de la consola (no SQL); las comillas dobles protegen las comillas simples que delimitan el texto. Un controlador de aplicación enlaza el dato con su API, no con una concatenación. Una consulta parametrizada separa instrucciones y valores; no concede permisos. Los nombres de tablas, sintaxis de parámetros y permisos dependen del motor. `ORDER BY id` presenta el resultado ordenado. Recuerda `CREATE TABLE`, tipos e `INSERT` del capítulo 08.

![Consulta fija → Valor separado → IDs esperados](../assets/12-recorrido.svg)

## Recupera y prepara

Recuerda SELECT con WHERE y tipos de texto. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. El parámetro ?1 reserva un valor; la consola usa órdenes con punto y la aplicación usa su API. No concede permisos.

**Predice antes de ejecutar:** Qué cambia al asignar cerrado al mismo parámetro? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

El texto recibido no tiene que convertirse en parte del programa SQL; permite reutilizar la consulta.

## ¿Para qué?

Buscar por estado y distinguir portabilidad de conceptos y sintaxis específica. Un usuario que solo genera listados necesita lectura, no administración ni escritura.

## ¿Cómo?

Abre una sesión nueva de SQLite en memoria. Crea los datos y luego escribe las órdenes de consola sin punto y coma; las consultas SQL sí terminan con punto y coma. Predice los IDs antes de cada consulta.

```sql
CREATE TABLE prestamos(id INTEGER, estado TEXT);
INSERT INTO prestamos VALUES (1,'abierto'),(2,'cerrado'),(3,'abierto');
.parameter init
.parameter set ?1 "'abierto'"
SELECT id FROM prestamos WHERE estado = ?1 ORDER BY id;
.parameter set ?1 "'cerrado'"
SELECT id FROM prestamos WHERE estado = ?1 ORDER BY id;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

Primero aparecen 1 y 3. Después solo 2. Cambió el valor, no el SQL. Si aparece un error cerca del punto, verifica que estés en la consola sqlite3. Si tu aplicación usa otro controlador, consulta su mecanismo de enlace; SQLite no tiene cuentas GRANT como un servidor MySQL. En SQLite también se protege el archivo y el acceso de la aplicación; en motores con usuarios, limita a los objetos estrictamente necesarios.

</details>

## ¿Cuándo usarlo?

Cuando un filtro recibe un dato que cambia, o al diseñar un informe con permisos mínimos. Un parámetro no sustituye la validación del dato ni la política de acceso.

## Ensayo guiado

Consulta un estado llamado `pendiente` sin modificar los datos ni la instrucción. Predice cuántas filas aparecerán.

### Investiga y modifica

Cambia el valor, no la sentencia SQL, y registra las filas vacías. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa prestamos del ejemplo; inserta (4,'pendiente'),(5,'abierto') antes de enlazar.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Consulta pendiente con parámetro. |
| Intermedia | Reutiliza idéntica consulta para abierto y un estado inexistente; compara resultados. |
| Difícil | Diseña una entrega de datos para una aplicación de informes que solo puede leer: explica límite de parámetros y protección de archivo sin otorgar permisos de servidor. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Préstamos 4/pendiente,5/abierto,6/cerrado: parámetro pendiente.
- **7 días:** Repite misma consulta para abierto e inexistente, sin concatenar texto.
- **30 días:** Una app de informes debería leer únicamente. Separa seguridad de enlace de parámetros y permisos del archivo; prueba que nunca se necesita UPDATE.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ocho resultados comprobados en SQLite 3.55.0 mediante enlace de parámetros y consultas en memoria; revisión documental de la CLI y otros motores.

[Documentación oficial](https://sqlite.org/cli.html) · [Referencia complementaria](https://www.sqlite.org/c3ref/bind_blob.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](11-consulta-vistas-e-inspecciona-planes.md)

**Siguiente, después de practicar:** [Capítulo 13](13-practica-facil-lista-prestamos.md).
