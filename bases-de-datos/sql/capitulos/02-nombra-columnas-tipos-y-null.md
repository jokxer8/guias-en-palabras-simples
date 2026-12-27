# 02 · Nombra columnas y entiende los tipos y NULL

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda fila, columna y orden del capítulo 01. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. Las comillas preservan un código como texto; NULL señala un valor ausente, no cero.

**Predice antes de ejecutar:** Cuál fila representa cero y cuál una ausencia? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Cuándo cero y sin datos significan cosas distintas

En el inventario, cero significa que alguien anotó que no hubo revisiones. `NULL` significa que no hay un valor registrado. La consulta comprobará esta diferencia sin adivinar por qué falta el dato.

## ¿Por qué?

Para revisar el inventario necesitas separar un conteo confirmado de un dato que nadie registró. Si los mezclas, el informe puede señalar como revisado un equipo del que no sabes nada.

## ¿Para qué?

Distinguir los nombres de columnas, los tipos de datos y un valor que no está registrado.

## ¿Cómo?

![Código como texto → Conteo como entero → NULL: sin registro](../assets/02-recorrido.svg)

El dato se escribe como texto (`'007'`) y la columna `TEXT` lo conserva así; por eso no pierde sus ceros. `INTEGER` representa un conteo. `AS` cambia la etiqueta del resultado, no el nombre guardado en la tabla. En SQLite, el tipo declarado orienta el almacenamiento; una tabla ordinaria no hace obligatorio el tipo de todas las entradas.

**Antes de ejecutar:** `WHERE` decide qué filas pasan. Si escribes `WHERE revisiones = 2`, preguntas si el valor conocido es igual a dos; solo pasa el código 105. `IS NULL` busca la ausencia: no se compara con `=`. Por ejemplo, `WHERE revisiones IS NOT NULL` es la pregunta opuesta, «tiene un valor registrado?», por lo que incluye cero y otros números. En la práctica harás dos listas y contarás sus filas a mano. La función `COUNT(*)` se enseña en el capítulo 04, no es requisito de este capítulo. Mira las tres filas e identifica cuál pasará al buscar ausencias y cuál quedará fuera por tener un cero registrado.

Abre una sesión de práctica nueva en SQLite. Ejecuta el bloque completo; la tabla es temporal y no necesitas datos reales.

```sql
CREATE TEMPORARY TABLE inventario (codigo TEXT, revisiones INTEGER);
INSERT INTO inventario VALUES ('007', 0), ('042', NULL), ('105', 2);
SELECT codigo AS etiqueta, revisiones AS total_registrado
FROM inventario
WHERE revisiones IS NULL
ORDER BY codigo;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Una fila: `042 | NULL`. Algunas interfaces muestran `NULL` como una celda vacía.

</details>

## ¿Cuándo usarlo?

Cuando una ausencia cambia el sentido de una cifra. Un conteo de cero fue registrado; `NULL` no indica un conteo conocido.

## Ensayo guiado

Encuentra el código con cero revisiones. Después comprueba si `WHERE revisiones = NULL` encuentra filas.

### Investiga y modifica

Cambia solo el alias y comprueba que el nombre real de la columna no cambia. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: En inventario de práctica añade ('009',0) y ('011',NULL).

**Datos preparados para los retos (no son una solución):** abre una sesión SQLite nueva en memoria como en [Preparación desde cero](../PREPARA-TU-ENTORNO.md), donde se explican CREATE, tipos, INSERT y sus signos. Copia solo este bloque una vez. Crear e insertar por cuenta propia se aprende en el capítulo 08; aquí debes comprender los datos y escribir las consultas, no memorizar la preparación. En papel, utiliza esas mismas filas sin ejecutar nada.

<!-- datos-contraprueba:sql-02 -->
~~~sql
CREATE TEMP TABLE inventario(codigo TEXT,revisiones INTEGER);
INSERT INTO inventario VALUES ('007',0),('042',NULL),('105',2),('009',0),('011',NULL);
~~~

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Detecta los códigos con un cero confirmado; entrega una lista ordenada. |
| Intermedia | Separa los códigos sin dato de los que tienen valor; deben aparecer en dos listados excluyentes. |
| Difícil | Explica por qué comparar con = NULL no funciona y demuestra que el total de los dos grupos cubre las cinco filas sin perder ceros iniciales. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Códigos '012'/0, '010'/NULL, '003'/4: obtén códigos de cero confirmado.
- **7 días:** Con esos datos separados en dos columnas, lista valores ausentes y presentes conservando ceros iniciales del código.
- **30 días:** Un informe llama gratuitos a '010' y '012'; distingue ausencia y cero, comprueba que tres filas pertenecen exactamente a dos grupos.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite; coincidieron el ejemplo y las dos consultas de la práctica. No comprobado en otros motores.

[Documentación de SQLite](https://www.sqlite.org/datatype3.html) · [Libro de consulta SQL](https://goalkicker.com/SQLBook/)

[← Anterior](01-elige-columnas-de-una-tabla.md)

**Siguiente, después de practicar:** [Capítulo 03](03-ordena-y-filtra-resultados.md).
