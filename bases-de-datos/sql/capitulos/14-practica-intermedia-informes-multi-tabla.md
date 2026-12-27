# 14 · Práctica intermedia: informes multi-tabla

[Guía](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

La biblioteca necesita conocer cuántos préstamos tiene cada lector, incluyendo a quienes no han pedido libros. Un listado de préstamos no basta: hay dos tablas y cada una responde una pregunta diferente. Vamos a relacionarlas, resumirlas y descubrir cómo un filtro puede ocultar registros sin querer.

### Antes de escribir

Recuerda el capítulo 06: `LEFT JOIN` conserva cada fila de la tabla izquierda incluso sin coincidencias. `AS l` y `AS p` asignan nombres cortos a tablas o columnas; el punto en `l.id` indica de qué tabla procede la columna. `ON l.id = p.lector_id` compara identificadores; el signo `=` compara igualdad. `AND` exige dos condiciones. `COUNT(p.id)` cuenta solo identificadores no nulos, a diferencia de `COUNT(*)`, que contaría incluso una fila de la izquierda sin préstamo. `GROUP BY` reúne por lector; `ORDER BY` fija el orden. `PRIMARY KEY` identifica una fila de forma única. Las comas separan campos y filas, las comillas simples delimitan texto, los paréntesis agrupan definiciones o argumentos y el punto y coma termina cada sentencia. Los tipos `INTEGER` y `TEXT` se enseñaron en el capítulo 08.

![Relaciona lectores → Filtra en ON → Cuenta y contrasta](../assets/14-recorrido.svg)

## Recupera y prepara

Recuerda claves, JOIN y suma de conteos. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. LEFT JOIN conserva lectores aunque no coincidan; el filtro del estado en ON conserva al lector sin coincidencia.

**Predice antes de ejecutar:** Qué lector sin préstamos debe continuar visible? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## ¿Por qué?

Si excluimos a un lector sin préstamo, el informe puede sugerir que no existe.

## ¿Para qué?

Crear un resumen que reconcilie la cantidad total de préstamos abiertos y que muestre ceros reales. No confundas una fila sin coincidencia con una fila de préstamo.

## ¿Cómo?

En una sesión SQLite nueva, crea los datos ficticios y predice qué préstamo coincide con cada lector. Después filtra los abiertos en la relación, no al final del informe.

```sql
CREATE TABLE lectores(id INTEGER PRIMARY KEY, nombre TEXT);
CREATE TABLE prestamos(id INTEGER PRIMARY KEY, lector_id INTEGER, estado TEXT);
INSERT INTO lectores VALUES (1,'Ana'),(2,'Luis'),(3,'Eva');
INSERT INTO prestamos VALUES (11,1,'abierto'),(12,1,'cerrado'),(13,2,'abierto');
SELECT l.id,l.nombre,COUNT(p.id) AS abiertos
FROM lectores AS l
LEFT JOIN prestamos AS p ON l.id=p.lector_id AND p.estado='abierto'
GROUP BY l.id,l.nombre ORDER BY l.id;
SELECT COUNT(*) FROM prestamos WHERE estado='abierto';
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

La primera consulta devuelve Ana/1, Luis/1 y Eva/0; la segunda devuelve 2. La suma de los abiertos por lector coincide con 2. Si Eva desaparece, revisa si moviste el filtro de estado a WHERE: allí se descarta la fila sin coincidencia. Si Eva figura con 1, revisa COUNT(*).

</details>

## ¿Cuándo usarlo?

Cuando se muestran clientes sin pedidos, estudiantes sin entregas o lectores sin préstamos.

## Ensayo guiado

Incorpora a Noa (ID 4) y agrega los préstamos 14/1/abierto y 15/4/cerrado. Elabora un informe de préstamos cerrados por lector. Predice las cuatro cantidades, explica por qué Luis y Eva siguen visibles y verifica que la suma coincida con el total cerrado. Haz una segunda consulta de lectores con dos o más préstamos de cualquier estado.

### Investiga y modifica

Cambia solo el estado solicitado y examina el lector que pasa a cero. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Usa lectores Ana,Luis,Eva del caso y añade Noa 4; préstamos originales más 14/4/abierto y 15/2/cerrado.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Cuenta préstamos cerrados por lector incluyendo ceros. |
| Intermedia | Identifica lectores con dos o más préstamos, sin importar estado. |
| Difícil | Contrasta total de préstamos abiertos por lector con consulta directa; detecta si el informe omite lectores sin abiertos. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Lectores 1 Ana,2 Leo,3 Eva; préstamos 10/1/abierto,11/1/cerrado,12/2/cerrado: cuenta cerrados.
- **7 días:** Identifica lectores con dos o más préstamos e incluye 3 en informe completo.
- **30 días:** Cuenta abiertos por lector y compara contra consulta directa de estado; conserva Leo y Eva con cero.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/14-pistas.md) · [Rectifica tu solución](../practicas/14-rectifica-tu-solucion.md)

**Revisión 3.0:** 57 comprobaciones nuevas para los capítulos 02–15, con Python 3 y SQLite 3.55.0 en Linux, conexiones :memory: y datos reproducidos; no cubre todas las acciones manuales ni otros motores. La prueba usó enlace API para los parámetros del capítulo 12, no la consola. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Ejecutado en SQLite 3.55.0 en memoria: 5 resultados de ejemplo y práctica comprobados. No se probaron otros motores.

[Documentación oficial](https://www.sqlite.org/lang_select.html) · [Referencia complementaria](https://www.sqlite.org/lang_aggfunc.html) · [Índice GoalKicker](https://goalkicker.com/SQLBook/).

[← Anterior](13-practica-facil-lista-prestamos.md)

**Siguiente, después de practicar:** [Capítulo 15](15-practica-avanzada-auditoria-reproducible-de-prestamos.md).
