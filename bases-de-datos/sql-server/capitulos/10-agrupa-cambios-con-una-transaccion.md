# 10 · Agrupa cambios con una transacción

[Inicio](../README.md) · [← Anterior](09-compara-lecturas-y-planes-con-un-indice.md) · [Índice](README.md)

Un taller registra el traslado de una caja entre dos estantes. Si falta registrar el destino, no debe quedar descontada del origen. Una transacción permite decidir si se conservan todos los cambios o ninguno.

## Recupera y prepara

Recuerda UPDATE con WHERE y el efecto de una fila. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. BEGIN TRANSACTION inicia bloque; ROLLBACK deshace; una igualdad de suma no garantiza distribución correcta.

**Predice antes de ejecutar:** Al mover una caja qué ocurre con total antes y después? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

En una ventana de consulta de SSMS conectada solo al laboratorio, crea una tabla temporal: `#` identifica una tabla temporal local a la conexión. `int` indica números enteros. `INSERT … VALUES` agrega las dos filas; la coma separa columnas o filas. `BEGIN TRANSACTION` abre una unidad de trabajo y `ROLLBACK TRANSACTION` la deshace; `COMMIT TRANSACTION` la confirmaría. `UPDATE … SET` modifica una columna, `WHERE` selecciona la fila, `=` asigna dentro de SET y compara dentro de WHERE. `-` resta y `+` suma. `ORDER BY` ordena; `DROP TABLE` retira solo la tabla temporal de este ejercicio. Cada instrucción termina en punto y coma, y los paréntesis encierran la definición o los datos de una fila.

## ¿Por qué?

Un cambio sin su pareja dejaría el inventario en un estado incorrecto.

## ¿Para qué?

Para mantener coherentes los dos lados de un movimiento.

## ¿Cómo?

![Inicia → Agrupa dos cambios → Confirma o deshace](../assets/10-agrupa-cambios-con-una-transaccion.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```sql
CREATE TABLE #EstantesGuias10 (id int, cajas int);
INSERT INTO #EstantesGuias10 VALUES (1, 8), (2, 2);
BEGIN TRANSACTION;
UPDATE #EstantesGuias10 SET cajas = cajas - 1 WHERE id = 1;
UPDATE #EstantesGuias10 SET cajas = cajas + 1 WHERE id = 2;
SELECT id, cajas FROM #EstantesGuias10 ORDER BY id;
ROLLBACK TRANSACTION;
SELECT id, cajas FROM #EstantesGuias10 ORDER BY id;
DROP TABLE #EstantesGuias10;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

La primera consulta muestra 7 y 3; la segunda vuelve a 8 y 2. En tablas compartidas el motor puede mantener bloqueos hasta el cierre; no dejes una transacción abierta mientras te vas. Si el bloque quedó interrumpido tras BEGIN, ejecuta ROLLBACK en esa misma conexión antes de repetir. Este ejemplo comprueba reversión, no reproduce concurrencia.

</details>

## ¿Cuándo usarlo?

Cuando dos operaciones de negocio deben conservarse juntas o deshacerse juntas.

## Ensayo guiado

Simula un traslado de dos cajas, primero deshecho y luego confirmado en otra ejecución. Predice ambas salidas finales.

### Investiga y modifica

Cambia solo cantidad transferida y revierte. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Copia temporal estantes: id1 5 cajas, id2 3 cajas.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Transfiere una caja de 1 a 2 dentro de transacción y lee ambos. |
| Intermedia | Revierte y verifica las cantidades iniciales. |
| Difícil | Ensaya mover dos cajas, compara total y distribución antes/durante/después; registra por qué no basta verificar suma. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Estantes A 8,B 2: mueve tres dentro de transacción.
- **7 días:** ROLLBACK devuelve inicial; compara cada fila y total diez.
- **30 días:** Una versión defectuosa resta de A y suma a A: total no varía, distribución sí debe cambiar. Diagnostica y revierte.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutó en SQL Server; los resultados indicados son los esperados.

[Referencia oficial](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/begin-transaction-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/): 63,72,90,105.

[← Anterior](09-compara-lecturas-y-planes-con-un-indice.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 11](11-comprueba-una-copia-antes-de-restaurar.md).
