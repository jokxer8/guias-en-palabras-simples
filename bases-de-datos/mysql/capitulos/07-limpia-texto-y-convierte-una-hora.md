# 07 · Limpia texto y convierte una hora

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda NULL y comillas simples. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. TRIM quita espacios de extremos, NULLIF vuelve NULL una cadena vacía; CONVERT_TZ cambia representación temporal y DATE toma la parte de fecha.

**Predice antes de ejecutar:** Una hora UTC antes de 04:00 corresponde a qué día en UTC−04? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Una fecha local y un nombre que se pueda leer

Una marca de tiempo de madrugada en UTC puede pertenecer al día anterior en Santo Domingo. Harás dos comprobaciones independientes: limpiar un texto y convertir la hora antes de extraer la fecha.

## ¿Por qué?

Un turno registrado en UTC puede corresponder al día anterior en Santo Domingo. Un canal vacío no debe verse igual que uno conocido.

## ¿Para qué?

`TRIM` quita espacios de los extremos; `NULLIF` transforma el texto vacío en NULL; `COALESCE` pone una etiqueta visible. `CONVERT_TZ` cambia la zona de un valor temporal.

## ¿Cómo?

![Entrada en UTC → Cambia de zona → Lee fecha local](../assets/07-recorrido.svg)

**Antes de ejecutar:** Lee la limpieza de dentro hacia fuera: `TRIM` recorta los extremos, `NULLIF` devuelve `NULL` cuando lo recortado es igual a `''`, y `COALESCE` muestra el reemplazo. En la otra consulta, `CONVERT_TZ` cambia la representación horaria y `DATE` toma el día. Predice la fecha local de las 02:30 UTC restando cuatro horas.

En MySQL 8.4, ejecuta estas consultas en una sesión de práctica. La entrada es una fecha y hora expresada en UTC. Se usa el desplazamiento fijo `-04:00` solo para este ejercicio; para zonas por nombre se requieren tablas de zonas cargadas y se deben considerar sus reglas históricas.

```sql
SELECT COALESCE(NULLIF(TRIM('  correo  '), ''),'sin canal') AS canal;
SELECT COALESCE(NULLIF(TRIM('   '), ''),'sin canal') AS canal;
SELECT CONVERT_TZ('2026-12-19 02:30:00','+00:00','-04:00') AS hora_local;
SELECT DATE(CONVERT_TZ('2026-12-19 02:30:00','+00:00','-04:00')) AS dia_local;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** correo; sin canal; 2026-12-18 22:30:00; 2026-12-18, respectivamente.

</details>

## ¿Cuándo usarlo?

Para preparar informes locales a partir de datos con una zona de origen conocida. No apliques `DATE` antes de cambiar la zona si la pregunta es por el día local.

## Ensayo guiado

Obtén el día local de `2026-12-19 05:00:00` UTC. Prueba también `TRIM(NULL)`.

### Investiga y modifica

Prueba solo el cambio de zona a +02:00 y conserva ambas fechas. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Canales '  teléfono  ', '   ', NULL; horas UTC 2026-12-20 03:59:00 y 04:00:00.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Normaliza los canales y sustituye ausencia por 'sin canal'. |
| Intermedia | Calcula las fechas locales para las dos horas con -04:00. |
| Difícil | Explica por qué cortar DATE antes de convertir sería incorrecto en el primer caso y demuestra que +02:00 no comparte ese límite. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Canales ' web ', ' ',NULL: muestra limpio o sin canal.
- **7 días:** Convierte 2027-01-02 03:45 UTC y 04:15 UTC a -04:00 y calcula día.
- **30 días:** Compara DATE antes y después de convertir y repite con +02:00; justifica por qué la primera fecha cambia de día.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en MySQL 8.4 pendiente.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/date-and-time-functions.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 19–23 y 57.

[← Anterior](06-resume-pedidos-y-clientes.md)

**Siguiente, después de practicar:** [Capítulo 08](08-consulta-un-catalogo-con-vistas-e-indices.md).
