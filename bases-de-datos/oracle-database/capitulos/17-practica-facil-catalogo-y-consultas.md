# 17 · Práctica fácil: catálogo y consultas

[← Capítulo 16](16-data-pump-y-recuperacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 18 →](18-practica-intermedia-reglas-y-plsql.md)

## Antes de empezar: recupera y anticipa

Un almacén de materiales quiere saber qué fichas tienen existencias verificadas. Una cantidad cero no es igual a una cantidad desconocida. Recupera [NULL](03-fechas-texto-y-null.md), [consultas combinadas](05-combinaciones-paginacion-y-cte.md) y [funciones](06-funciones-estadisticas-y-ventanas.md). Entrena filtros, orden y resumen con datos preparados; no hace falta crear tablas.

## Las piezas antes de escribir código

- SELECT elige columnas; FROM señala los datos; WHERE admite filas que cumplen la condición. >= incluye el límite; IS NULL reconoce ausencia. No compares NULL con =. ORDER BY cantidad DESC, id ASC ordena por cantidad y desempata por ID.
- COUNT(*) cuenta filas y COUNT(cantidad) cuenta valores no nulos; SUM(cantidad) ignora nulos, no los convierte en datos confirmados. GROUP BY reúne filas por clave.
- La preparación auxiliar es una CTE con WITH, como en 05: SELECT desde dual fabrica una fila; UNION ALL agrega las demás sin eliminar repetidos. CAST(NULL AS NUMBER) tipa la ausencia. Cada reto aporta su tabla completa; para ejecutar fabrica las filas con el mismo patrón.

## Observa, predice y comprueba

Datos de muestra: ID/área/cantidad 3/Norte/5,1/Sur/5,2/Sur/0,4/Norte/NULL. Predice qué IDs devuelve cantidad >= 5 con desempate ascendente. Predice también los dos contadores para Norte.

```sql
WITH catalogo AS (
 SELECT 3 id, 'Norte' area, 5 cantidad FROM dual
 UNION ALL SELECT 1, 'Sur', 5 FROM dual
 UNION ALL SELECT 2, 'Sur', 0 FROM dual
 UNION ALL SELECT 4, 'Norte', CAST(NULL AS NUMBER) FROM dual
)
SELECT id, cantidad FROM catalogo
WHERE cantidad >= 5 ORDER BY cantidad DESC, id ASC;
```

<details><summary>Resultado esperado y explicación</summary>

IDs 1,3. Para Norte COUNT(*)=2, COUNT(cantidad)=1. Con >5 desaparecen los dos casos de igualdad; sin orden por ID no garantizas el desempate. Cero es un dato registrado y NULL no lo es.

</details>

<details><summary>Mapa visual después de tu predicción</summary>

![Filtra filas → Ordena empates → Distingue ausencia](../assets/17-recorrido.svg)

</details>

## Tres retos independientes

Registra predicción, razonamiento, resultado y criterios de aceptación antes de abrir las pistas o la rectificación. Utiliza datos ficticios únicamente; una traza conceptual no equivale a ejecutar el motor.

### Fácil

Fichas ID/cantidad 9/4,5/5,3/5,8/7,2/NULL,6/0. Consulta las que tienen cantidad >=5 y ordena descendente por cantidad y ascendente por ID. Entrega consulta y predicción con IDs. Aceptación: inferior, igualdad, superior, empate y ausencia.

### Intermedia

Fichas zona/cantidad: Este/0,Este/NULL,Este/8,Oeste/4,Oeste/4. Agrupa por zona y entrega COUNT(*), COUNT(cantidad), SUM(cantidad), orden zona ascendente. Explica qué conteo mide registros confirmados.

### Difícil

Catálogo ID/descripción 1/Papel,2/Tinta,3/Cartón; pedidos producto/cantidad 1/2,1/3,2/0. Usa unión externa izquierda desde catálogo hacia pedidos para conservar artículos sin pedido; resume por ID con COUNT(p.producto) y SUM(p.cantidad). Como en 05, explica ON y las columnas de cada alias. Bloque auxiliar completo (termina con tu consulta; no lo ejecutes solo):

```sql
WITH catalogo AS (
 SELECT 1 id, 'Papel' descripcion FROM dual
 UNION ALL SELECT 2, 'Tinta' FROM dual
 UNION ALL SELECT 3, 'Cartón' FROM dual
), pedidos AS (
 SELECT 1 producto, 2 cantidad FROM dual
 UNION ALL SELECT 1, 3 FROM dual
 UNION ALL SELECT 2, 0 FROM dual
)
```

La coma entre las dos definiciones permite preparar dos conjuntos auxiliares dentro de WITH. LEFT JOIN conserva el catálogo; ON relaciona identificadores. El nombre c o p a continuación de una fuente crea su alias para distinguir columnas. Aceptación: distingue sin pedido, pedido de cero, varios pedidos.

[Pistas progresivas](../practicas/17-pistas.md) · [Rectifica tu solución](../practicas/17-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra autonomía 0–4: 0 todavía no, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. No es una nota acumulativa ni acredita dominio de producción.

- **24 h:** ID 4/5, 1/5, 6/6; >=5 orden cantidad DESC,ID ASC.
- **7 días:** valores NULL,0,3,3; calcula contadores y suma.
- **30 días:** catálogo A y B, pedido A/0; qué conserva unión externa?

Consulta las claves de recuperación después del intervalo. Repite los retos sin ayuda antes de decidir si avanzas.

**Validación documental:** referencias revisadas; motor pendiente. [Contraprueba de diseño](../practicas/17-rectifica-tu-solucion.md#contraprueba-de-diseño).

[SELECT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/SELECT.html) · [COUNT](https://docs.oracle.com/en/database/oracle/oracle-database/26/sqlrf/COUNT.html)

[← Capítulo 16](16-data-pump-y-recuperacion.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Capítulo 18 →](18-practica-intermedia-reglas-y-plsql.md)
