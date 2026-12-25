# 04 · Actualiza documentos con operadores

[← Capítulo 03](03-filtra-documentos-y-proyecta-campos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Crea condicionalmente con upsert y elimina datos desechables

## Empieza por la idea

La biblioteca registra un préstamo y necesita disminuir las existencias de un libro. No quiere sustituir la ficha completa ni modificar todos los libros por equivocación. Hoy vas a cambiar únicamente los campos de una ficha y a comprobar la operación.

## ¿Por qué?

Una escritura sin criterio puede modificar una ficha distinta de la prevista; repetir un incremento también cambia el resultado. Antes de escribir, observa el documento.

## ¿Para qué?

Actualizar un documento identificado, asignar un valor concreto e incrementar o reducir una cantidad existente.

## ¿Cómo?

![Consulta inicial, actualización de una ficha y lectura del resultado.](../assets/04-recorrido.svg)

### Las piezas antes de modificar

- `updateOne(filtro, cambios)` recibe dos documentos separados por coma; modifica como máximo uno que cumpla el filtro. Si varios cumplen, no des por hecho cuál se eligirá; aquí usamos `_id` único para identificarlo.
- `$set` establece el valor de un campo; si no existe, puede crear el campo. `$inc` suma una cantidad al valor numérico previo. El signo menos de `-1` indica que se suma una cantidad negativa y, por tanto, se reduce en uno. Las llaves anidadas agrupan los campos de cada operador; los dos puntos separan el campo y su valor.
- `$gte` del capítulo anterior permite exigir una cantidad mínima, además del identificador. `true` y `false` son valores lógicos sin comillas. El filtro con dos campos exige ambas condiciones.
- La respuesta de una escritura reconocida incluye `matchedCount` (documentos que coincidieron) y `modifiedCount` (documentos realmente modificados). `acknowledged` indica si se reconoció la escritura; no significa por sí solo que una ficha haya cambiado. El valor por defecto de upsert es falso: no se crea una ficha si no hay coincidencias.

### Paso 1: crea una ficha desechable

En mongosh ya conectado al entorno de laboratorio, verifica:

```javascript
use biblioteca_lab
db.getName()
show collections
```

Si prestamos_lab ya existe, utiliza otra colección nueva de práctica y ajusta su nombre en cada instrucción. No repitas una escritura sin verificar su estado.

```javascript
db.prestamos_lab.insertMany([
  { _id: 401, titulo: "Barco de papel", copias: 2, revisado: false },
  { _id: 402, titulo: "Luna de cristal", copias: 1, revisado: false }
])
db.prestamos_lab.find({ _id: 401 })
```

La ficha 401 comienza con dos copias. Predice qué cantidad tendrá tras prestar una.

### Paso 2: realiza un cambio puntual

```javascript
db.prestamos_lab.updateOne(
  { _id: 401, copias: { $gte: 1 } },
  { $inc: { copias: -1 }, $set: { revisado: true } }
)
db.prestamos_lab.find({})
```

Con la ficha inicial intacta se espera matchedCount 1 y modifiedCount 1. La ficha 401 conserva el título, queda con una copia y revisado verdadero. La 402 permanece sin cambios. Esta actualización de un documento es atómica; la condición de cantidad evita prestar cuando ya no hay existencias. No equivale a una transacción para varios documentos.

### Paso 3: prueba una condición que no se cumple

```javascript
db.prestamos_lab.updateOne(
  { _id: 401, copias: { $gte: 10 } },
  { $inc: { copias: -1 } }
)
```

Esperamos cero coincidencias, cero modificaciones y ninguna ficha nueva. Si la cantidad fuera texto o nula, el operador de incremento puede fallar; revisa el tipo antes de escribir. No uses un filtro vacío para este ejercicio. Repetir el Paso 2 sí puede volver a reducir existencias; no lo uses como una comprobación. Para verificar, basta `find`.

## ¿Cuándo usarlo?

En inventarios, registros de disponibilidad y cambios de estado. Un incremento tiene efectos acumulativos; solo debes ejecutarlo cuando tienes una operación nueva que registrar.

### Practica y comprueba

Con la colección del ejemplo tal como quedó al terminar, marca la ficha 402 como revisada sin cambiar la cantidad. Hazlo una vez y luego repite esa asignación para comparar contadores. Verifica que la ficha 401 sigue con una copia y la 402 también.

[Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md)

**Validación:** referencias oficiales cotejadas; ejecución en MongoDB de laboratorio pendiente. Los resultados son esperados.

[updateOne](https://www.mongodb.com/docs/manual/reference/method/db.collection.updateOne/) · [$set](https://www.mongodb.com/docs/manual/reference/operator/update/set/) · [$inc](https://www.mongodb.com/docs/manual/reference/operator/update/inc/)

[← Capítulo 03](03-filtra-documentos-y-proyecta-campos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 05 · Crea condicionalmente con upsert y elimina datos desechables
