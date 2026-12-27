# 07 · Pregunta si existe una fila relacionada

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda LEFT JOIN y qué significa no encontrar coincidencia. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. EXISTS comprueba si la subconsulta devuelve alguna fila; SELECT 1 es una constante, no un ID; NOT invierte la comprobación.

**Predice antes de ejecutar:** Qué equipo tiene solicitudes pero ninguna abierta? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Una respuesta por equipo

En el capítulo anterior un equipo podía salir varias veces al unirlo con sus solicitudes. Ahora solo quieres contestar sí o no por equipo: tiene alguna solicitud abierta?

## ¿Por qué?

Para listar equipos con una solicitud abierta no necesitas repetir un equipo por cada solicitud.

## ¿Para qué?

Una subconsulta es una consulta dentro de otra. `EXISTS` pregunta si devuelve al menos una fila. `NOT EXISTS` pregunta si no devuelve ninguna.

## ¿Cómo?

![Recorre un equipo → Busca coincidencias → Conserva sí o no](../assets/07-recorrido.svg)

Sigue en la misma sesión del capítulo 06, o vuelve a crear sus datos en una sesión nueva. La consulta interior usa `e.id` de la consulta exterior. `SELECT 1` basta: aquí importa que exista una fila, no el valor que seleccionas.

**Antes de ejecutar:** La consulta exterior recorre los equipos. Para cada uno, la consulta interior comprueba que el ID coincida y que el estado sea `abierta`. `EXISTS` se cumple con una coincidencia; `NOT EXISTS` se cumple con ninguna. Decide de qué lado queda Biblioteca: tiene una solicitud, pero está cerrada.

```sql
SELECT e.nombre FROM equipos AS e
WHERE EXISTS (
  SELECT 1 FROM solicitudes AS s
  WHERE s.equipo_id = e.id AND s.estado = 'abierta'
) ORDER BY e.id;

SELECT e.nombre FROM equipos AS e
WHERE NOT EXISTS (
  SELECT 1 FROM solicitudes AS s
  WHERE s.equipo_id = e.id AND s.estado = 'abierta'
) ORDER BY e.id;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** La primera consulta devuelve Aula; la segunda devuelve Biblioteca y Lab. Biblioteca tiene una solicitud, pero no está abierta.

</details>

## ¿Cuándo usarlo?

Cuando la pregunta se responde con sí o no por fila. Si necesitas columnas de la otra tabla, vuelve a JOIN. No confundas «sin solicitudes abiertas» con «sin ninguna solicitud».

## Ensayo guiado

Busca solo los equipos que no tienen ninguna solicitud.

### Investiga y modifica

Compara ausencia de una solicitud abierta con ausencia de cualquier solicitud. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa equipos/solicitudes del capítulo 06 y añade una solicitud cerrada para Lab.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista equipos con alguna cerrada. |
| Intermedia | Lista equipos sin ninguna abierta; conserva equipos que sí tienen cerradas. |
| Difícil | Construye el informe de equipos con solicitudes abiertas y cerradas a la vez y explica por qué NOT EXISTS de abiertas no equivale a no tener solicitudes. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite 3.55.0: tres comprobaciones de resultados (incluida la práctica).

[Referencia técnica](https://www.sqlite.org/lang_expr.html#the_exists_operator) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 17 y 52.

[← Anterior](06-relaciona-tablas-sin-perder-filas.md) · [Crea y puebla tablas de práctica →](08-crea-y-puebla-tablas-de-practica.md)
