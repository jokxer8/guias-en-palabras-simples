# 08 · Índices y planes de consulta

[← Capítulo 07](07-agrupa-mediante-etapas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Operaciones por lotes

## Empieza por la idea

Una biblioteca consulta fichas de una sala repetidamente. Un índice es parecido a un catálogo que ayuda al motor a localizar documentos, pero no cambia los documentos encontrados. Ocupa espacio y exige mantenimiento cuando cambian datos.

## ¿Por qué?

Debemos distinguir el resultado de cómo el motor lo busca. Los índices pueden reducir el trabajo de búsqueda, aunque no siempre.

## ¿Para qué?

Crear un índice sencillo y comparar el resultado y el plan antes y después.

## ¿Cómo?

![Consulta el plan, crea índice y compara métricas.](../assets/08-recorrido.svg)

### Las piezas antes del ejemplo

- `createIndex({ sala: 1 })` crea un índice ascendente por sala. El número 1 es la dirección del índice, no el número de fichas.
- `getIndexes()` lista índices existentes. El motor crea normalmente el índice de _id en una colección ordinaria.
- `find(filtro).explain("executionStats")` encadena explain al cursor mediante el punto. Los paréntesis reciben el modo y las comillas delimitan su nombre. Este modo solicita estadísticas de ejecución, no las fichas normales.
- COLLSCAN indica recorrido de colección e IXSCAN recorrido de índice; pueden aparecer anidados en árboles distintos según la versión. Una búsqueda por índice puede además leer documentos.
- nReturned cuenta resultados; totalDocsExamined documentos examinados y totalKeysExamined entradas de índice examinadas.

### Paso 1: busca antes del índice

Verifica la instancia local autorizada, base desechable y que fichas_indice_lab no exista. Cambia el nombre si existe, sin borrar nada.

```javascript
use biblioteca_indices_lab
db.getName()
show collections
```

```javascript
db.fichas_indice_lab.insertMany([
  { _id: 801, sala: "Norte", titulo: "Mapas" },
  { _id: 802, sala: "Sur", titulo: "Música" },
  { _id: 803, sala: "Norte", titulo: "Árboles" },
  { _id: 804, sala: "Oeste", titulo: "Agua" }
])
db.fichas_indice_lab.getIndexes()
db.fichas_indice_lab.find({ sala: "Norte" })
db.fichas_indice_lab.find({ sala: "Norte" }).explain("executionStats")
```

Predice los identificadores esperados: 801 y 803, sin exigir orden. Registra las tres métricas y la etapa de búsqueda.

### Paso 2: crea el índice y repite

```javascript
db.fichas_indice_lab.createIndex({ sala: 1 })
db.fichas_indice_lab.getIndexes()
db.fichas_indice_lab.find({ sala: "Norte" })
db.fichas_indice_lab.find({ sala: "Norte" }).explain("executionStats")
```

Espera un índice adicional por sala y los mismos dos documentos. No impongas valores de métricas: el optimizador puede elegir otro plan aunque exista un índice. Verifica que campo e índice coincidan antes de atribuir errores al motor.

## ¿Cuándo usarlo?

En consultas repetidas donde hay una medición representativa. No indexes indiscriminadamente y recuerda el costo de almacenamiento y escritura. Cuatro fichas no prueban una mejora de rendimiento en producción.

### Practica y comprueba

En una colección nueva de cuatro repuestos, dos de categoría cable y dos distintas, compara identificadores y métricas antes y después de crear índice por categoria. Si el plan no cambia, explica por qué eso no demuestra que el índice sea inútil.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[createIndex](https://www.mongodb.com/docs/manual/reference/method/db.collection.createIndex/) · [cursor.explain](https://www.mongodb.com/docs/manual/reference/method/cursor.explain/)

[← Capítulo 07](07-agrupa-mediante-etapas.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 09 · Operaciones por lotes
