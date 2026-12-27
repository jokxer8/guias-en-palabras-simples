# 13 · Práctica fácil: consulta una estación

[Inicio](../README.md) · [← Anterior](12-distingue-disponibilidad-respaldo-y-acceso-remoto.md) · [Índice](README.md)

Ya sabes consultar, organizar datos y reconocer los límites de un entorno. Vamos a repasar con un pequeño inventario de estaciones, sin operar sobre ningún servicio real.

## Recupera y prepara

Recuerda SELECT, comparación, orden y agregados. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. COUNT(*) cuenta filas; SUM(bicicletas) suma disponibilidad, son métricas distintas.

**Predice antes de ejecutar:** Una estación vacía cuenta como fila? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

Entra en psql conectado exclusivamente a una base de práctica, en una sesión nueva. `CREATE TEMP TABLE` crea una tabla temporal que desaparece al cerrar esa sesión; `text` guarda texto e `integer` enteros. Las comas separan columnas o filas, las comillas simples rodean texto y los paréntesis agrupan definiciones o valores. `INSERT INTO … VALUES` agrega filas. `SELECT` elige columnas, `FROM` indica de qué tabla, `WHERE` filtra; `>` significa mayor que (no incluye el valor límite), `ORDER BY` ordena de menor a mayor si no se especifica otra dirección. El punto y coma termina cada sentencia. `COUNT(*)` cuenta filas y `SUM` suma valores.

## ¿Por qué?

Un reporte útil debe distinguir las estaciones vacías de las que pueden prestar bicicletas.

## ¿Para qué?

Para practicar una consulta y verificar cifras sin depender de datos existentes.

## ¿Cómo?

![Prepara tres estaciones → Filtra las disponibles → Compara listado y total](../assets/13-practica-facil-consulta-una-estacion.svg)

Antes de pegar el bloque en psql, predice qué nombres aparecerán y en qué orden. Trabaja en una sesión nueva; si la tabla temporal ya existe, abre otra sesión en lugar de modificarla.

```sql
CREATE TEMP TABLE estaciones (nombre text, bicicletas integer);
INSERT INTO estaciones VALUES ('Norte', 0), ('Plaza', 4), ('Río', 2);
SELECT nombre, bicicletas FROM estaciones
WHERE bicicletas > 0 ORDER BY bicicletas;
SELECT COUNT(*), SUM(bicicletas) FROM estaciones;
```

Las filas visibles serán Río con 2 y Plaza con 4. El total será 3 estaciones y 6 bicicletas. Si obtienes una tabla diferente, revisa los valores insertados, el filtro y el orden; no cambies a una base real para resolver una equivocación.

## ¿Cuándo usarlo?

Cuando necesitas comprobar que entiendes el filtro y los totales antes de preparar consultas mayores.

## Ensayo guiado

En otra sesión, prepara tres estaciones ficticias: Museo 1, Parque 0 y Puerto 5. Crea un listado que muestre únicamente estaciones con más de una bicicleta y calcula el total de bicicletas. Además, anota cómo comprobarías (1) la base y el rol, (2) una fecha con zona horaria, (3) la diferencia entre NULL y cero, (4) una alta con RETURNING, (5) un dato JSONB, (6) un resumen por zona, (7) un disparador, (8) exportación CSV, (9) acceso mínimo, (10) una copia recuperada y (11) la disponibilidad de otro servidor. Usa las referencias de los capítulos 01–12: no ejecutes administración ni recuperación en un entorno real.

### Investiga y modifica

Cambia solo el umbral de bicicletas y compara conteo. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Estaciones nuevas Norte 1, Plaza 5, Río 0, Este 2.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista estaciones con disponibilidad positiva ordenadas por cantidad. |
| Intermedia | Lista las de al menos dos bicicletas y calcula total global. |
| Difícil | Compara el número de estaciones incluidas y excluidas con conteo global; explica por qué total de bicicletas no es conteo de estaciones. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Estaciones Alba 0,Monte 2,Nube 4,Río 1: lista positivas ordenadas.
- **7 días:** Lista >=2 y suma todas las bicicletas.
- **30 días:** Una nota dice que hay siete estaciones; calcula conteo real y distingue suma frente a número de filas.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutaron las consultas ni se comprobó el entorno del motor; los resultados son esperados.

[SELECT](https://www.postgresql.org/docs/18/sql-select.html) · [CREATE TABLE](https://www.postgresql.org/docs/18/sql-createtable.html) · [Índice GoalKicker](https://goalkicker.com/PostgreSQLBook/).

[← Anterior](12-distingue-disponibilidad-respaldo-y-acceso-remoto.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 14](14-practica-intermedia-demanda-por-horario-y-mantenimiento.md).
