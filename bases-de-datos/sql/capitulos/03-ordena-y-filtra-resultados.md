# 03 · Ordena y filtra resultados

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda qué diferencia hay entre NULL y cero. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. IN recibe una lista entre paréntesis; <= incluye el límite; AND requiere ambas condiciones; DESC invierte el orden.

**Predice antes de ejecutar:** Con dos plazos iguales, qué ID decide el empate? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## De una lista completa a una lista urgente

Del listado de préstamos solo interesan los de cocina o huerto con hasta tres días. Primero elegiremos filas, como en el capítulo anterior; después las ordenaremos con una regla de desempate.

## ¿Por qué?

Una biblioteca quiere decidir qué libros de cocina o huerto devolver primero. Una lista completa no indica prioridades.

## ¿Para qué?

Elegir filas mediante `WHERE` y fijar el orden con `ORDER BY`, incluso si dos filas tienen la misma prioridad.

## ¿Cómo?

![Filtrar por tema → Filtrar por plazo → Ordenar y desempatar](../assets/03-recorrido.svg)

`IN` acepta cualquiera de las categorías indicadas. `AND` exige también que queden hasta tres días. `ORDER BY dias ASC, id ASC` sitúa primero lo urgente y usa el identificador para desempatar.

**Antes de ejecutar:** Lee el filtro de izquierda a derecha y separa las filas descartadas por tema, por plazo y por falta de dato. Entre las que queden, decide cuál tiene el ID más bajo.

Abre una sesión de práctica nueva en SQLite. Ejecuta el bloque completo; la tabla es temporal y no necesitas datos reales.

```sql
CREATE TEMPORARY TABLE prestamos (id INTEGER PRIMARY KEY, tema TEXT, dias INTEGER);
INSERT INTO prestamos VALUES (3,'huerto',2), (1,'cocina',2), (4,'cocina',5),
  (2,'historia',1), (5,'huerto',NULL);
SELECT id, tema, dias FROM prestamos
WHERE tema IN ('cocina', 'huerto') AND dias <= 3
ORDER BY dias ASC, id ASC;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** `1 | cocina | 2`, seguido de `3 | huerto | 2`. No entra el préstamo sin plazo: `NULL <= 3` no da verdadero.

</details>

## ¿Cuándo usarlo?

Cuando necesitas listados con criterios explícitos y un orden que no cambie por casualidad. Sin `ORDER BY` no hay orden garantizado.

## Ensayo guiado

Invierte solo el desempate. Luego filtra los préstamos de cocina cuyo plazo esté entre dos y cinco días, inclusive.

### Investiga y modifica

Cambia solo ASC a DESC en el desempate; compara los IDs sin cambiar el filtro. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Préstamos del ejemplo y dos nuevos: (6,cocina,3),(7,huerto,5).

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista los IDs de cocina con hasta tres días. |
| Intermedia | Entrega los de cocina o huerto entre 2 y 5 días, con ID descendente cuando empaten. |
| Difícil | La encargada quiere un listado urgente que incluya plazos desconocidos en un informe aparte, no como cero; demuestra separación. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite; coincidieron el ejemplo y las dos consultas de la práctica. No comprobado en otros motores.

[Documentación de SQLite](https://www.sqlite.org/lang_select.html) · [Libro de consulta SQL](https://goalkicker.com/SQLBook/)

[← Anterior](02-nombra-columnas-tipos-y-null.md) · [04 · Agrupa filas y filtra grupos →](04-agrupa-y-filtra-grupos.md)
