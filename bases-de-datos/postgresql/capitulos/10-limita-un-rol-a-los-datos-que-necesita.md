# 10 · Limita un rol a los datos que necesita

[Inicio](../README.md) · [← Anterior](09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md) · [Índice](README.md)

La biblioteca ficticia quiere mostrar el título de los materiales sin mostrar el contacto. Un rol es una identidad a la que PostgreSQL asigna permisos; no es una tabla ni un dato guardado. Aquí crearemos uno sin inicio de sesión para simular a un lector.

## Recupera y prepara

Recuerda usuario, rol y columna. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. NOLOGIN no permite entrar directamente; GRANT SELECT (titulo) concede columna específica; SET LOCAL ROLE simula permisos durando la transacción.

**Predice antes de ejecutar:** Qué resultado esperas al pedir contacto con rol limitado? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

En psql, como dueño de una base desechable con permiso de crear roles, escribe SQL y ciérralo con punto y coma. `BEGIN` inicia una transacción y `ROLLBACK` deshace los cambios. `CREATE ROLE … NOLOGIN` crea un rol que no entra por sí mismo. `GRANT SELECT (titulo) ON TABLE … TO …` concede lectura solo de la columna entre paréntesis; `TO` indica a quién. `SET LOCAL ROLE` simula el rol dentro de esa transacción y `RESET ROLE` vuelve a tu rol inicial. `INSERT INTO … VALUES` agrega la fila; las comillas simples marcan texto y las comas separan valores o columnas. `text` es el tipo para palabras y frases. `FROM` indica la tabla. El símbolo `…` de la explicación representa nombres que debes completar; no se escribe. Usa el esquema predeterminado del laboratorio, al que el rol pueda acceder.

## ¿Por qué?

Ocultar una columna en la pantalla no impide que alguien la consulte por otro medio.

## ¿Para qué?

Para dar al lector el permiso mínimo y comprobarlo antes de usar datos reales.

## ¿Cómo?

![Rol de lectura → Concede una columna → Consulta permitida](../assets/10-limita-un-rol-a-los-datos-que-necesita.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```sql
BEGIN;
CREATE ROLE lector_guias_10 NOLOGIN;
CREATE TABLE material_guias_10 (titulo text, contacto text);
INSERT INTO material_guias_10 VALUES ('Atlas', 'ficticio@example.invalid');
GRANT SELECT (titulo) ON TABLE material_guias_10 TO lector_guias_10;
SET LOCAL ROLE lector_guias_10;
SELECT titulo FROM material_guias_10;
RESET ROLE;
ROLLBACK;
```

Predice qué verá el lector antes de ejecutar: una fila con `Atlas` y ninguna columna de contacto. Después del bloque no queda el rol de práctica ni la tabla. Para verificar el rechazo, sustituye `titulo` por `contacto` solo en el `SELECT` y ejecuta de nuevo; espera un error de permisos y ejecuta `ROLLBACK;` para salir de la transacción fallida.

## ¿Cuándo usarlo?

Cuando un informe necesita parte de la información y no debe recibir acceso completo. Esta práctica no cubre protección criptográfica.

## Ensayo guiado

Un centro vecinal necesita mostrar `actividad` pero no `telefono`. Rediseña la tabla y el permiso; predice qué pasa al pedir cada columna.

### Investiga y modifica

Ensaya la prueba negativa en una transacción separada; tras el error usa ROLLBACK. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Caso ficticio materiales con codigo, titulo y contacto; rol lector sin inicio de sesión.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Diseña permiso de lectura de titulo únicamente. |
| Intermedia | Agrega codigo a los permisos del rol; plantea pruebas por columna. |
| Difícil | Comprueba de manera separada que contacto se deniega, que consultas permitidas funcionan y que al revertir se elimina el rol de laboratorio; no uses un servidor real. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Materiales(codigo,titulo,contacto): rol sin login lector debe leer título.
- **7 días:** Añade código expresamente y establece prueba de lectura de contacto separada.
- **30 días:** Si contacto se lee, comprueba permisos efectivos o membresías antes de ampliar; diseña rollback de laboratorio.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutó en PostgreSQL; los resultados indicados son los esperados.

[Referencia oficial](https://www.postgresql.org/docs/current/sql-grant.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/): 20–21.

[← Anterior](09-exporta-un-csv-y-separa-la-entrada-de-la-consulta.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 11](11-restaura-una-copia-en-una-base-aislada.md).
