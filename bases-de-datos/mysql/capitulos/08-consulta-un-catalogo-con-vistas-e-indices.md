# 08 · Consulta un catálogo con vistas e índices

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar

El taller guarda fichas de reparación. La recepción necesita ver una lista breve, y quien hace mantenimiento quiere localizar las fichas que mencionan «ventilador». Vas a distinguir la consulta reusable de la estructura que ayuda al motor a buscar.

Escribe las sentencias en el cliente MySQL de tu base de práctica, no directamente en PowerShell. Verifica primero la base seleccionada como en el capítulo 01.

### Las piezas que vas a usar

- **Clave e índices en la tabla.** `PRIMARY KEY` hace único el `id`. `INDEX nombre (columna)` prepara un índice común para una columna; `FULLTEXT INDEX nombre (columna)` crea uno de búsqueda por palabras. `ENGINE=InnoDB` selecciona el motor de almacenamiento para esta tabla; aquí `=` indica una opción.
- **Vistas.** `CREATE VIEW … AS SELECT` guarda una consulta con nombre, no otra copia independiente de las filas. Esta vista muestra dos columnas; el texto largo sigue en la tabla original.
- **Búsqueda.** `MATCH(nota)` elige qué columna consultar y `AGAINST ('ventilador' IN NATURAL LANGUAGE MODE)` pide buscar la palabra en texto natural. En `WHERE` conservas las filas que arrojan una puntuación distinta de cero. `ORDER BY id` hace predecible el orden sin depender de la puntuación.
- **Piezas ya vistas.** `CREATE TABLE`, `INSERT INTO` y `SELECT` preparan y leen filas. Los paréntesis agrupan columnas, valores o argumentos; las comas separan sus piezas, las comillas simples marcan texto y `;` termina la sentencia. `VARCHAR(80)` admite hasta 80 caracteres en el título.

## ¿Por qué?

Una vista evita reescribir la misma consulta para recepción; un índice de texto permite buscar palabras en la nota, no solo un identificador exacto.

## ¿Para qué?

Comparar una vista de dos columnas con una búsqueda de texto, sin confundirlas con dos copias de los datos.

## ¿Cómo?

![Guarda una consulta → Prepara la búsqueda → Contrasta resultados](../assets/08-recorrido.svg)

1. En una base MySQL 8.4 de práctica nueva y con permisos para tabla y vista, crea el catálogo y sus dos fichas. No lo ejecutes en una base compartida.
2. Lee primero la vista. Antes de la segunda lectura, predice si saldrá la ficha del teclado y explica por qué.

~~~sql
CREATE TABLE fichas_taller_08 (
  id INT PRIMARY KEY,
  titulo VARCHAR(80) NOT NULL,
  nota TEXT NOT NULL,
  INDEX idx_fichas_titulo (titulo),
  FULLTEXT INDEX idx_fichas_nota (nota)
) ENGINE=InnoDB;
INSERT INTO fichas_taller_08 (id, titulo, nota) VALUES
  (1, 'Portátil', 'Revisar ventilador de repuesto'),
  (2, 'Teclado', 'Limpiar con cuidado y comprobar teclas');
CREATE VIEW fichas_recepcion_08 AS
SELECT id, titulo FROM fichas_taller_08;
SELECT id, titulo FROM fichas_recepcion_08 ORDER BY id;
SELECT id, titulo FROM fichas_taller_08
WHERE MATCH(nota) AGAINST ('ventilador' IN NATURAL LANGUAGE MODE)
ORDER BY id;
~~~

**Resultado esperado:** La vista devuelve `1 | Portátil` y `2 | Teclado`. La búsqueda devuelve `1 | Portátil` con la configuración predeterminada de InnoDB. Ejecuta con confirmación automática de cambios activa para que el índice de texto vea las filas confirmadas.

**Si no coincide:** Si no aparece la palabra, comprueba que quedó confirmada la inserción y que el servidor no tiene una configuración distinta de longitud mínima o palabras excluidas. Si la tabla ya existe, usa una base de práctica separada en lugar de borrar a ciegas.

## ¿Cuándo usarlo?

Usa una vista para una proyección que se repite; una clave para identificar una fila; un índice ordinario para favorecer consultas selectivas y uno de texto completo para palabras. Ver una fila no demuestra que se usó un índice ni que la búsqueda cubra cualquier fragmento.

## Practica y comprueba

La recepción quiere comprobar si hay una ficha de teclado. Decide si necesitas consultar la nota larga o basta la vista. Después, busca la palabra «teclas» en las notas y contrasta ambas salidas.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** Revisado con el manual oficial de MySQL 8.4. El resultado es el esperado por lectura del ejemplo; la ejecución en MySQL sigue pendiente.

[Vistas (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/create-view.html) · [Índices (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/create-index.html) · [Búsqueda de texto (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/fulltext-natural-language.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 24,31–32.

[← Anterior](07-limpia-texto-y-convierte-una-hora.md) · [Reutiliza consultas y lee JSON →](09-reutiliza-consultas-y-lee-json.md)
