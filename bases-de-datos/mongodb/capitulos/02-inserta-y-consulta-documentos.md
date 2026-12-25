# 02 · Inserta y consulta documentos

[← Capítulo 01](01-documentos-colecciones-y-conexion-local.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 03 · Filtra documentos y proyecta campos](03-filtra-documentos-y-proyecta-campos.md)

## Empieza por la idea

Ya sabes confirmar el lugar donde trabajas. Ahora una pequeña biblioteca necesita guardar dos fichas y saber cuáles están disponibles. Primero aprenderás a escribir una ficha; después, a buscar sin modificarla.

## ¿Por qué?

Guardar fichas sin poder comprobarlas deja incertidumbre: una operación puede fallar o guardar algo distinto de lo que querías.

## ¿Para qué?

Insertar dos fichas ficticias, reconocer sus identificadores y consultar una condición sencilla.

## ¿Cómo?

![Dos fichas se insertan en una colección; una consulta devuelve solo las fichas que cumplen.](../assets/02-recorrido.svg)

### Entiende la notación antes de usarla

- Las llaves `{ }` encierran un documento. Los dos puntos separan el nombre de un campo y su valor; la coma separa pares consecutivos. En mongosh se pueden escribir nombres sencillos sin comillas; las comillas dobles delimitan los textos. `true` y `false` son valores lógicos sin comillas, distintos de las palabras escritas como texto.
- Los corchetes `[ ]` reúnen varios documentos como una lista; las comas también separan sus elementos. `_id` es el identificador único dentro de una colección; el guion bajo es parte del nombre, no una resta. Si lo omites, el motor o cliente genera un identificador. Aquí se eligen números distintos para poder reconocerlos fácilmente.
- `db.libros` se refiere a la colección libros de la base seleccionada; cada punto permite acceder a la pieza siguiente.
- `insertMany(...)` recibe entre paréntesis la lista de documentos; guarda cada uno. `find(...)` recibe un documento de criterios, y entrega un cursor, que permite recorrer los resultados. En la consola, mongosh muestra resultados del cursor. Llaves vacías `{}` significan que no hay filtro. Un campo y valor en el filtro indican coincidencia con ese valor.
- `use`, `getName()` y `show collections` son los del capítulo anterior: comprueban contexto sin guardar fichas.

### Paso 1: asegúrate de que la colección de práctica no existe

Dentro de mongosh, en un motor desechable autorizado:

```javascript
use biblioteca_lab
db.getName()
show collections
```

Si ya existe libros, usa una base nueva de práctica autorizada, no repitas los datos en la misma colección ni elimines nada. Antes de insertar, decide cuántas fichas deberían aparecer si pides disponibilidad verdadera.

### Paso 2: guarda las fichas una sola vez

```javascript
db.libros.insertMany([
  { _id: 101, titulo: "El bosque de papel", disponible: true },
  { _id: 102, titulo: "El reloj de arena", disponible: false }
])
```

La primera ficha tiene identificador 101 y está disponible; la segunda es 102 y no lo está. Si el almacén confirma la escritura con `acknowledged: true`, los identificadores insertados deberían corresponder a 101 y 102. Al insertar en una colección nueva, MongoDB la crea automáticamente. Comprueba el resultado, no des por hecho que se guardó.

### Paso 3: busca sin modificar

```javascript
db.libros.find({})
db.libros.find({ disponible: true })
```

Primero deben aparecer dos documentos, sin depender de su orden; después solo el documento 101. Las consultas no cambian disponibilidad. Un error de clave duplicada indica que intentaste repetir un identificador existente. Usa datos nuevos y no borres lo que ya existe. Si obtienes cero resultados, comprueba el tipo del filtro: el valor lógico true no es lo mismo que el texto entre comillas "true".

## ¿Cuándo usarlo?

Al modelar catálogos pequeños o guardar datos de formularios, antes de estudiar filtros y actualizaciones más avanzadas.

### Practica y comprueba

En otra colección nueva de la base de práctica, llamada materiales, registra tres recursos identificados con 201, 202 y 203. Solo dos estarán prestados; usa el campo prestado y valores lógicos. Predice cuáles devuelve el filtro, verifica que el total sea tres y explica la diferencia entre preguntar por true y por texto.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[insertMany](https://www.mongodb.com/docs/manual/reference/method/db.collection.insertMany/) · [find](https://www.mongodb.com/docs/manual/reference/method/db.collection.find/)

[← Capítulo 01](01-documentos-colecciones-y-conexion-local.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 03 · Filtra documentos y proyecta campos](03-filtra-documentos-y-proyecta-campos.md)
