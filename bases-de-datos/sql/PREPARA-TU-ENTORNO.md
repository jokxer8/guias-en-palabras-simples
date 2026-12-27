# Antes del capítulo 01 · Prepara SQLite sin tocar una base real

[Portada](README.md) · [Capítulo 01](capitulos/01-elige-columnas-de-una-tabla.md)

SQL es el lenguaje con el que pedimos información a un sistema que guarda datos. SQLite es un motor que entiende SQL; su consola permite enviarle instrucciones y leer la respuesta. Una base contiene tablas. Piensa en cada tabla como una cuadrícula: una fila por libro y una columna por atributo. No necesitas un servidor ni una cuenta. Esta preparación es un recurso auxiliar, no un capítulo adicional.

## Dónde escribir y guardar

Usa una carpeta nueva de práctica, nunca una base que contenga datos reales. Una carpeta reúne archivos; un archivo de texto contiene caracteres; la extensión .sql identifica instrucciones SQL. Abre un editor de texto para guardar tus consultas, un navegador para leer esta guía y una terminal para comunicarlas al motor. Si SQLite no está disponible, consulta la guía oficial [SQLite CLI](https://sqlite.org/cli.html) y la [descarga oficial](https://sqlite.org/download.html) antes de seguir. No tienes que instalar nada para hacer el recorrido en papel. Para abrir una consola SQLite disponible en tu terminal, escribe:

~~~text
sqlite3 :memory:
~~~

El espacio separa el programa de su argumento; :memory: pide una base temporal en memoria, que desaparece al cerrar. El indicador sqlite> señala que ahora estás dentro de SQLite. No debes copiar el indicador. Si la terminal dice que sqlite3 no existe, todavía no estás en SQLite. Si ves ...> falta cerrar una instrucción; revisa las comillas o el punto y coma. En una sesión vacía escribe estas dos órdenes de visualización, una por línea:

~~~text
.headers on
.mode column
~~~

El punto al comienzo identifica una orden de la consola (no SQL); headers muestra encabezados y mode column alinea columnas. No uses punto y coma en estas órdenes.

## Preparación auxiliar, una sola vez por sesión

No memorices aún la creación de tablas: la estudiaremos en el capítulo 08. Lee primero qué significa cada pieza. CREATE crea, TEMPORARY indica que la tabla vive en esta sesión, TABLE declara la tabla llamada libros. INTEGER espera un número entero; PRIMARY KEY identifica cada fila, evitando identificadores repetidos. VARCHAR(60) y VARCHAR(2) expresan longitudes declaradas de texto; en SQLite no imponen por sí solas un límite efectivo. Los paréntesis agrupan columnas y valores; la coma separa elementos. INSERT INTO...VALUES añade filas siguiendo el orden de las columnas. Las comillas simples delimitan texto, mientras que 3 es un número. El punto y coma cierra una orden SQL. Copia solo este bloque auxiliar una vez (no en una base existente):

~~~sql
CREATE TEMPORARY TABLE libros (
  id INTEGER PRIMARY KEY, titulo VARCHAR(60), disponible VARCHAR(2)
);
INSERT INTO libros (id, titulo, disponible) VALUES
  (3, 'Mapa de lluvia', 'No'),
  (1, 'Aves del barrio', 'Sí'),
  (2, 'El río cercano', 'Sí');
~~~

Si vuelve el indicador sin error, la preparación terminó. Si aparece «table libros already exists» o «UNIQUE constraint failed», probablemente repetiste la preparación; sal de esta sesión desechable con .quit (sin punto y coma), abre otra y repite una vez. No borres tablas desconocidas. No se guarda ninguna base en disco con :memory:. Conserva tus consultas escritas en un archivo de texto local .sql; puedes volver a abrirlo en el editor cuando repitas la preparación.

**Comprobación:** explica qué representa una fila, qué representa id y por qué perder los datos de esta sesión de práctica es intencional. Si no tienes motor disponible, dibuja las tres filas en papel y predice lo que verías; anota «lectura», no «ejecutado».

[Tipos SQLite](https://sqlite.org/datatype3.html) · [CREATE TABLE](https://sqlite.org/lang_createtable.html) · [INSERT](https://sqlite.org/lang_insert.html) · [Capítulo 01](capitulos/01-elige-columnas-de-una-tabla.md)
