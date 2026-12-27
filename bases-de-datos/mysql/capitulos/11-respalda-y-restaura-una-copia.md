# 11 · Respalda y restaura una copia

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Un respaldo merece confianza cuando puedes recuperar los datos en otro lugar. Aquí se usa un catálogo ficticio y un destino vacío.

### Antes de escribir

`mysqldump` escribe instrucciones SQL para reconstruir las tablas; `mysql` las lee. `-u alumno` elige el usuario de laboratorio y `-p` lo solicita sin poner su contraseña en el comando. `>` guarda la salida en un archivo (puede sobrescribirlo); `<` lee el archivo. Estas flechas pertenecen a la terminal Bash, no al cliente SQL.

![Genera un respaldo → Restaura en otro esquema → Compara las filas](../assets/11-recorrido.svg)

## Recupera y prepara

Recuerda tablas, filas y contexto. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. mysqldump exporta SQL y mysql en terminal lo importa en una base; > escribe un archivo y < lo lee; verifica origen y destino.

**Predice antes de ejecutar:** Una copia restaurada cambia automáticamente cuando modificas origen? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Una restauración aislada comprueba la utilidad de la copia sin pisar el origen.

## ¿Para qué?

Exportar una base pequeña, importarla en otra y comparar sus resultados.

## ¿Cómo?

1. En el cliente SQL local prepara dos bases nuevas (origen ficticio y destino vacío). En otra terminal Bash ejecuta los dos comandos del ejemplo, usando un nombre de archivo que no exista.
2. Antes de ejecutar las consultas, anota qué resultado esperas y por qué.
3. Ejecuta el bloque en el orden indicado; compara con el resultado esperado.

```sql
CREATE DATABASE copia_origen;
CREATE DATABASE copia_prueba;
USE copia_origen;
CREATE TABLE equipos (id INT, nombre VARCHAR(50));
INSERT INTO equipos VALUES (1,'Radio'),(2,'Proyector');
```

Antes del bloque de terminal, ten presentes los dos nombres: `copia_origen` se lee y `copia_prueba` recibe las tablas. Ejecuta la segunda línea solo si la primera termina sin error.

```bash
mysqldump -u alumno -p copia_origen > aula-copia.sql
mysql -u alumno -p copia_prueba < aula-copia.sql
```

En ambas bases, `SELECT id,nombre FROM equipos ORDER BY id;` debe devolver 1/Radio y 2/Proyector. Si falla el volcado, no importes el resultado: revisa el error y los permisos.

## ¿Cuándo usarlo?

Antes de considerar probado un respaldo o practicar una migración sin alterar datos originales.

## Ensayo guiado

Añade un tercer equipo al origen tras restaurar. Predice qué cambia y comprueba si el destino sigue igual.

### Investiga y modifica

Tras restaurar, añade solo una fila al origen y contrasta las dos bases. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Dos bases nuevas vacías de laboratorio, origen con equipos 1 Radio, 2 Proyector, 3 Altavoz.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Diseña y realiza si hay entorno la exportación a archivo nuevo y restauración en destino vacío. |
| Intermedia | Compara filas ordenadas y definiciones de equipos en ambas bases. |
| Difícil | Añade equipo 4 al origen tras restaurar y verifica destino no cambió; explica qué no demuestra esa copia. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Origen autorizado con 1 Libro,2 Mapa; destino vacío. Diseña exportación a copia nueva.
- **7 días:** Compara SHOW CREATE TABLE y registros en ambas bases.
- **30 días:** Agrega 3 Guía al origen tras restauración; destino sigue con dos. Describe cobertura de InnoDB y límites de copia.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental con el manual oficial de MySQL 8.4. Ejecución pendiente.

[Documentación oficial](https://dev.mysql.com/doc/refman/8.4/en/mysqldump-sql-format.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 47–52,58; alta disponibilidad solo panorama.

[← Anterior](10-diagnostica-una-base-local.md)

**Siguiente, después de practicar:** [Capítulo 12](12-crea-una-cuenta-con-acceso-de-lectura.md).
