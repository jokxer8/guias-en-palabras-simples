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
| Difícil | Añade nota opcional y una tercera fila; distingue default y valor ausente, sin intentar revertir DDL. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; no ejecutado en MySQL.

[Referencia técnica](https://dev.mysql.com/doc/refman/8.4/en/alter-table.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 7, 25–27 y 40.

[← Anterior](03-consulta-ordena-y-pagina.md) · [Siguiente →](05-cambia-filas-y-verifica.md)
