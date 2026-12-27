# 09 · Edita y revierte en una transacción

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda cómo comprobar una fila antes de cambiarla. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. BEGIN agrupa operaciones; UPDATE SET modifica solo las filas de WHERE; DELETE elimina las seleccionadas y ROLLBACK deshace la transacción.

**Predice antes de ejecutar:** Después de revertir qué estado original debe reaparecer? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de empezar

Corriges el estado de un préstamo y retiras un registro de ejemplo. Antes de hacer permanente el cambio, quieres ver si afectó justo a los registros previstos. La transacción te deja comprobar y luego deshacer ambos cambios juntos.

Escribe las sentencias en el cuadro de consultas de una conexión SQLite desechable, no en la terminal de Windows ni en un archivo de datos.

### Las piezas que vas a usar

- **`BEGIN`, `ROLLBACK` y `COMMIT`.** Una transacción agrupa cambios. `BEGIN` la abre; `ROLLBACK` deshace lo que hiciste dentro y la cierra. `COMMIT` sería conservar los cambios; hoy no lo usaremos.
- **`UPDATE … SET`.** `UPDATE` elige la tabla; `SET` indica columna y valor nuevo. Aquí `=` asigna, pero en `WHERE id = 1` compara el identificador.
- **`DELETE FROM`.** Quita filas de la tabla sin quitar sus columnas. `WHERE` limita qué filas; para cambiar o quitar una sola, verifica primero el identificador. Sin `WHERE` podrías afectar todas.
- **Preparación y signos.** `CREATE TEMP TABLE` e `INSERT INTO … VALUES` crean y llenan el ejemplo aislado, como en el capítulo 08. Paréntesis agrupan, las comas separan columnas o valores, las comillas marcan texto y `;` cierra una sentencia. `SELECT … ORDER BY` comprueba las filas en orden.

## ¿Por qué?

Una consulta de verificación puede revelar que cambiaste una fila equivocada. Revisar antes de confirmar simplifica corregir el error.

## ¿Para qué?

Distinguir una edición, una eliminación y su reversión mirando el estado de la misma tabla en tres momentos.

## ¿Cómo?

![Comprueba la fila → Cambia y observa → Deshaz y vuelve a leer](../assets/09-recorrido.svg)

1. Prepara las filas en una conexión SQLite nueva. Lee la consulta previa: debe señalar el registro que esperas cambiar.
2. Abre la transacción, modifica el primer registro y elimina el segundo. Mira qué queda antes del `ROLLBACK` y qué vuelve después.

~~~sql
CREATE TEMP TABLE prestamos (
  id INTEGER PRIMARY KEY,
  estado TEXT NOT NULL
);
INSERT INTO prestamos (id, estado)
VALUES (1, 'pendiente'), (2, 'devuelto');
SELECT id, estado FROM prestamos WHERE id = 1;
BEGIN;
UPDATE prestamos SET estado = 'devuelto' WHERE id = 1;
DELETE FROM prestamos WHERE id = 2;
SELECT id, estado FROM prestamos ORDER BY id;
ROLLBACK;
SELECT id, estado FROM prestamos ORDER BY id;
~~~

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Primero `1 | pendiente`. Dentro de la transacción queda solo `1 | devuelto`. Al terminar recuperas `1 | pendiente` y `2 | devuelto`.

</details>

**Si no coincide:** Si la herramienta ya tiene una transacción abierta y `BEGIN` falla, detente y usa una conexión de práctica nueva, no una sesión que contenga otros cambios.

## ¿Cuándo usarlo?

Al comprobar actualizaciones y retiros en datos desechables. `DROP` quita la tabla y `TRUNCATE` vacía toda la tabla en motores que lo tienen, no son equivalentes a borrar una fila; SQLite no ofrece `TRUNCATE`. Las eliminaciones en cascada pueden afectar filas relacionadas; aquí no las necesitas.

## Ensayo guiado

Prueba lo contrario: cambia el préstamo 2 a «revisar» sin tocar el 1. Describe qué ves dentro de la transacción y qué deberá volver después de deshacer.

### Investiga y modifica

Cambia el ID del UPDATE y comprueba que el otro registro permanece intacto. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa una sesión nueva con los préstamos del ejemplo.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Ensaya cambiar el estado del préstamo 2 de devuelto a revisar y revierte. |
| Intermedia | Ensaya eliminar el 1 y comprueba el contenido antes y después del rollback. |
| Difícil | Ensaya cambiar a revisar el ID99, que no existe, y luego el ID1; documenta por qué una consulta que termina sin error no prueba que cambió una fila. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Préstamos 1 abierto,2 pendiente: cambia 2 a cerrado y revierte.
- **7 días:** Elimina temporalmente 1 y coteja ambos estados después del rollback.
- **30 días:** Una actualización de ID 99 termina sin error: distingue cero coincidencias de una fila modificada, luego restaura.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite 3.55.0 en memoria; cinco resultados comprobados (ejemplo y práctica). No se probó en otros motores.

[Transacciones (SQLite)](https://www.sqlite.org/lang_transaction.html) · [UPDATE (SQLite)](https://www.sqlite.org/lang_update.html) · [DELETE (SQLite)](https://www.sqlite.org/lang_delete.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/), capítulos 19,29–33,56.

[← Anterior](08-crea-y-puebla-tablas-de-practica.md)

## Comprueba el módulo 2 antes de seguir

Ya exploraste UNION, INTERSECT y EXCEPT; JOIN y conservación de equipos; EXISTS y NOT EXISTS; Tabla temporal y restricciones; BEGIN, cambios y ROLLBACK. Ahora demuestra que puedes aplicar las piezas a datos distintos. Intenta la evaluación sin pistas inicialmente; si consultas una solución, registra el nivel de ayuda y repite con datos de refuerzo.

[Resuelve la evaluación acumulativa 05–09](../EVALUACIONES-POR-MODULOS.md#módulo-2) · [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md) · [Refuerzo del módulo](05-combina-conjuntos.md) · [Continuar después: capítulo 10](10-ordena-y-detecta-duplicados.md)
