# 06 · Relaciona tablas sin perder filas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda clave de identificación, filtros y COUNT. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. ON establece la relación; LEFT JOIN conserva filas izquierdas aun sin pareja; COUNT(s.id) omite filas sin ID relacionado.

**Predice antes de ejecutar:** Qué sucede con el equipo Lab si la unión es interna? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## El equipo con cero también debe salir

Si una solicitud solo guarda el ID de su equipo, necesitas enlazar ambos listados para mostrar el nombre. Con `INNER JOIN` solo verás coincidencias; con `LEFT JOIN` conservarás cada equipo aunque falte su pareja.

## ¿Por qué?

El nombre de un equipo se guarda una vez. Cada solicitud guarda su identificador. Así el informe no depende de copiar el nombre correctamente.

## ¿Para qué?

Una clave primaria identifica una fila; una clave foránea apunta a esa identidad. INNER JOIN devuelve parejas que coinciden; LEFT JOIN conserva también equipos que no tienen solicitudes.

## ¿Cómo?

![Equipos y solicitudes → Cruza por el ID → Detecta equipos sin filas](../assets/06-recorrido.svg)

**Antes de ejecutar:** `ON` marca el vínculo entre los dos identificadores; `AS` permite abreviar el nombre de cada tabla. Antes de contar, imagina la fila de Lab: el nombre existe en la izquierda pero el ID de solicitud queda en `NULL`. Predice por qué `COUNT(s.id)` da cero sin quitar a Lab de la lista.

En una sesión de SQLite de práctica, prepara las tablas y sus datos; después ejecuta las dos consultas. Los nombres cortos `e` y `s` representan equipos y solicitudes.

```sql
CREATE TEMP TABLE equipos(id INTEGER PRIMARY KEY, nombre TEXT);
CREATE TEMP TABLE solicitudes(id INTEGER PRIMARY KEY, equipo_id INTEGER REFERENCES equipos(id), estado TEXT);
INSERT INTO equipos VALUES (1,'Aula'),(2,'Biblioteca'),(3,'Lab');
INSERT INTO solicitudes VALUES (10,1,'abierta'),(11,1,'cerrada'),(12,2,'cerrada');

SELECT e.nombre, s.id
FROM equipos AS e INNER JOIN solicitudes AS s ON s.equipo_id = e.id
ORDER BY e.id, s.id;

SELECT e.nombre, COUNT(s.id) AS total
FROM equipos AS e LEFT JOIN solicitudes AS s ON s.equipo_id = e.id
GROUP BY e.id, e.nombre ORDER BY e.id;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Primera consulta: Aula/10, Aula/11, Biblioteca/12. Segunda: Aula/2, Biblioteca/1, Lab/0.

</details>

## ¿Cuándo usarlo?

INNER JOIN cuando solo importan coincidencias; LEFT JOIN cuando también importa ver qué falta. Para exigir claves foráneas en SQLite habilita `PRAGMA foreign_keys = ON` por conexión antes de iniciar una transacción.

## Ensayo guiado

Cuenta solo solicitudes abiertas, sin perder los equipos con cero.

### Investiga y modifica

Coloca un filtro de estado en ON y luego en WHERE; observa si desaparecen equipos. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Añade (4,Patio) a equipos y (13,1,abierta),(14,4,cerrada) a solicitudes.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista equipos que tienen coincidencia mostrando IDs de solicitud. |
| Intermedia | Muestra total de solicitudes abiertas por equipo, incluyendo equipos sin abiertas. |
| Difícil | Compara conteos de todos los equipos con solicitudes y suma los conteos; detecta si COUNT(*) engaña en un equipo vacío. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite 3.55.0: tres comprobaciones de resultados (incluida la práctica).

[Referencia técnica](https://www.sqlite.org/lang_select.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 18, 36, 50 y 57.

[← Anterior](05-combina-conjuntos.md) · [Siguiente →](07-pregunta-si-existe-una-fila.md)
