# 10 · Datos geográficos y motores de almacenamiento: panorama

[← Capítulo 09](09-operaciones-por-lotes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 11](11-conecta-una-aplicacion-y-distingue-resultados.md)

## Antes de empezar: recupera y anticipa

Una brigada ficticia quiere listar sus estaciones de atención dentro de una zona de trabajo, sin confundir puntos cercanos con puntos dentro del área. Verás cómo representar ubicación, decidir la pertenencia y distinguir el índice geográfico del motor de almacenamiento. Un mapa de papel sirve para empezar: no usaremos direcciones ni ubicaciones personales.

Recupera [filtro y proyección](03-filtra-documentos-y-proyecta-campos.md) e [índice](08-indices-y-planes-de-consulta.md): ¿qué distingue el dato de la estructura que acelera su búsqueda? Usa mongosh en laboratorio autorizado y confirma db.getName() / show collections, con nombres nuevos. Sin motor, resuelve los puntos en una cuadrícula y declara la ejecución pendiente.

## Las piezas antes de escribir código

- Longitud es la coordenada este/oeste (entre −180 y 180); latitud es norte/sur (−90 a 90). En MongoDB GeoJSON se escribe **primero longitud y luego latitud**. Por ejemplo [4,1] es longitud 4 y latitud 1.
- `{type:"Point", coordinates:[4,1]}` es un objeto GeoJSON de punto; type indica la figura y coordinates contiene el arreglo de números. Las comillas delimitan texto, las llaves propiedades, los corchetes una lista, las comas separan sus elementos.
- Un polígono es el contorno cerrado de una zona. `{type:"Polygon",coordinates:[[[0,0],[6,0],[6,2],[0,2],[0,0]]]}` tiene una lista de anillos, aquí uno; cada anillo es una lista de pares. El primer y último punto coinciden. En pequeño dibujo es una zona alargada este/oeste; MongoDB interpreta GeoJSON sobre una esfera, no una cuadrícula plana. Usamos solo puntos muy alejados del límite y zonas pequeñas, evitando ambigüedad de frontera.
- `$geoWithin` selecciona geometrías que quedan dentro de una forma; `$geometry` contiene el GeoJSON de esa forma. Se anidan como otros filtros, y la proyección `{_id:1}` solicita el identificador.
- `createIndex({ubicacion:"2dsphere"})` indica un índice geográfico esférico; no sustituye las coordenadas ni cambia las respuestas. $geoWithin puede funcionar sin índice. No exige medir rendimiento en pocos documentos.
- Un **motor de almacenamiento** organiza persistencia, caché y acceso físico. WiredTiger es el motor predeterminado de MongoDB en instalaciones actuales; no es una forma geométrica ni una colección. La configuración física es administración, no un requisito de esta consulta; no cambies motores, archivos ni configuraciones. Los motores antiguos son panorama histórico.

## Observa, predice y comprueba

Antes de abrir el resultado, registra una predicción del ejemplo y el motivo. Si no tienes el entorno indicado, traza las instrucciones sobre papel; no registres esa traza como ejecución.

En el plano de laboratorio, la estación 1 está en [4,1], la 2 en [1,4], la 3 en [5,1]. Predice pertenencia usando el polígono anterior antes de mirar el resultado. Observa primero los puntos y luego el filtro, sin necesidad de indexar todavía.

```javascript
db.geo10Lab.insertMany([
 {_id:1,ubicacion:{type:"Point",coordinates:[4,1]}},
 {_id:2,ubicacion:{type:"Point",coordinates:[1,4]}},
 {_id:3,ubicacion:{type:"Point",coordinates:[5,1]}}
])
db.geo10Lab.find({
 ubicacion:{$geoWithin:{$geometry:{
   type:"Polygon",coordinates:[[[0,0],[6,0],[6,2],[0,2],[0,0]]]
 }}}
},{_id:1})
```
<details><summary>Comprueba tu predicción antes de indexar</summary>

Los puntos esperados son 1 y 3; 2 está fuera hacia el norte. Intercambiar longitud y latitud en los puntos cambia la pertenencia. Los datos no están en el borde y el contorno se cierra.

</details>
```javascript
db.geo10Lab.createIndex({ubicacion:"2dsphere"})
db.geo10Lab.getIndexes()
db.geo10Lab.find({
 ubicacion:{$geoWithin:{$geometry:{
   type:"Polygon",coordinates:[[[0,0],[6,0],[6,2],[0,2],[0,0]]]
 }}}
},{_id:1})
```
Compara el conjunto de IDs antes y después; no impongas un orden a $geoWithin. Si no tienes motor, el dibujo sirve para razonar pero no para probar el plan de consulta.

