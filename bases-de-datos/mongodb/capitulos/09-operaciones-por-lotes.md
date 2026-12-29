# 09 · Operaciones por lotes

[← Capítulo 08](08-indices-y-planes-de-consulta.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 10 · Datos geográficos y motores de almacenamiento: panorama](10-datos-geograficos-y-motores-de-almacenamiento.md)

## Antes de empezar: recupera y anticipa

Una biblioteca recibe tres órdenes: ingresar un libro, cambiar la sala de otro y registrar un tercero. Enviar una lista de órdenes al motor ahorra viajes entre cliente y servidor. Pero si una falla, ¿qué ocurre con las demás? Hoy aprenderás a predecir el estado final de una colección y a distinguir un lote de una transacción (que puede agrupar cambios como una unidad).

Recuerda [inserción y _id](02-inserta-y-consulta-documentos.md), [filtros](03-filtra-documentos-y-proyecta-campos.md) y [actualización](04-actualiza-documentos-con-operadores.md): ¿pueden dos documentos de una colección ordinaria compartir _id? ¿Qué modifica $set? Necesitas mongosh y una base de laboratorio autorizada ya disponible, o una hoja de papel para representar las filas. En el cliente ejecuta db.getName() y show collections; confirma que es la base ficticia y que cada nombre de colección es nuevo. Cambia el nombre si existe; no borres ni uses datos de producción.

## Las piezas antes de escribir código

- Un **lote** agrupa operaciones de escritura en una llamada. No es por sí mismo transacción: cada escritura que ya tuvo éxito puede permanecer aunque otra falle.
- Un arreglo `[a,b]` enumera órdenes; las llaves agrupan sus propiedades, los dos puntos separan nombre y valor, la coma separa elementos. `bulkWrite(órdenes, opciones)` recibe la lista y un objeto de configuración.
- `{insertOne:{document:{_id:1,sala:"A"}}}` representa una orden, no un documento que se inserte literalmente con el campo insertOne. `updateOne` recibe `filter` y `update`, con $set como en el capítulo 04. `_id` identifica de manera única cada ficha.
- `ordered:true` pide procesar el lote en el orden dado y detener las órdenes posteriores al primer error de escritura. `ordered:false` permite que las demás órdenes independientes se intenten aunque una falle; no garantiza orden. Los valores true/false son booleanos, no cadenas.
- Una inserción con _id ya presente provoca un error de clave duplicada. `find({})` consulta todas las fichas; confirma por identificador, sin imponer orden de salida. En este ejemplo no hay órdenes que dependan de otras en modo no ordenado.

## Observa, predice y comprueba

Antes de abrir el resultado, registra una predicción del ejemplo y el motivo. Si no tienes el entorno indicado, traza las instrucciones sobre papel; no registres esa traza como ejecución.

En el caso guiado hay una ficha 1 en sala A. Las órdenes agregan 2, intentan duplicar 1 y agregan 3. ¿Se ejecutará la tercera? Escribe tu hipótesis para ambos modos. Usa colecciones distintas, nuevas y vacías. Cada bloque se ejecuta por separado en mongosh; cuando termine la llamada con error, escribe la consulta siguiente.

```javascript
db.lote09Ordenado.insertOne({_id:1,sala:"A"})
db.lote09Ordenado.bulkWrite([
  {insertOne:{document:{_id:2,sala:"B"}}},
  {insertOne:{document:{_id:1,sala:"C"}}},
  {insertOne:{document:{_id:3,sala:"D"}}}
],{ordered:true})
```
```javascript
db.lote09Ordenado.find({})
```
Repite con los mismos datos iniciales en otra colección:
```javascript
db.lote09Libre.insertOne({_id:1,sala:"A"})
db.lote09Libre.bulkWrite([
  {insertOne:{document:{_id:2,sala:"B"}}},
  {insertOne:{document:{_id:1,sala:"C"}}},
  {insertOne:{document:{_id:3,sala:"D"}}}
],{ordered:false})
```
```javascript
db.lote09Libre.find({})
```
<details><summary>Resultado esperado y explicación</summary>

Ordenado: quedan 1/A y 2/B; la duplicada falla y no llega a 3. No ordenado: permanecen 1/A, 2/B y 3/D; el error en 1 no reemplaza su contenido. Ambas llamadas informan error, por lo que inspeccionamos el estado además del mensaje. No hay promesa de orden de salida.

