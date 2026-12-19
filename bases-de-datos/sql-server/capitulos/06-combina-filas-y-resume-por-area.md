# 06 · Combina filas y resume por área

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Un área sin casos debe aparecer con cero

Archivo no tiene tickets. Si lo quitas del informe, nadie sabrá si el área está sin casos o simplemente no se incluyó. Vas a mostrarla con un cero explícito.

## ¿Por qué?

En una mesa de ayuda, el área sin solicitudes también importa. Si desaparece del informe, no sabes si es cero o si olvidaste registrarla.

## ¿Para qué?

LEFT JOIN conserva el área aunque no tenga tickets; `COUNT(t.id)` cuenta tickets reales. `CASE` etiqueta el total y HAVING puede filtrar grupos.

## ¿Cómo?

![Áreas y tickets → Conserva todas las áreas → Cuenta tickets reales](../assets/06-recorrido.svg)

Abre una consulta de práctica en SQL Server. Las tablas `@areas` y `@tickets` son variables locales al lote; selecciona el bloque completo al ejecutarlo. `N` preserva el texto Unicode.

**Antes de ejecutar:** `DECLARE … TABLE` prepara datos para ese lote. `LEFT JOIN` conserva las áreas; `COUNT(t.id)` cuenta los tickets y no la fila vacía del cruce. `GROUP BY` hace un resumen por área y `CASE` muestra la etiqueta correspondiente. Antes de ejecutar, calcula el total de Archivo. Luego piensa qué ocurriría si usaras `COUNT(*)`.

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

**Resultado esperado:** Soporte/2/Con casos, Operación/1/Con casos, Archivo/0/Sin casos.

## ¿Cuándo usarlo?

Cuando resumas datos agrupados sin descartar categorías. Si necesitas consolidar orígenes de igual estructura, apila primero sus filas con UNION ALL y después calcula sus totales.

## Practica y comprueba

Devuelve solo las áreas sin casos.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en SQL Server pendiente.

[Referencia técnica](https://learn.microsoft.com/es-es/sql/t-sql/queries/select-group-by-transact-sql) · [Índice GoalKicker](https://goalkicker.com/MicrosoftSQLServerBook/), capítulos 19, 22, 33–34, 36–37, 41, 43–48, 52 y 82.

[← Anterior](05-esquemas-claves-y-numeracion.md) · [Siguiente →](07-convierte-json-y-xml-en-filas.md)
