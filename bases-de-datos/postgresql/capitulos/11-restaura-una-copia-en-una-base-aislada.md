# 11 · Restaura una copia en una base aislada

[Inicio](../README.md) · [← Anterior](10-limita-un-rol-a-los-datos-que-necesita.md) · [Índice](README.md) · [Siguiente →](12-distingue-disponibilidad-respaldo-y-acceso-remoto.md)

Una copia no demuestra recuperación por sí sola. En un servidor de laboratorio haremos una copia lógica de un inventario ficticio y la abriremos en otra base, sin tocar la original.

## Recupera y prepara

Recuerda definición y comprobación de filas de un catálogo. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. createdb crea base; pg_dump -Fc produce respaldo personalizado; pg_restore restaura a destino; -d selecciona base.

**Predice antes de ejecutar:** Qué verifica el destino si el origen tiene tres registros? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

Escribe los comandos en la terminal del sistema, no dentro de psql. Usa un directorio desechable, dos nombres de base que no existan y una cuenta de laboratorio que tenga permiso para crearlas. `createdb` crea una base. `psql -d` elige la base y `-c` pasa una instrucción SQL encerrada en comillas dobles; dentro, las comillas simples encierran texto SQL. En SQL `CREATE TABLE` define columnas y sus tipos, `INSERT … VALUES` agrega filas y `ORDER BY` ordena por la columna indicada. `pg_dump -Fc` produce un archivo de formato personalizado y `-f` elige el archivo. `pg_restore -d` restaura el archivo nombrado al final en la base indicada. `integer` guarda números enteros y `text` guarda palabras. Las comas separan columnas, valores o filas; los paréntesis agrupan la definición o una fila.

## ¿Por qué?

El éxito de la copia y la recuperación de sus datos son cosas distintas.

## ¿Para qué?

Para comprobar que una copia puede levantar un catálogo en otro destino sin tocar el origen.

## ¿Cómo?

![Base de origen → Archivo de copia → Base aislada](../assets/11-restaura-una-copia-en-una-base-aislada.svg)

Antes de ejecutar, anota qué resultado esperas en el último paso. Lee los bloques en orden, de preparación a comprobación.

```bash
createdb guias_origen_11
createdb guias_restaurada_11
psql -d guias_origen_11 -c "CREATE TABLE cajas (id integer, nombre text); INSERT INTO cajas VALUES (1, 'Mapa'), (2, 'Cuaderno');"
pg_dump -Fc -f cajas-guias-11.dump guias_origen_11
pg_restore -d guias_restaurada_11 cajas-guias-11.dump
psql -d guias_restaurada_11 -c "SELECT id, nombre FROM cajas ORDER BY id;"
```

La consulta debe devolver `1 | Mapa` y `2 | Cuaderno`. Si `createdb` dice que ya existe una base o cualquier comando falla, detente: no restaures sobre una base existente. Guarda el resultado de la consulta como evidencia, no solo que se creó el archivo.

## ¿Cuándo usarlo?

Antes de depender de un respaldo para recuperar un servicio o entregar datos a otro entorno aislado.

## Ensayo guiado

Agrega una tercera fila ficticia antes de la copia. Predice qué verá una restauración de la copia anterior frente a una nueva copia en otro destino vacío.

### Investiga y modifica

Después de recuperar, cambia el origen y observa si el destino sigue igual. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Cadena ficticia de dos bases nuevas, tres cajas 1 Mapa,2 Cuaderno,3 Lápiz.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Diseña respaldo con nombre de archivo nuevo y destino vacío. |
| Intermedia | Compara esquema, filas por ID y número de registros. |
| Difícil | Añade fila al origen tras respaldo y verifica que destino conserva tres; aclara que respaldo parcial no cubre toda infraestructura. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutó en PostgreSQL; los resultados indicados son los esperados.

[Referencia oficial](https://www.postgresql.org/docs/current/app-pgrestore.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/): 23–24.

[← Anterior](10-limita-un-rol-a-los-datos-que-necesita.md) · [Índice](README.md) · [Siguiente →](12-distingue-disponibilidad-respaldo-y-acceso-remoto.md)
