# 10 · Diagnostica una base local

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Si una consulta dice que no encuentra una tabla, primero comprueba a qué base está conectada tu sesión.

### Antes de escribir

En el cliente SQL, `SELECT DATABASE()` devuelve el nombre de la base actual o `NULL` si no hay una seleccionada. `USE nombre` elige la base de esta sesión; no renombra ni mueve datos. `SHOW TABLES` muestra nombres visibles. `SHOW COLUMNS FROM tabla` muestra la estructura. El punto y coma finaliza cada instrucción.

![Identifica la base → Lista las tablas → Inspecciona columnas](../assets/10-recorrido.svg)

## Recupera y prepara

Recuerda SELECT DATABASE y estructura de una tabla. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. SHOW TABLES enumera tablas de la base elegida, SHOW COLUMNS muestra su estructura; no confundir base vacía con falta de permisos.

**Predice antes de ejecutar:** Qué registro de evidencia permite saber si estabas en el esquema adecuado? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Evita hacer cambios en la base equivocada cuando el problema es el contexto.

## ¿Para qué?

Reconocer la base activa, sus tablas y sus columnas sin tocar los datos.

## ¿Cómo?

1. En servidor local desechable, crea un esquema nuevo con permiso y copia las instrucciones al cliente SQL (no al intérprete del sistema). Ejecuta una línea a la vez.
2. Antes de ejecutar las consultas, anota qué resultado esperas y por qué.
3. Ejecuta el bloque en el orden indicado; compara con el resultado esperado.

```sql
CREATE DATABASE aula_diagnostico;
USE aula_diagnostico;
CREATE TABLE materiales (id INT, nombre VARCHAR(50));
SELECT DATABASE();
SHOW TABLES;
SHOW COLUMNS FROM materiales;
```

Espera `aula_diagnostico`, luego `materiales`, luego `id` y `nombre`. `INT` representa enteros y `VARCHAR(50)` texto de longitud variable hasta 50 caracteres.

## ¿Cuándo usarlo?

Al abrir otra sesión, comparar dos entornos de práctica o confirmar un nombre antes de diagnosticar.

## Ensayo guiado

Crea una tabla `salones` con una columna `capacidad`. Comprueba que aparece sin dejar de ver `materiales`.

### Investiga y modifica

Cambia de base solo si tienes una segunda base desechable autorizada; compara ambas listas. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Esquema nuevo aula_revision con tabla salas(id INT, capacidad INT) y materiales(id INT,nombre VARCHAR(50)).

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Verifica contexto y lista de dos tablas. |
| Intermedia | Comprueba las tres piezas: base actual, tabla y columna capacidad. |
| Difícil | Diagnostica dos casos por separado: esquema correcto sin tabla y esquema distinto. Entrega decisión sin borrar ni conceder permisos. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con el manual oficial de MySQL 8.4. Ejecución pendiente.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/show-tables.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 28–29,36,38,41,43–44,46,55–56,68–69.

[← Anterior](09-reutiliza-consultas-y-lee-json.md) · [Siguiente →](11-respalda-y-restaura-una-copia.md)
