# 13 · Práctica fácil: consulta el catálogo

[Inicio](../README.md) · [← Anterior](12-separa-roles-privacidad-y-operacion.md) · [Índice](README.md)

Un taller ficticio necesita identificar qué piezas están por agotarse. Pondrás a prueba tus consultas sin tocar inventarios de verdad. También repasarás decisiones de almacenamiento, mantenimiento y protección.

## Recupera y prepara

Recuerda SELECT, filtro, orden y totales. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. CREATE TABLE # crea tabla local temporal; COUNT cuenta filas y SUM suma valores.

**Predice antes de ejecutar:** Una pieza con cinco unidades entra al filtro <5? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Antes de escribir

En SSMS abre una ventana de consulta nueva sobre tu base de laboratorio. `CREATE TABLE #piezas` crea una tabla temporal local a tu sesión; el símbolo `#` identifica esa clase de tabla. `nvarchar(40)` permite texto Unicode de hasta 40 pares de bytes (no siempre 40 caracteres); `int` números enteros. `INSERT INTO … VALUES` agrega los valores; N antes de las comillas conserva Unicode. `SELECT` elige las columnas, `FROM` indica la tabla, `WHERE` filtra, `<` significa menor que sin incluir el límite y `ORDER BY` ordena de menor a mayor. Comas separan columnas o filas; el punto y coma termina cada instrucción. `COUNT(*)` cuenta filas y `SUM(existencias)` suma la columna. `*` significa todas las filas dentro de COUNT.

## ¿Por qué?

No todas las piezas necesitan reposición; un filtro mal elegido puede hacer que se compre de más o se ignore una pieza.

## ¿Para qué?

Para aplicar filtros y verificar totales de un catálogo de prueba.

## ¿Cómo?

![Prepara tres piezas → Filtra existencias bajas → Comprueba listado y suma](../assets/13-practica-facil-consulta-el-catalogo.svg)

Predice la salida antes de ejecutar. Usa una sesión nueva; si el nombre temporal ya existe, abre otra ventana en vez de borrar una tabla.

```sql
CREATE TABLE #piezas (nombre nvarchar(40), existencias int);
INSERT INTO #piezas VALUES (N'cable', 8), (N'fusible', 2), (N'soporte', 4);
SELECT nombre, existencias FROM #piezas
WHERE existencias < 5 ORDER BY existencias;
SELECT COUNT(*), SUM(existencias) FROM #piezas;
```

Debes ver fusible 2 y soporte 4, en ese orden; el total es 3 filas y 14 unidades. Si el cable aparece, revisa la condición. Si faltan columnas, revisa los nombres y asegúrate de que sigues en la ventana que creó la tabla temporal.

## ¿Cuándo usarlo?

Cuando preparas un primer listado de reposición o quieres revisar si un reporte devuelve lo que pediste.

## Ensayo guiado

En otra sesión crea arandela 3, tuerca 5 y tornillo 1. Muestra las piezas con menos de 3 unidades y calcula el total. Después redacta una comprobación sencilla por cada bloque: instancia/base, tipo Unicode, alias/orden, fecha y condición, esquema y clave, combinación y resumen, JSON/XML, procedimiento, índice, transacción, respaldo y permisos. Usa el índice para recuperar lo aprendido; los temas que requieran permisos administrativos se describen, no se ejecutan aquí.

### Investiga y modifica

Cambia solo umbral a 5 inclusive y compara. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Piezas de práctica: cable 5, fusible 0, soporte 3, tornillo 8.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Lista piezas con menos de cinco unidades. |
| Intermedia | Calcula total de unidades y número de piezas distintas. |
| Difícil | Construye dos listados complementarios <5 y >=5 y prueba que no se duplica ninguna fila. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Piezas cable 5,tuerca 1,soporte 0,clavo 8: lista <5.
- **7 días:** Cuenta piezas y suma unidades.
- **30 días:** Agrupa <5 y >=5 con nuevo perno 5; verifica cinco registros sin solapamiento.

Cuando completes los capítulos 10–15, usa también la [evaluación acumulativa del módulo 3](../EVALUACIONES-POR-MODULOS.md#módulo-3). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/13-pistas.md) · [Rectifica tu solución](../practicas/13-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** revisión documental. No se ejecutaron las consultas ni se comprobó el entorno del motor; los resultados son esperados.

[SELECT T-SQL](https://learn.microsoft.com/en-us/sql/t-sql/queries/select-transact-sql) · [CREATE TABLE](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-table-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/).

[← Anterior](12-separa-roles-privacidad-y-operacion.md) · [Índice](README.md)

**Siguiente, después de practicar:** [Capítulo 14](14-practica-intermedia-reporte-de-movimientos.md).