</details>

<details><summary>Recorrido visual tras tu predicción</summary>

![Lista de escrituras → Error intermedio → Inspecciona el estado](../assets/09-recorrido.svg)

</details>

Modifica solamente la segunda orden (cambia su _id a 4), en una colección nueva con 1/A. Predice si ambos modos ahora contienen las mismas fichas. Este caso sin error no basta para distinguir la opción; la duplicidad sí.

Si la consulta muestra 3 tras un error en modo ordenado, comprueba si la colección era nueva o si la opción fue escrita como booleano false. Si la sala de 1 cambió, revisa si usaste updateOne en lugar de insertOne. No repitas ciegamente un lote parcialmente aplicado: primero compara los identificadores actuales.

Usa lotes para escrituras relacionadas operativamente, especialmente órdenes independientes. Si una regla exige que no quede ningún cambio cuando otro falla, necesitarás un diseño transaccional; no confundas ordered con esa garantía.

## Tres retos independientes

Trabaja con los datos ficticios de cada reto, sin reutilizar el estado de otro. Anota tu predicción antes de consultar las ayudas. Conserva el código o traza, resultado observado (si hay motor), y explicación de la decisión.

### Fácil

En una colección nueva `lote09F`, inserta 10/rojo. Diseña un lote ordenado que inserte 11/azul, intente duplicar 10/verde y después inserte 12/blanco. Entrega el estado por identificador y una explicación de la tercera orden y de por qué la sala de 10 se conserva. Aceptación: identifica error, operaciones efectivamente aplicadas y las no intentadas.

### Intermedia

En `lote09I`, parte de 20/Norte y 21/Sur. Diseña un lote no ordenado con estas órdenes independientes: actualización de 20 a Este, inserción duplicada de 21/Oeste e inserción de 22/Centro. Entrega el lote, consulta final y explicación de qué queda aunque hubo error. Comprueba además en una colección nueva el mismo lote ordenado; distingue ambos estados sin exigir orden de salida.

### Difícil

En dos colecciones nuevas parte de 30/original. Un compañero afirma que un lote ordenado con inserciones 31/nueva, 30/duplicada, 32/final deshace la primera escritura automáticamente. Construye la comparación con el mismo lote sin error (cambia únicamente duplicada a 33). Entrega predicción, dos estados finales y argumento sobre la diferencia entre parar y deshacer. La prueba debe distinguir al menos un supuesto falso, no solo comprobar que el lote sin error funciona.

[Pistas progresivas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra tu autonomía de 0 a 4: 0 aún no resuelvo; 1 necesito la solución; 2 varias pistas; 3 una pista; 4 sin ayuda y puedo explicar y comprobar. No es una nota sobre 100; si falta el motor, mantén la ejecución pendiente. Repite el caso si necesitaste ayuda.

- **24 h:** Partiendo de 50/ini, lote ordenado 51/a,50/b,52/c: traza el estado sin ejecutar.
- **7 días:** Dos copias con 61/norte y 62/sur: actualiza 61 a este, inserta duplicado 62/oeste e inserta 63/centro; compara modos.
- **30 días:** Partiendo de 70/ini, lote de inserciones 71/a,72/b,73/c sin error. Diseña un solo cambio para distinguir modos; explica por qué el caso original no discrimina.

La [rectificación](../practicas/09-rectifica-tu-solucion.md) incluye claves de recuperación; no la abras hasta intentar. Estás en el módulo siguiente a 05–08; su [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-3) se intenta después de completar el [capítulo 12](12-replica-particion-y-disponibilidad.md), no antes.

**Validación documental:** fuentes oficiales cotejadas; ejecución real en el motor pendiente. El [registro de diseño](../practicas/09-rectifica-tu-solucion.md#contraprueba-de-diseño) distingue las trazas y la contraprueba del autor de una ejecución técnica. Aprendizaje con personas no medido.

[bulkWrite](https://www.mongodb.com/docs/manual/reference/method/db.collection.bulkWrite/)

[← Capítulo 08](08-indices-y-planes-de-consulta.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: 10 · Datos geográficos y motores de almacenamiento: panorama](10-datos-geograficos-y-motores-de-almacenamiento.md)
