# 04 · Diseña una tabla y comprueba cómo cambia

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda tipo de texto, columna y valor ausente. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. ENUM limita valores previstos; DEFAULT proporciona uno si no se suministra; ALTER TABLE añade una columna, y los cambios DDL pueden confirmar transacciones.

**Predice antes de ejecutar:** Qué estado obtiene una fila insertada sin estado? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Añadir un dato sin reescribir cada turno

El taller empezó guardando nombres y estados; ahora necesita saber cuántos cupos tiene cada turno. Vas a añadir una columna al diseño y comprobar qué pasa con un turno que ya existía.

## ¿Por qué?

Un taller quiere registrar cupos sin perder los turnos que ya tiene.

## ¿Para qué?

Definir información obligatoria y cambiar el diseño de una tabla sin confundirlo con la edición de una fila.

## ¿Cómo?

![Verifica el esquema → Añade la columna → Comprueba la fila](../assets/04-recorrido.svg)

**Entorno:** MySQL 8.4, conectado a una base de práctica desechable.

**Antes de ejecutar:** `CREATE TABLE` define la estructura inicial. `DEFAULT` da un valor cuando no se aporta uno; `ENUM` limita los estados a una lista. `SHOW CREATE TABLE` muestra cómo se definió la tabla, `ALTER TABLE … ADD COLUMN` añade el dato y `SHOW COLUMNS` inspecciona el resultado. Predice qué estado y cuántos cupos leerás en el turno 101.

Usa `ENUM` cuando las opciones sean pocas y estables.

Comprueba primero `SELECT DATABASE();` por separado. Continúa con el resto únicamente si corresponde a tu esquema desechable.

```sql
SELECT DATABASE();
-- Continúa solo si es el esquema vacío y desechable que preparaste.
CREATE TABLE guia_turnos (
  id INT PRIMARY KEY,
  nombre VARCHAR(40) NOT NULL,
  estado ENUM('solicitado','confirmado') NOT NULL DEFAULT 'solicitado'
) ENGINE=InnoDB;
INSERT INTO guia_turnos (id, nombre) VALUES (101, 'Probar micrófono');
SHOW CREATE TABLE guia_turnos;
ALTER TABLE guia_turnos ADD COLUMN cupos INT NOT NULL DEFAULT 1;
SHOW COLUMNS FROM guia_turnos;
SELECT id,nombre,estado,cupos FROM guia_turnos;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** 101 | Probar micrófono | solicitado | 1. Un ALTER de tabla normal puede confirmar transacciones implícitamente; no uses ROLLBACK como respaldo de cambios de estructura.

</details>

## ¿Cuándo usarlo?

Al añadir información o reglas al diseño. Si solo cambia un valor, no necesitas ALTER TABLE.

## Ensayo guiado

Agrega una nota opcional de hasta 60 caracteres y comprueba la fila antigua.

### Investiga y modifica

Agrega una columna opcional y revisa el estado y cupo anteriores. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: En esquema desechable distinto, tabla reservas_lab con ID, nombre, estado solicitado/confirmado por defecto solicitado. Datos 1 Sala A y 2 Sala B confirmada.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Crea la estructura y verifica ambas filas. |
| Intermedia | Añade cupos con DEFAULT 1; comprueba las filas antiguas. |
| Difícil | Añade nota opcional (VARCHAR(60) admite NULL) y fila 3 Sala C con cupos2 y nota omitida; distingue default y valor ausente, sin intentar revertir DDL. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Plan tabla reserva(id,nombre,estado DEFAULT solicitado): 5 Sala C y 6 Sala D confirmada.
- **7 días:** Añade cupos DEFAULT 1 y comprueba ambas existentes.
- **30 días:** Agrega nota opcional y fila 7 Sala E sin nota; distingue nota NULL y cupo 1. No prometas rollback DDL.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; no ejecutado en MySQL.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/alter-table.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 7, 25–27 y 40.

[← Anterior](03-consulta-ordena-y-pagina.md)

## Comprueba el módulo 1 antes de seguir

Ya exploraste Cliente, versión y base activa; DECIMAL, DATETIME y NULL; LIKE, orden y paginación; DDL y valores por defecto. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 01–04](../EVALUACIONES-POR-MODULOS.md#módulo-1) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](01-identifica-tu-servidor-y-tu-base.md) · [Continuar después: capítulo 05](05-cambia-filas-y-verifica.md)
