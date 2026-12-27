# 07 · Agrupa mediante etapas

[← Capítulo 06](06-modela-colecciones-e-inspecciona-metadatos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-indices-y-planes-de-consulta.md)

## Empieza por la idea

La cafetería registra pedidos, incluidos cancelados. Queremos saber cuánto ingresó por bebida y cuántos pedidos pagados hubo.

## ¿Por qué?

Filtrar no basta para sumar varios documentos. Dividir una consulta en etapas permite comprobar qué sale de cada transformación.

## ¿Para qué?

Crear una agregación de lectura, distinguir selección de agrupación y ordenar los resultados sin cambiar pedidos.

## ¿Cómo?

![Filtra pedidos pagados, agrupa por bebida y ordena los totales.](../assets/07-recorrido.svg)

### Las piezas antes del ejemplo

- Una tubería de agregación es una lista ordenada de etapas. El método `aggregate([...])` recibe esa lista entre corchetes; una coma separa etapas escritas entre llaves.
- `$match` decide qué documentos pasan, con filtros como los del capítulo 03. El signo dólar identifica un operador.
- `$group` reúne documentos por una clave. Dentro de esa etapa `_id: "$bebida"` indica que el valor del campo bebida será la clave del grupo y no el identificador original. Las comillas encierran la expresión de camino; el dólar al principio señala el campo.
- `total: { $sum: "$importe" }` crea el campo total de salida y suma importes numéricos. `pedidos: { $sum: 1 }` suma uno por documento, para contarlos.
- `$sort: { total: -1, _id: 1 }` ordena del mayor al menor por total; desempata por nombre ascendente. El signo menos indica dirección, no una resta.
- Estas etapas no escriben datos. Otras, como `$out` y `$merge`, pueden escribir y quedan fuera del ejercicio.

### Paso 1: prepara datos ficticios

En mongosh y una instancia local autorizada, selecciona una base desechable. Verifica que pedidos_resumen_lab no exista; si existe, elige otro nombre y cambia todas las referencias. No borres nada.

```javascript
use cafeteria_resumen_lab
db.getName()
show collections
```

```javascript
db.pedidos_resumen_lab.insertMany([
  { _id: 701, bebida: "Café", importe: 50, estado: "pagado" },
  { _id: 702, bebida: "Té", importe: 30, estado: "pagado" },
  { _id: 703, bebida: "Café", importe: 60, estado: "pagado" },
  { _id: 704, bebida: "Té", importe: 30, estado: "cancelado" }
])
```

### Paso 2: comprueba cada transformación

Predice cuántos pedidos pagados pasan. Ejecuta primero el filtro:

```javascript
db.pedidos_resumen_lab.aggregate([
  { $match: { estado: "pagado" } }
])
```

Se esperan tres documentos. Luego agrupa y ordena:

```javascript
db.pedidos_resumen_lab.aggregate([
  { $match: { estado: "pagado" } },
  { $group: { _id: "$bebida", total: { $sum: "$importe" }, pedidos: { $sum: 1 } } },
  { $sort: { total: -1, _id: 1 } }
])
```

| _id | total | pedidos |
|---|---:|---:|
| Café | 110 | 2 |
| Té | 30 | 1 |

Si omites el dólar dentro de "$bebida", agrupas por texto constante y no por el campo. Después de agrupar ya no existen los campos originales no conservados.

## ¿Cuándo usarlo?

Para indicadores y totales por categoría. Si solo quieres documentos individuales, find puede bastar. Comprueba números pequeños antes de calcular sobre muchos datos.

### Practica y comprueba

En otra colección nueva, simula cuatro préstamos: sala Norte, 2 y 3 libros devueltos; sala Sur, 4 libros devueltos y 7 pendientes. Obtén total de libros devueltos y cantidad de registros por sala, ordenados de menor a mayor por total. Predice ambos resultados.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[Aggregation pipeline](https://www.mongodb.com/docs/manual/core/aggregation-pipeline/) · [$group](https://www.mongodb.com/docs/manual/reference/operator/aggregation/group/)

[← Capítulo 06](06-modela-colecciones-e-inspecciona-metadatos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 08](08-indices-y-planes-de-consulta.md)
