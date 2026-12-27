# 07 · Convierte JSON y XML en filas

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda DECLARE, texto Unicode y conversión. Responde sin mirar el capítulo anterior; si necesitas refrescar una idea, vuelve a su enlace. OPENJSON con WITH define columnas y rutas; XML nodes enumera nodos y value extrae atributos; [1] elige primer valor.

**Predice antes de ejecutar:** Cuántas filas producen dos pedidos representados en ambos formatos? Escribe tu hipótesis y compárala con el ejemplo posterior. Usa únicamente una sesión de laboratorio desechable y datos inventados; si no tienes el entorno autorizado, registra el diseño como lectura, no como una ejecución.

## Dos formatos, la misma lista de pedidos

Un sistema entrega dos pedidos en JSON y otro en XML. El informe necesita las mismas dos columnas, `id` y `total`, sin importar de dónde vino la ficha.

## ¿Por qué?

Un sistema puede entregar pedidos en JSON y otro en XML. Antes de sumar, necesitas extraer los mismos campos de ambos.

## ¿Para qué?

`OPENJSON` convierte elementos JSON a filas con columnas declaradas; `nodes()` separa nodos XML y `value()` extrae un valor tipado.

## ¿Cómo?

![JSON o XML → Extrae campos → Compara las filas](../assets/07-recorrido.svg)

**Antes de ejecutar:** `DECLARE` guarda cada documento para ensayarlo. `OPENJSON` lee los elementos de la lista y su `WITH` dice qué campo y tipo usar para cada columna. En XML, `nodes()` encuentra los elementos `pedido` y `value()` extrae sus atributos con el tipo indicado. Apunta los dos pares de valores que deberían coincidir en ambos resultados.

Usa una base de práctica de SQL Server 2016 o posterior con nivel de compatibilidad 130 o superior para `OPENJSON`. Ejecuta todo como un lote. No modifiques la compatibilidad de una base compartida; verifica `SELECT compatibility_level FROM sys.databases WHERE name = DB_NAME();` si no conoces el nivel.

```sql
DECLARE @j nvarchar(max)=N'[{"id":1,"total":12},{"id":2,"total":8}]';
SELECT id,total FROM OPENJSON(@j)
WITH (id int '$.id', total decimal(8,2) '$.total') ORDER BY id;

DECLARE @x xml=N'<pedidos><pedido id="1" total="12"/><pedido id="2" total="8"/></pedidos>';
SELECT p.n.value('(@id)[1]','int') AS id,
       p.n.value('(@total)[1]','decimal(8,2)') AS total
FROM @x.nodes('/pedidos/pedido') AS p(n) ORDER BY id;
```

<details>
<summary>Contrasta después de anotar tu predicción</summary>

**Resultado esperado:** Ambas consultas muestran 1/12.00 y 2/8.00. En XML, `@total` es un atributo y `[1]` indica que se toma un solo valor.

</details>

## ¿Cuándo usarlo?

Al importar documentos de terceros o migrar una integración. Comprueba campos y tipos antes de guardar; `ISJSON` verifica la sintaxis, no que tus campos tengan todos los valores válidos.

## Ensayo guiado

Calcula el total del ejemplo JSON y compáralo con la suma esperada.

### Investiga y modifica

Cambia solo un importe en XML y compara suma con JSON. Comprueba el efecto de ese único cambio y conserva el original. Si el resultado contradice tu predicción, revisa primero conexión, datos y mensaje de error; no cambies permisos ni borres objetos para hacerlo funcionar.

## Tres prácticas independientes

Contexto y datos ficticios: Pedidos 1/5.00,2/7.00,3/8.00; prepara equivalentes JSON y XML.

**Preparación de la práctica:** si la actividad dice «usa» o «añade», reproduce primero las tablas del ejemplo en una sesión nueva. Conserva sus columnas y tipos; introduce solo las filas nuevas con el mismo patrón de INSERT del ejemplo (comillas simples para texto, números sin comillas, NULL sin comillas). Las listas separadas por barras o comas del enunciado representan datos, no SQL que se pega literalmente. Si el enunciado propone otra tabla, reutiliza la definición del ejemplo con sus nuevos nombres; si pide un diseño de papel, no ejecutes comandos.

Para cada reto, entrega la consulta, diseño o procedimiento solicitado, hipótesis previa y evidencia del resultado (o anotación «solo lectura»). Comprueba tanto los casos que cumplen como los que quedan fuera. Trabaja sin datos ni credenciales reales, y detente ante una conexión, objeto o archivo no reconocido. No consultes soluciones hasta dejar escrito tu intento.

| Nivel | Situación, objetivo y criterio de aceptación |
|---|---|
| Fácil | Extrae las tres filas desde JSON. |
| Intermedia | Extrae desde XML y compara IDs, montos y suma. |
| Difícil | Simula cambiar monto del ID2 solo en XML a 9; localiza discrepancia sin corregir fuente automáticamente. |

### Autoevaluación y recuperación

Registra tu autonomía: 0 todavía no; 1 consultando la solución; 2 con pistas; 3 sin ayuda; 4 si puedes explicar y adaptar. Falta de entorno: comprobación técnica pendiente, no un cero de aprendizaje. Explica una decisión y una causa posible de un resultado incorrecto. Si todavía no puedes justificarla, vuelve al ejemplo y repite con otra entrada.

Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Pedidos 1/3.00,2/0.00,3/7.00: construye JSON y extrae tipos.
- **7 días:** Crea XML con las mismas tres filas y coteja suma diez.
- **30 días:** XML cambia ID2 a 2.00: localiza exactamente ese ID, conserva ambas fuentes y compara totales.

Cuando completes los capítulos 05–09, usa también la [evaluación acumulativa del módulo 2](../EVALUACIONES-POR-MODULOS.md#módulo-2). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Revisión 3.0:** nuevas actividades y respuestas contrastadas por lectura editorial; no se añadieron pruebas de motor. Evaluación del aprendizaje con estudiantes pendiente.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en SQL Server pendiente.

[Referencia técnica](https://learn.microsoft.com/es-es/sql/t-sql/functions/openjson-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 26–32.

[← Anterior](06-combina-filas-y-resume-por-area.md)

**Siguiente, después de practicar:** [Capítulo 08](08-recibe-un-lote-en-un-procedimiento.md).
