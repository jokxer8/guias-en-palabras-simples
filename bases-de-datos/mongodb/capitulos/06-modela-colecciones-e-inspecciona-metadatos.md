# 06 · Modela colecciones e inspecciona metadatos

[← Capítulo 05](05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-agrupa-mediante-etapas.md)

## Empieza por la idea

Una biblioteca necesita mostrar el título de cada libro junto a su ubicación, pero también consulta los datos de sus autores, que pueden participar en varios libros. No todo debe guardarse de la misma manera.

## ¿Por qué?

Elegir la forma del documento según cómo se consultará evita repetir datos que cambian y facilita las lecturas de información relacionada.

## ¿Para qué?

Distinguir un documento incrustado de una referencia mediante identificador y revisar el catálogo de colecciones.

## ¿Cómo?

![Datos juntos, referencias para datos compartidos e inspección de colecciones.](../assets/06-recorrido.svg)

### Entiende las piezas antes de modelar

- Un documento incrustado es otro conjunto de campos guardado dentro del documento principal: `ubicacion: { sala: "Norte", nivel: 2 }`. Las llaves internas representan una unidad relacionada; no otra colección.
- Una referencia es un valor que identifica un documento almacenado aparte, por ejemplo `autor_id: 601`. MongoDB no impone automáticamente una clave foránea porque el campo se llame autor_id. Si cambias o eliminas el autor, debes controlar que las referencias sigan válidas.
- La notación de punto dentro de una cadena, `"ubicacion.sala"`, indica un camino hacia un campo interno. Aquí las comillas dobles son necesarias para expresar el nombre completo del camino. El operador de igualdad implícito de un filtro funciona igual que antes.
- `db.getCollectionInfos(filtro, opciones)` devuelve una lista con metadatos: datos que describen las colecciones en vez del contenido de sus documentos. `name` es el nombre, `type` distingue una colección de otros tipos como vistas; `nameOnly: true` limita esos resultados a nombre y tipo. La coma separa filtro y opciones.

### Paso 1: prepara un modelo pequeño

Verifica que estás en el motor desechable autorizado:

```javascript
use biblioteca_modelo_lab
db.getName()
show collections
```

Si autores_lab o libros_modelo_lab existen, elige nombres nuevos y ajusta cada referencia. No borres colecciones. Inserta un autor que dos libros puedan compartir; cada libro tendrá su ubicación propia.

```javascript
db.autores_lab.insertOne({ _id: 601, nombre: "Ada Sol" })
db.libros_modelo_lab.insertMany([
  { _id: 611, titulo: "Viento", autor_id: 601, ubicacion: { sala: "Norte", nivel: 2 } },
  { _id: 612, titulo: "Río", autor_id: 601, ubicacion: { sala: "Sur", nivel: 1 } }
])
```

### Paso 2: lee datos relacionados

¿Encontrarás ambos libros al pedir la sala Norte? Predice la ficha y ejecuta:

```javascript
db.libros_modelo_lab.find({ "ubicacion.sala": "Norte" })
db.autores_lab.find({ _id: 601 })
```

Se espera el libro Viento y, en la segunda consulta, Ada Sol. No se ha hecho una combinación automática: recuperamos la ubicación junto al libro y consultamos al autor por separado. Si las ubicaciones cambian independientemente por libro, ese modelo resulta natural; compartir los datos del autor evita copiar su nombre en todas las fichas. La agrupación y las combinaciones se estudian después.

### Paso 3: distingue contenido y descripción

```javascript
db.getCollectionInfos({ name: "libros_modelo_lab" }, { nameOnly: true })
```

Espera un elemento con nombre libros_modelo_lab y tipo collection; no verás los títulos de los libros. Esta lectura puede necesitar permisos específicos de listado de colecciones. Si el motor responde que no estás autorizado, detente; no aumentes tus permisos ni cambies usuarios.

Evita documentos que crecen sin límite: por ejemplo, cientos de miles de préstamos en una lista dentro de una ficha. Evalúa la cantidad de elementos y cómo cambian. MongoDB limita el tamaño de un documento BSON a 16 MiB.

## ¿Cuándo usarlo?

Incrusta información pequeña que pertenece a un solo documento y suele leerse con él. Considera referencias cuando una entidad se comparte, cambia independientemente o crece mucho. No hay una regla única: escribe primero cuáles son tus consultas habituales.

### Practica y comprueba

Diseña una ficha 613 de un nuevo libro ficticio del autor 601 en la sala Norte. Incluye un nivel y título propios. Recupera solo los de Norte y compara el número de fichas antes y después. Obtén los metadatos de autores_lab y explica por qué no devuelven el nombre Ada Sol.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md)

**Validación:** revisión documental con fuentes oficiales; ejecución en MongoDB pendiente. Los resultados son esperados.

[Modelado](https://www.mongodb.com/docs/manual/data-modeling/best-practices/) · [getCollectionInfos](https://www.mongodb.com/docs/manual/reference/method/db.getCollectionInfos/) · [Límites](https://www.mongodb.com/docs/manual/reference/limits/)

[← Capítulo 05](05-crea-condicionalmente-con-upsert-y-elimina-datos-desechables.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → Capítulo 07](07-agrupa-mediante-etapas.md)
