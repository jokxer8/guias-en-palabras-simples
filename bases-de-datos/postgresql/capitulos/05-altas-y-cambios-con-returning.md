# 05 · Confirma altas y cambios con RETURNING

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda identificador único y columnas obligatorias. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. IDENTITY genera IDs; RETURNING devuelve filas afectadas; ROLLBACK revierte los cambios de datos, no garantiza secuencias sin huecos.

**Predice antes de ejecutar:** Qué devuelve UPDATE de un ID inexistente? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Ver la ficha editada no significa conservar el cambio

Registras un cuaderno en el estante A y ensayas moverlo al B. La pantalla puede mostrar el nuevo estante durante la prueba aunque al terminar se vuelva al A.

## ¿Por qué?

Corregir la ubicación de una entrega exige saber qué ficha se cambió.

## ¿Para qué?

Comprobar el identificador generado y la fila actualizada sin lanzar otra consulta de inmediato.

## ¿Cómo?

![Registra la entrega → Inspecciona el cambio → Comprueba el rollback](../assets/05-recorrido.svg)

**Entorno:** PostgreSQL, con psql o un editor de consultas, en una sesión de práctica. 

**Antes de ejecutar:** `IDENTITY` genera un ID al dar de alta. `RETURNING` devuelve columnas de la fila que acaba de afectar `INSERT` o `UPDATE`. `WHERE` limita la actualización a su ID. `BEGIN` inicia la prueba y `ROLLBACK` la deshace. Anota los tres estantes que esperas ver: en el alta, justo después del cambio y en la consulta final.

```sql
CREATE TEMP TABLE entregas_practica (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    articulo text NOT NULL,
    ubicacion text NOT NULL
);
INSERT INTO entregas_practica (articulo, ubicacion)
VALUES ('Cuaderno', 'estante A') RETURNING id, ubicacion;

BEGIN;
UPDATE entregas_practica SET ubicacion = 'estante B'
WHERE id = 1 RETURNING id, ubicacion;
ROLLBACK;
SELECT id, ubicacion FROM entregas_practica ORDER BY id;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** En una sesión limpia el alta devuelve (1, estante A), la sentencia de cambio (1, estante B), y la consulta final muestra (1, estante A). RETURNING no significa que la transacción se confirmó.

</details>

## ¿Cuándo usarlo?

Al practicar una corrección de una fila o una alta cuyo ID quieres comunicar al programa.

## Ensayo guiado

Ensaya el cambio con un ID que no existe, el 9. Revisa el registro original.

### Investiga y modifica

Cambia solamente ubicación de una fila dentro de transacción y revierte. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: En sesión nueva crea entregas_practica como ejemplo; inserta Lápiz/estante A y Regla/estante C.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Registra ID y ubicación devueltos por el alta. |
| Intermedia | Ensaya traslado de Regla a B y revierte; muestra antes y después. |
| Difícil | Prueba cambio a ID inexistente y explica por qué una salida vacía no prueba que se efectuó el cambio; no exijas IDs consecutivos tras fallos. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisión documental; no ejecutado en PostgreSQL.

[Referencia técnica](https://www.postgresql.org/docs/current/sql-update.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/), capítulos 8–9.

[← Anterior](04-tablas-texto-y-null.md) · [Siguiente →](06-lee-y-resume-atributos-jsonb.md)
