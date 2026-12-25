# 03 · Filtra documentos y proyecta campos

[← Capítulo 02](02-inserta-y-consulta-documentos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 04 · Actualiza documentos con operadores](04-actualiza-documentos-con-operadores.md)

## Empieza por la idea

Imagina que el catálogo del capítulo anterior crece a cientos de libros. Para buscar los que se pueden prestar necesitas elegir cuáles coinciden y, además, mostrar solo los campos que interesan. No tienes que borrar ni cambiar ninguna ficha para obtener una lista breve.

## ¿Por qué?

Una búsqueda restringe documentos; una proyección limita los datos que aparecen de cada documento. Confundirlas puede hacer que una consulta no encuentre lo que buscabas.

## ¿Para qué?

Combinar criterios y devolver una selección de campos, sin alterar el catálogo.

## ¿Cómo?

![El filtro elige documentos y la proyección elige campos; el catálogo permanece intacto.](../assets/03-recorrido.svg)

### Primero entiende las piezas

- En mongosh, `find(filtro, proyeccion)` admite dos documentos entre los paréntesis, separados por una coma. El primero dice qué fichas deben coincidir. El segundo dice qué campos se muestran. Si omites el segundo, se devuelven todos los campos.
- Recuerda las llaves para un documento, los dos puntos entre campo y valor, las comas entre pares y las comillas dobles para texto. En un filtro con varios campos separados por coma se deben cumplir todos.
- `$` al principio de un nombre como `$gte` distingue un operador especial de MongoDB. `$gte` significa mayor o igual que; `$lt` significa menor que. Se escriben dentro de otro documento, como valor del campo que queremos comparar. Dos criterios para un mismo campo se ponen juntos dentro de esas llaves.
- En la proyección, `1` pide incluir un campo y `0` pide excluirlo; no son los valores de los campos. MongoDB incluye `_id` por defecto: podemos excluirlo con 0 aunque usemos inclusión en los demás campos. No mezcles inclusión y exclusión de otros campos en la misma proyección.
- `use`, `db.getName()` y `show collections` confirman base y colecciones. `insertMany` recibe una lista delimitada por corchetes; cada ficha tiene un identificador único. Los puntos enlazan la base, la colección y su método.

### Paso 1: prepara tres fichas distintas

En tu mongosh de laboratorio, revisa el contexto:

```javascript
use biblioteca_lab
db.getName()
show collections
```

Si existe la colección ranking_lab, toma otra colección nueva de práctica y usa su nombre en todas las instrucciones siguientes. No borres ni reutilices datos reales.

```javascript
db.ranking_lab.insertMany([
  { _id: 301, titulo: "Rutas de papel", paginas: 80, disponible: true },
  { _id: 302, titulo: "Isla de tinta", paginas: 120, disponible: true },
  { _id: 303, titulo: "Puente de madera", paginas: 150, disponible: false }
])
```

Predice: ¿cuál tiene al menos 100 páginas y está disponible? La ficha 303 cumple la cantidad, pero no la disponibilidad.

### Paso 2: filtra y reduce los campos visibles

```javascript
db.ranking_lab.find(
  { paginas: { $gte: 100 }, disponible: true },
  { _id: 0, titulo: 1, paginas: 1 }
)
```

Se espera una ficha con titulo Isla de tinta y paginas 120. La ausencia del identificador y de disponible en esta vista no significa que fueron eliminados.

### Paso 3: cambia el criterio sin cambiar los documentos

```javascript
db.ranking_lab.find({ paginas: { $lt: 100 } }, { titulo: 1 })
db.ranking_lab.find({})
```

La primera búsqueda debe mostrar Rutas de papel con su identificador 301. La segunda debe mostrar las tres fichas completas, sin importar el orden. Si una proyección mezcla 0 y 1 para campos ordinarios recibirás un error; el identificador es la excepción. Si escribes "100" como texto en vez de 100 como número no estás haciendo la misma comparación.

## ¿Cuándo usarlo?

Para construir una lista de catálogo, una búsqueda o un informe que solo necesite algunos campos; no para eliminar información.

### Practica y comprueba

Con ranking_lab sin modificar, selecciona fichas con menos de 150 páginas y al menos 80. Muestra únicamente titulo y paginas, sin identificador. Predice qué dos fichas salen y, después, demuestra que el catálogo todavía tiene las tres.

[Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md)

**Validación:** referencias oficiales cotejadas; ejecución en MongoDB de laboratorio pendiente. Los resultados son esperados.

[find](https://www.mongodb.com/docs/manual/reference/method/db.collection.find/) · [Operadores de consulta](https://www.mongodb.com/docs/manual/reference/operator/query/)

[← Capítulo 02](02-inserta-y-consulta-documentos.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 04 · Actualiza documentos con operadores](04-actualiza-documentos-con-operadores.md)
