# 06 · Combina filas y resume por área

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda unión y conteo de coincidencias. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. @areas y @tickets son variables de tabla; LEFT JOIN conserva área sin tickets; COUNT(t.id) no cuenta NULL.

**Predice antes de ejecutar:** Qué texto verá Archivo sin tickets? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Un área sin casos debe aparecer con cero

Archivo no tiene tickets. Si lo quitas del informe, nadie sabrá si el área está sin casos o simplemente no se incluyó. Vas a mostrarla con un cero explícito.

## ¿Por qué?

En una mesa de ayuda, el área sin solicitudes también importa. Si desaparece del informe, no sabes si es cero o si olvidaste registrarla.

## ¿Para qué?

LEFT JOIN conserva el área aunque no tenga tickets; `COUNT(t.id)` cuenta tickets reales. `CASE` etiqueta el total y HAVING puede filtrar grupos.

## ¿Cómo?

![Áreas y tickets → Conserva todas las áreas → Cuenta tickets reales](../assets/06-recorrido.svg)

**Antes de ejecutar:** `DECLARE … TABLE` prepara datos para ese lote. `LEFT JOIN` conserva las áreas; `COUNT(t.id)` cuenta los tickets y no la fila vacía del cruce. `GROUP BY` hace un resumen por área y `CASE` muestra la etiqueta correspondiente. Calcula el total de Archivo. Luego piensa qué ocurriría si usaras `COUNT(*)`.

Abre una consulta de práctica en SQL Server. Las tablas `@areas` y `@tickets` son variables locales al lote; selecciona el bloque completo al ejecutarlo. `N` preserva el texto Unicode.

```sql
DECLARE @areas TABLE (id int PRIMARY KEY, nombre nvarchar(30));
DECLARE @tickets TABLE (id int PRIMARY KEY, area_id int);
INSERT INTO @areas VALUES (1,N'Soporte'),(2,N'Operación'),(3,N'Archivo');
INSERT INTO @tickets VALUES (10,1),(11,1),(12,2);

SELECT a.nombre, COUNT(t.id) AS total,
       CASE WHEN COUNT(t.id)=0 THEN N'Sin casos' ELSE N'Con casos' END AS estado
FROM @areas AS a LEFT JOIN @tickets AS t ON t.area_id = a.id
GROUP BY a.id,a.nombre ORDER BY a.id;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Soporte/2/Con casos, Operación/1/Con casos, Archivo/0/Sin casos.

</details>

## ¿Cuándo usarlo?

Cuando resumas datos agrupados sin descartar categorías. Si necesitas consolidar orígenes de igual estructura, apila primero sus filas con UNION ALL y después calcula sus totales.

## Ensayo guiado

Devuelve solo las áreas sin casos.

### Investiga y modifica

Cambia solo INNER por LEFT y compara el área que reaparece. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Áreas 1 Soporte,2 Operación,3 Archivo,4 Calidad; tickets 10/1,11/1,12/2,13/4.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Cuenta tickets de cada área incluyendo cero. |
| Intermedia | Clasifica sin casos y con casos mediante CASE. |
| Difícil | Reconcilia total de tickets frente a suma por área y explica el error de COUNT(*) en Archivo. |

### Autoevaluación y recuperación

Registra si lo resolviste sin ayuda, con una pista, con varias o tras consultar la rectificación. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

- 24 h: resuelve el reto fácil con un dato cambiado y predice el efecto.
- 7 días: reconstruye la práctica intermedia desde una sesión vacía; explica cómo utilizaste la regla anterior.
- 30 días: repite el reto difícil con otro contexto ficticio y añade un caso límite; compara tu evidencia con los criterios, no solo con una captura.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en SQL Server pendiente.

[Referencia técnica](https://learn.microsoft.com/es-es/sql/t-sql/queries/select-group-by-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 19, 22, 33–34, 36–37, 41, 43–48, 52 y 82.

[← Anterior](05-esquemas-claves-y-numeracion.md) · [Siguiente →](07-convierte-json-y-xml-en-filas.md)