<details><summary>Recorrido visual tras tu predicción</summary>

![Puntos longitud/latitud → Zona cerrada → IDs, no solo conteo](../assets/10-recorrido.svg)

</details>

Modifica la coordenada de la estación 2 a [2,1] en una nueva copia y predice qué ocurre. Si el motor informa geometría inválida, comprueba que los pares tienen dos números, los rangos son válidos y el anillo repite el primer par. Si devuelve 2 cuando esperabas 1, revisa el orden longitud/latitud. La rectificación se verifica repitiendo sobre datos limpios.

Usa la consulta para seleccionar puntos dentro de una zona, no para ordenar los puntos por distancia. El índice geográfico es útil cuando hay muchas consultas espaciales; el motor de almacenamiento es otra capa y no se cambia para corregir una inversión de coordenadas.

## Tres retos independientes

Trabaja con los datos ficticios de cada reto, sin reutilizar el estado de otro. Anota tu predicción antes de consultar las ayudas. Conserva el código o traza, resultado observado (si hay motor), y explicación de la decisión.

### Fácil

En geo10F prepara los puntos 10/[5,1], 11/[1,5], 12/[3,1], con el mismo contorno [0,0],[6,0],[6,2],[0,2],[0,0]. Escribe cada punto y un filtro de pertenencia que devuelva solo _id. Entrega la predicción y la consulta. Aceptación: representas longitud primero, cierras la zona e identificas las estaciones interiores sin ordenar por distancia.

### Intermedia

En geo10I usa 20/[1,4], 21/[4,1], 22/[1,5] y el contorno vertical [0,0],[2,0],[2,6],[0,6],[0,0]. Consulta antes y después del índice 2dsphere. Entrega ambos conjuntos de IDs y explica por qué un índice existente no es garantía de menor tiempo ni motor nuevo.

### Difícil

Un importador guardó dos parejas etiquetadas: 30 longitud 4 latitud 1, 31 longitud 1 latitud 4; ambos fueron escritos en orden inverso. Tienes el contorno horizontal del reto fácil. En geo10D prepara una copia con los pares invertidos y una correcta. Entrega dos consultas o trazas, identifica qué estación del inventario debería aparecer y cómo detectar la inversión aunque ambas coordenadas estén dentro de los rangos permitidos. Aclara si cambiar WiredTiger resolvería el error.

[Pistas progresivas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md)

## Cierre y seguimiento

Registra tu autonomía de 0 a 4: 0 aún no resuelvo; 1 necesito la solución; 2 varias pistas; 3 una pista; 4 sin ayuda y puedo explicar y comprobar. No es una nota sobre 100; si falta el motor, mantén la ejecución pendiente. Repite el caso si necesitaste ayuda.

- **24 h:** Puntos 41/[4,1], 42/[1,4], contorno horizontal del ejemplo: dibuja y justifica.
- **7 días:** Puntos 51/[1,3] y 52/[3,1], contorno vertical [0,0],[2,0],[2,6],[0,6],[0,0]; predice consulta con y sin índice.
- **30 días:** Inventario 61 longitud 4 latitud 1 y 62 longitud 1 latitud 4; misma zona horizontal, importación con pares invertidos. Decide qué evidencia detecta el problema aun con conteo correcto.

La [rectificación](../practicas/10-rectifica-tu-solucion.md) incluye claves de recuperación; no la abras hasta intentar. Estás en el módulo siguiente a 05–08; su [evaluación acumulativa](../evaluaciones/EVALUACIONES.md#módulo-3) se intenta después de completar el [capítulo 12](12-replica-particion-y-disponibilidad.md), no antes.

**Validación documental:** fuentes oficiales cotejadas; ejecución real en el motor pendiente. El [registro de diseño](../practicas/10-rectifica-tu-solucion.md#contraprueba-de-diseño) distingue las trazas y la contraprueba del autor de una ejecución técnica. Aprendizaje con personas no medido.

[GeoWithin](https://www.mongodb.com/docs/manual/reference/operator/query/geoWithin/) · [Índice 2dsphere](https://www.mongodb.com/docs/manual/core/indexes/index-types/geospatial/2dsphere/) · [WiredTiger](https://www.mongodb.com/docs/manual/core/wiredtiger/)

[← Capítulo 09](09-operaciones-por-lotes.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente → 11](11-conecta-una-aplicacion-y-distingue-resultados.md)
