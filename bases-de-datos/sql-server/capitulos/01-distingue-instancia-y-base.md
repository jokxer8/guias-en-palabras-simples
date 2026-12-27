# 01 · Distingue la instancia y la base de datos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de comenzar

Ficha A instancia LAB, base taller_lab; B misma instancia, base inventario_lab; C base master. Explica dónde puedes trabajar y por qué. Puedes responder en papel, sin saber comandos. Si dispones de laboratorio, sigue la [preparación desde cero](../PREPARA-TU-ENTORNO.md). SERVERPROPERTY('ProductVersion') lee versión de instancia, DB_NAME() identifica base activa; AS etiqueta resultados.

**Predice antes de ejecutar:** Qué nombre puede variar entre dos ventanas de la misma instancia? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Qué base estás viendo en la ventana

Puedes tener dos ventanas abiertas en el mismo servidor, una para cada base de laboratorio. La versión de la instancia (el motor de SQL Server al que se conectan ambas) debe coincidir, pero el nombre de la base puede ser diferente. `SERVERPROPERTY('ProductVersion')` pregunta por esa versión y `DB_NAME()` por la base activa.

## ¿Por qué?

En el taller ficticio, abrir SQL Server Management Studio no garantiza que estés mirando el inventario de prueba. El cliente y el motor son programas distintos.

## ¿Para qué?

Separar ventana de consulta, versión del motor y base activa. `ProductVersion` devuelve la versión, no la identidad de una instancia. Dos instancias con la misma versión y la misma base pueden ser equipos distintos. Antes de escribir, comprueba que el servidor seleccionado en la conexión sea el del laboratorio autorizado. Como comprobación adicional de solo lectura, `SERVERPROPERTY('ServerName')` devuelve información del servidor y su instancia (puede depender del contexto y configuración); no sustituye la autorización del entorno. No compartas nombres internos.

## ¿Cómo?

![Cliente → instancia de SQL Server → base activa](../assets/01-recorrido.svg)

**Antes de ejecutar:** `SELECT` pide resultados, y `AS` pone etiquetas a las dos columnas. Anota qué dato debería cambiar al abrir otra base del mismo servidor: la versión de la instancia o el nombre de la base.

En una instancia desechable o de práctica, abre una consulta en SSMS o un cliente que ejecute T-SQL. Selecciona `taller_lab` en el selector solo si ya existe. Ejecuta este bloque: no necesita GO y no crea ni modifica tablas.

```sql
SELECT
  SERVERPROPERTY('ProductVersion') AS version_motor,
  DB_NAME() AS base_actual;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** La primera columna muestra la versión del motor. La segunda muestra la base activa de esa ventana. Puede ser master si esa es tu base predeterminada; no la uses para practicar cambios.

</details>

## ¿Cuándo usarlo?

Antes de ejecutar un ejemplo de T-SQL o de comparar resultados entre dos instancias. La sintaxis de esta conexión no corresponde a MySQL ni a PostgreSQL.

## Ensayo guiado

Ejecuta el bloque en dos ventanas del mismo servidor, cada una sobre una base de laboratorio distinta, si tienes ambas disponibles.

### Investiga y modifica

Compara dos ventanas de laboratorio, sin editar tablas ni usar master. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Fichas ficticias: ventana A taller_lab, ventana B inventario_lab, misma instancia.

**Preparación de la práctica:** usa las fichas ficticias del contexto. Si cuentas con laboratorio autorizado, consulta únicamente la versión y base actual con el comando que acabas de estudiar. No necesitas crear tablas ni escribir datos en este capítulo.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Escribe una consulta de solo lectura para identificar versión y base. |
| Intermedia | Compara las dos fichas; distingue nombre de base y versión. |
| Difícil | Una tercera ventana muestra master; otra muestra taller_lab en la instancia ficticia EXTERNO, con la misma versión que LAB. Explica por qué ambas requieren detenerse y confirmar la conexión autorizada. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Ficha A instancia LAB, version 17.x, taller_lab; B misma instancia inventario_lab: consulta de solo lectura para identificar contexto.
- **7 días:** Compara versión idéntica y base distinta, explica qué identifica DB_NAME.
- **30 días:** Ficha C master: escribe plan de detención y reconexión autorizada, sin probar DDL.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente, después de practicar:** [Capítulo 02](02-tipos-conversiones-y-texto-unicode.md).
