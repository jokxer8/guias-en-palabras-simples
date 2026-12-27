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

`IN` acepta cualquiera de las categorías indicadas. `AND` exige también que queden hasta tres días. `ORDER BY dias ASC, id ASC` sitúa primero lo urgente y usa el identificador para desempatar. `ASC` significa de menor a mayor; `DESC`, de mayor a menor. Si quieres plazos entre dos y cinco, escribe `dias BETWEEN 2 AND 5`. Incluye ambos extremos: 2, 3, 4 y 5 pasan si son plazos conocidos; 1 y 6 no. Es equivalente a `dias >= 2 AND dias <= 5` (mayor o igual y menor o igual); NULL queda fuera porque ninguna comparación resulta verdadera. Antes de seguir, decide qué pasaría con 2 y 5.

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

**Datos preparados para los retos (no son una solución):** abre una sesión SQLite nueva en memoria como en [Preparación desde cero](../PREPARA-TU-ENTORNO.md), donde se explican CREATE, tipos, INSERT y sus signos. Copia solo este bloque una vez. Crear e insertar por cuenta propia se aprende en el capítulo 08; aquí debes comprender los datos y escribir las consultas, no memorizar la preparación. En papel, utiliza esas mismas filas sin ejecutar nada.

<!-- datos-contraprueba:sql-03 -->
~~~sql
CREATE TEMP TABLE prestamos(id INTEGER PRIMARY KEY,tema TEXT,dias INTEGER);
INSERT INTO prestamos VALUES (3,'huerto',2),(1,'cocina',2),(4,'cocina',5),(2,'historia',1),(5,'huerto',NULL),(6,'cocina',3),(7,'huerto',5);
~~~

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista los IDs de cocina con hasta tres días. |
| Intermedia | Entrega los de cocina o huerto entre 2 y 5 días, con ID descendente cuando empaten. |
| Difícil | La encargada quiere los préstamos urgentes de cocina o huerto (hasta tres días inclusive), y los plazos desconocidos de esos temas en otro informe, no como cero; demuestra separación. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Préstamos 8/huerto/3,9/cocina/3,10/cocina/4,11/cocina/NULL,12/cocina/1: lista cocina hasta 3. Incluye ID y explica cada descarte.
- **7 días:** Lista cocina y huerto entre 3 y 4 y ordena por días y luego ID descendente; incluye los bordes.
- **30 días:** Una alerta confunde el préstamo 11 con cero días: construye lista urgente <=3 y otra separada de ausentes; confirma que el de 4 días queda fuera y que el valor interior no se pierde. Compara tu filtro con otro que usara igualdad en vez del límite inclusivo.

Si quieres ejecutar estos repasos, sin diseñar aún tablas ni insertar por tu cuenta, abre una nueva sesión de SQLite en memoria y prepara exactamente estos datos. Trabaja también sobre las filas en papel si falta el motor.

<!-- datos-contraprueba:repaso-sql-03 -->
~~~sql
CREATE TEMP TABLE prestamos(id INTEGER PRIMARY KEY,tema TEXT,dias INTEGER);
INSERT INTO prestamos VALUES(8,'huerto',3),(9,'cocina',3),(10,'cocina',4),(11,'cocina',NULL),(12,'cocina',1);
~~~

[Comprueba los repasos solo después del intento](../practicas/03-rectifica-tu-solucion.md#recuperación-espaciada).

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite; coincidieron el ejemplo y las dos consultas de la práctica. No comprobado en otros motores.

[Documentación de SQLite](https://www.sqlite.org/lang_select.html) · [Libro de consulta SQL](https://goalkicker.com/SQLBook/)

[← Anterior](02-nombra-columnas-tipos-y-null.md)

**Siguiente, después de practicar:** [Capítulo 04](04-agrupa-y-filtra-grupos.md).
