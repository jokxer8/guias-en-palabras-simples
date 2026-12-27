# 01 · Distingue la instancia y la base de datos

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda que abrir una ventana de consulta no garantiza la base correcta. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. SERVERPROPERTY('ProductVersion') lee versión de instancia, DB_NAME() identifica base activa; AS etiqueta resultados.

**Predice antes de ejecutar:** Qué nombre puede variar entre dos ventanas de la misma instancia? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Qué base estás viendo en la ventana

Puedes tener dos ventanas abiertas en el mismo servidor, una para cada base de laboratorio. La versión de la instancia (el motor de SQL Server al que se conectan ambas) debe coincidir, pero el nombre de la base puede ser diferente. `SERVERPROPERTY('ProductVersion')` pregunta por esa versión y `DB_NAME()` por la base activa.

## ¿Por qué?

En el taller ficticio, abrir SQL Server Management Studio no garantiza que estés mirando el inventario de prueba. El cliente y el motor son programas distintos.

## ¿Para qué?

Separar ventana de consulta, versión del motor y base activa.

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

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Escribe una consulta de solo lectura para identificar versión y base. |
| Intermedia | Compara las dos fichas; distingue nombre de base y versión. |
| Difícil | Una tercera ventana muestra master o base desconocida; explica por qué debes detener los cambios y cómo confirmar el laboratorio correcto. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con la referencia oficial. Ejecución en el motor o consola correspondiente pendiente.

[Referencia oficial](https://learn.microsoft.com/en-us/sql/t-sql/functions/serverproperty-transact-sql) · [Ver qué sigue](../PLAN-MAESTRO.md)

**Siguiente:** [02 · Trabaja con tipos, conversiones y texto Unicode](02-tipos-conversiones-y-texto-unicode.md).
