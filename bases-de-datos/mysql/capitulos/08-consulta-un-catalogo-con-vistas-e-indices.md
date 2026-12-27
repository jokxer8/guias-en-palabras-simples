# 08 · Consulta un catálogo con vistas e índices

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda tablas y búsqueda de texto. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. VIEW delimita las columnas de una consulta; INDEX ayuda a obtener filas; FULLTEXT busca palabras según tokenización y configuración, no todas las subcadenas.

**Predice antes de ejecutar:** Qué dato no expone la vista de recepción? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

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

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** La vista devuelve `1 | Portátil` y `2 | Teclado`. La búsqueda devuelve `1 | Portátil` con la configuración predeterminada de InnoDB. Ejecuta con confirmación automática de cambios activa para que el índice de texto vea las filas confirmadas.

</details>

**Si no coincide:** Si no aparece la palabra, comprueba que quedó confirmada la inserción y que el servidor no tiene una configuración distinta de longitud mínima o palabras excluidas. Si la tabla ya existe, usa una base de práctica separada en lugar de borrar a ciegas.

## ¿Cuándo usarlo?

Usa una vista para una proyección que se repite; una clave para identificar una fila; un índice ordinario para favorecer consultas selectivas y uno de texto completo para palabras. Ver una fila no demuestra que se usó un índice ni que la búsqueda cubra cualquier fragmento.

## Ensayo guiado

La recepción quiere comprobar si hay una ficha de teclado. Decide si necesitas consultar la nota larga o basta la vista. Después, busca la palabra «teclas» en las notas y contrasta ambas salidas.

### Investiga y modifica

Busca otra palabra de las notas sin modificar los títulos. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Datos existentes más ficha 3, 'Pantalla', 'Limpiar pantalla de repuesto'.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Consulta id y título por recepción, sin nota. |
| Intermedia | Busca palabra repuesto con búsqueda FULLTEXT y ordena por id. |
| Difícil | Explica por qué encontrar una palabra corta no está garantizado y cómo comprobar si falta por configuración o datos sin modificar el motor. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Fichas 1/Puerta/«bisagra nueva»,2/Luz/«lámpara repuesto»,3/Mesa/«pata repuesto»: diseña vista privada sin nota.
- **7 días:** Busca repuesto en texto de prueba y ordena IDs.
- **30 días:** Una palabra «de» no devuelve resultados. Usa diagnóstico de término, configuración y datos sin alterar servidor.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisado con el manual oficial de MySQL 8.4. El resultado es el esperado por lectura del ejemplo; la ejecución en MySQL sigue pendiente.

[Vistas (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/create-view.html) · [Índices (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/create-index.html) · [Búsqueda de texto (MySQL 8.4)](https://dev.mysql.com/doc/refman/8.4/en/fulltext-natural-language.html) · [Índice GoalKicker](https://goalkicker.com/MySQLBook/), capítulos 24,31–32.

[← Anterior](07-limpia-texto-y-convierte-una-hora.md)

**Siguiente, después de practicar:** [Capítulo 09](09-reutiliza-consultas-y-lee-json.md).
