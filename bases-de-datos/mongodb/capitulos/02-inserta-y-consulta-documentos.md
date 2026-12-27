# 02 · Inserta y consulta documentos

[← Capítulo 01](01-documentos-colecciones-y-conexion-local.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Usa mongosh conectado a un motor desechable autorizado. Confirma el nombre de base y una colección nueva antes de escribir; si no puedes confirmar, detente. Nunca emplees credenciales ni datos reales.

Sin consultar el capítulo anterior: Qué distingue base, colección y documento? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** { } crean documento, : asocia campo y valor, [] lista fichas; true/false booleanos; _id identifica documento y debe ser único; find recibe filtro.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Empieza por la idea

Ya sabes confirmar el lugar donde trabajas. Ahora una pequeña biblioteca necesita guardar dos fichas y saber cuáles están disponibles. Primero aprenderás a escribir una ficha; después, a buscar sin modificarla.

## ¿Por qué?

Guardar fichas sin poder comprobarlas deja incertidumbre: una operación puede fallar o guardar algo distinto de lo que querías.

## ¿Para qué?

Insertar dos fichas ficticias, reconocer sus identificadores y consultar una condición sencilla.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Dos fichas se insertan en una colección; una consulta devuelve solo las fichas que cumplen.](../assets/02-recorrido.svg)

</details>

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

<details>
<summary>Comprueba después de predecir</summary>

La primera ficha tiene identificador 101 y está disponible; la segunda es 102 y no lo está. Si el almacén confirma la escritura con `acknowledged: true`, los identificadores insertados deberían corresponder a 101 y 102. Al insertar en una colección nueva, MongoDB la crea automáticamente. Comprueba el resultado, no des por hecho que se guardó.

</details>

### Paso 3: busca sin modificar

```javascript
db.libros.find({})
db.libros.find({ disponible: true })
```

Primero deben aparecer dos documentos, sin depender de su orden; después solo el documento 101. Las consultas no cambian disponibilidad. Un error de clave duplicada indica que intentaste repetir un identificador existente. Usa datos nuevos y no borres lo que ya existe. Si obtienes cero resultados, comprueba el tipo del filtro: el valor lógico true no es lo mismo que el texto entre comillas "true".

## ¿Cuándo usarlo?

Al modelar catálogos pequeños o guardar datos de formularios, antes de estudiar filtros y actualizaciones más avanzadas.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Inserta dos fichas ficticias 1/Mapa/true y 2/Regla/false con disponible booleano y consulta ambas. | Inserta exactamente los IDs y estados solicitados en colección nueva; lee ambos. |
| Intermedio | En colección nueva crea tres salas _id/nombre/abierta: 1/Norte/true,2/Sur/false,3/Este/true; filtra solo true y registra conteo. | Registra las tres fichas, consulta solo estado true y coteja el total completo. |
| Difícil | En colección desechable crea 1/Mapa/true,2/Regla/false,3/Atlas/"true" (cadena) con campo disponible. Compara filtros, intenta insertar 1/Otro/false y verifica documentos que quedaron. | Compara booleano con texto, captura rechazo de ID repetido y confirma datos previos sin cambios. |

[Pistas progresivas](../practicas/02-pistas.md) · [Rectifica tus resultados](../practicas/02-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. { } crean documento, : asocia campo y valor, [] lista fichas. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

### Practica y comprueba

En otra colección nueva de la base de práctica, llamada materiales, registra tres recursos identificados con 201, 202 y 203. Solo dos estarán prestados; usa el campo prestado y valores lógicos. Predice cuáles devuelve el filtro, verifica que el total sea tres y explica la diferencia entre preguntar por true y por texto.

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md)

**Validación:** revisión documental con las referencias oficiales. Ejecución de laboratorio pendiente; los resultados son esperados, no medidos.

[insertMany](https://www.mongodb.com/docs/manual/reference/method/db.collection.insertMany/) · [find](https://www.mongodb.com/docs/manual/reference/method/db.collection.find/)

[← Capítulo 01](01-documentos-colecciones-y-conexion-local.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.
Los tres repasos usan el conjunto ficticio de 24 h como base, salvo los datos adicionales indicados en cada intervalo. Usa una copia nueva para operaciones que escriben.

- **24 h:** Dos documentos id1/disponible true, id2/false: representa filtro booleano.
- **7 días:** Añade tercero con disponible texto 'true' y compara booleano frente a texto.
- **30 días:** Intento nuevo de ID1 debe fallar; confirma ambos originales y tercero intactos.

Cuando completes los capítulos 01–04, usa también la [evaluación acumulativa del módulo 1](../evaluaciones/EVALUACIONES.md#módulo-1). Si aún no llegaste al cierre, realiza el repaso de arriba sin adelantar la solución.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente, después de practicar:** [Capítulo 03](03-filtra-documentos-y-proyecta-campos.md).
