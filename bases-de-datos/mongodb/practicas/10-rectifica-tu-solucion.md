# 10 · Rectifica tu solución

[Regresa al enunciado](../capitulos/10-datos-geograficos-y-motores-de-almacenamiento.md)

Modelos razonados: resultados esperados, no salidas ejecutadas del motor. No uses datos reales.

## Fácil

Documentos con Point y coordinates [5,1], [1,5], [3,1] para 10,11,12. El bloque de consulta equivalente:
```javascript
db.geo10F.find({ubicacion:{$geoWithin:{$geometry:{
 type:"Polygon",coordinates:[[[0,0],[6,0],[6,2],[0,2],[0,0]]]
}}}},{_id:1})
```
IDs 10 y 12 esperados. El 11 tiene latitud 5. Si solo aparece 11, revisa el orden al preparar los puntos; una proyección que incluya también ubicacion es una comprobación válida.

## Intermedia

Con 20,21,22 y coordenadas del enunciado, consulta:
```javascript
db.geo10I.find({ubicacion:{$geoWithin:{$geometry:{
 type:"Polygon",coordinates:[[[0,0],[2,0],[2,6],[0,6],[0,0]]]
}}}},{_id:1})
db.geo10I.createIndex({ubicacion:"2dsphere"})
db.geo10I.getIndexes()
```
Repite el mismo find: IDs 20 y 22 esperados antes/después; 21 queda al este. Verifica con getIndexes el campo y tipo; no deduzcas rapidez ni cambio físico.

## Difícil

Copia equivocada: 30/[1,4] y 31/[4,1], devuelve 31. Copia correcta: 30/[4,1] y 31/[1,4], devuelve 30. En ambas consultas reutiliza íntegro el filtro horizontal del fácil, cambiando la colección. Contar una fila en ambas no detecta el problema; cotejar identidad con el inventario sí. Corregir el orden de pares es suficiente, no cambies WiredTiger. Reintento: 40 longitud 5 latitud 1 y 41 longitud 1 latitud 5; comprueba ID40 en el mismo contorno.

## Recuperación después del intervalo

24 h: punto 41 interior, 42 exterior. 7 días: 51 interior y 52 exterior; indexar ubicacion no cambia ese conjunto. 30 días: ambas representaciones pueden devolver un punto, pero identidad correcta 61 e incorrecta 62; no basta contar.

## Contraprueba de diseño

Traza conceptual de los puntos interiores y exteriores alejados de fronteras; no es cálculo esférico ni ejecución de MongoDB. En difícil, invertir pares cambia ID 30 por 31 pero deja una sola fila; la identidad discrimina. Comparar por cantidad es insuficiente. Ambas coordenadas válidas requieren comprobar significado, no solo rango.

[Regresa al enunciado](../capitulos/10-datos-geograficos-y-motores-de-almacenamiento.md)
