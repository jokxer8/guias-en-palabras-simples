# 03 · Consulta con alias, orden y paginación

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](02-tipos-conversiones-y-texto-unicode.md)

## Recupera y prepara

Recuerda tipos y alias. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. VALUES forma filas de ejemplo; AS nombra columnas; OFFSET omite, FETCH NEXT limita, ORDER BY debe desempatar.

**Predice antes de ejecutar:** Dos piezas cuestan lo mismo, cuál aparece primero? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Una página de piezas que respeta el presupuesto

La primera pantalla solo tiene dos lugares. Vas a decidir qué piezas entran, en qué orden se muestran y qué parte de la lista corresponde a cada página.

## ¿Por qué?

Un catálogo necesita mostrar las piezas que cumplen el presupuesto. Si dos piezas tienen el mismo precio, usar solo ese precio para ordenar no garantiza cuál se verá primero.

## ¿Para qué?

Usa `WHERE` para elegir filas, `AS` para poner nombres legibles al resultado y `ORDER BY` con un identificador único para desempatar. `OFFSET` indica cuántas filas saltar y `FETCH NEXT` cuántas devolver.

## ¿Cómo?

![Filas de origen → filtro → orden con desempate → página](../assets/03-recorrido.svg)

**Antes de ejecutar:** `VALUES` prepara un minicatálogo de prueba en la consulta; `v` es su nombre abreviado. Aplica `WHERE` a los precios originales, ordena por precio e ID, y usa `OFFSET` y `FETCH NEXT` para leer la página. Saca del papel lo que excede 25.00 y decide cuál de las dos piezas de 12.00 tiene prioridad.

Ejecuta la consulta en SQL Server 2012 o posterior.

```sql
SELECT v.id, v.pieza AS nombre_pieza, v.precio AS precio_lista
FROM (VALUES
    (101, N'Piñón', 24.50),
    (102, N'Tuerca', 12.00),
    (103, N'Arandela', 12.00),
    (104, N'Resorte', 31.00)
) AS v(id, pieza, precio)
WHERE v.precio <= 25.00
ORDER BY precio_lista, v.id
OFFSET 0 ROWS FETCH NEXT 2 ROWS ONLY;
```

**Comprueba:** en la primera página aparecen los identificadores **102 y 103**, en ese orden. La pieza 104 no entra por precio. El alias `precio_lista` se puede usar en `ORDER BY`, pero en `WHERE` usa la columna de origen `v.precio`: ahí todavía no se ha definido el alias de la lista de selección.

## ¿Cuándo usarlo?

En listados que muestran porciones de una consulta. Un orden único resuelve empates en datos fijos; si los registros cambian entre páginas, pueden aparecer saltos o repeticiones incluso con desempate.

## Ensayo guiado

Pasa a la página 2 sin tocar el filtro ni el orden. Explica por qué solo aparece una fila, aunque solicitaste hasta dos.

### Investiga y modifica

Cambia solo desplazamiento de 0 a 2 y compara. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Datos del ejemplo más 105/Tapa/12.00.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista todas las piezas con precio de hasta 25 ordenadas por precio e ID. |
| Intermedia | Devuelve dos páginas de dos filas del mismo filtro. |
| Difícil | Compara primera y segunda página, explica por qué precio sin ID no asegura desempate y verifica que no se pierde ninguna de las cuatro filas. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Piezas 9/Tapa/15,2/Piñón/10,7/Arandela/10,4/Cable/30: hasta 25 por precio e ID.
- **7 días:** Páginas consecutivas de tamaño 2, con filtro/orden iguales.
- **30 días:** Añade 1/Eje/10 y repite; verifica que no desaparece ningún ID por empates.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../EVALUACIONES-POR-MODULOS.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental; ejecución pendiente en SQL Server.

[ORDER BY, OFFSET y FETCH en T-SQL](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-order-by-clause-transact-sql) · [Orden lógico de SELECT](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql) · [04

**Siguiente, después de practicar:** [Capítulo 04](04-variables-fechas-y-decisiones.md).
