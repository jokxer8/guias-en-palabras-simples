# 05 · Crea condicionalmente con upsert y elimina datos desechables

[← Capítulo 04](04-actualiza-documentos-con-operadores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Modela colecciones e inspecciona metadatos

## Empieza por la idea

Imagina que registras la disponibilidad de un puesto de lectura. Si la ficha existe, deseas actualizarla; si todavía no existe, deseas crearla. Más tarde retirarás una ficha ficticia que ya no necesitas.

## ¿Por qué?

Consultar y luego insertar como dos operaciones separadas puede llevar a competir por el mismo identificador. Una actualización condicional permite expresar una sola intención sin duplicar fichas.

## ¿Para qué?

Crear o modificar una ficha mediante su identificador y eliminar únicamente un registro de un ejercicio, comprobando los contadores.

## ¿Cómo?

![Busca el identificador, actualiza o crea una ficha y comprueba antes de eliminar.](../assets/05-recorrido.svg)

### Las piezas antes de escribir

- `updateOne(filtro, cambios, opciones)` añade un tercer documento entre llaves al método conocido. La segunda coma separa las opciones de los cambios.
- `{ upsert: true }` habilita la creación si no existe un documento que cumpla el filtro. Con una coincidencia, solo actualiza ese documento. `true` es un valor lógico, no texto. Si solo filtras por igualdad de `_id`, ese identificador se incorpora a la ficha creada.
- `$set` asigna campos tanto al crear como al actualizar. `$setOnInsert` asigna campos únicamente cuando la operación crea una ficha; no cambia los campos de una ficha existente. El signo dólar identifica operadores de MongoDB. Las llaves internas agrupan los campos y los dos puntos separan nombres y valores.
- `upsertedCount` informa cuántos documentos se insertaron, `upsertedId` identifica la inserción cuando existe; `matchedCount` y `modifiedCount` ya los conoces.
- `deleteOne(filtro)` elimina como máximo un documento coincidente. `deletedCount` indica cuántos desaparecieron. No equivale a archivar: la eliminación es permanente para esa colección. Nunca uses un filtro vacío ni un campo que pueda identificar varias fichas en este ejercicio.

### Paso 1: comprueba el lugar

En mongosh conectado únicamente a tu instancia desechable:

```javascript
use puestos_upsert_lab
db.getName()
show collections
```

Confirma que la base y la colección sean nuevas, de uso exclusivo de esta práctica. Si la colección puestos_lab existe, para y elige otra nueva; cambia su nombre en todas las instrucciones. No borres nada para preparar el ejemplo.

### Paso 2: crea cuando falta

```javascript
db.puestos_lab.updateOne(
  { _id: 501 },
  { $set: { disponible: true }, $setOnInsert: { sala: "Norte" } },
  { upsert: true }
)
db.puestos_lab.find({ _id: 501 })
```

Predice qué ocurrirá si no hay una ficha 501. Espera una inserción (upsertedCount 1), cero coincidencias previas y una ficha con sala Norte y disponible verdadero.

### Paso 3: modifica sin recrear

```javascript
db.puestos_lab.updateOne(
  { _id: 501 },
  { $set: { disponible: false }, $setOnInsert: { sala: "Sur" } },
  { upsert: true }
)
db.puestos_lab.find({ _id: 501 })
```

Ahora espera una coincidencia y una modificación, ninguna inserción. La sala debe seguir siendo Norte: la parte exclusiva de la inserción no actúa. Mantener el filtro por identificador único impide que confundamos fichas; ante concurrencia pueden existir conflictos de escritura que debes gestionar, no se garantiza un éxito sin errores.

### Paso 4: elimina solo tu ficha ficticia

Primero revisa que la única ficha seleccionada sea 501 y que sea de este ejercicio. Si no coincide exactamente con lo esperado, no elimines.

```javascript
db.puestos_lab.find({ _id: 501, disponible: false })
db.puestos_lab.deleteOne({ _id: 501, disponible: false })
db.puestos_lab.find({ _id: 501 })
```

Se espera deletedCount 1 y ninguna ficha 501. Si repites la eliminación, espera cero. Si el filtro no coincide, detente y revisa la ficha, no amplíes la condición para forzar el resultado.

## ¿Cuándo usarlo?

Cuando el registro de un estado debe existir aunque no se haya creado antes. Para eliminación usa identificadores inequívocos, revisión previa, autorización y una política de conservación; fuera del laboratorio no copies el borrado como receta general.

### Practica y comprueba

Crea una ficha 502 que represente un puesto de la sala Este reservado inicialmente. Actualiza su disponibilidad sin cambiar la sala aunque intentes asignar Oeste durante la inserción. Crea otra ficha 503 a tu elección. Consulta ambas; elimina exclusivamente la 502 tras comprobarla. Demuestra que 503 permanece.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[updateOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateOne/) · [deleteOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.deleteOne/)

[← Capítulo 04](04-actualiza-documentos-con-operadores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 06 · Modela colecciones e inspecciona metadatos
