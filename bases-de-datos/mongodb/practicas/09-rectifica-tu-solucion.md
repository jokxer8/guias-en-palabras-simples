# 09 · Rectifica tu solución

[Regresa al enunciado](../capitulos/09-operaciones-por-lotes.md)

Modelos razonados: resultados esperados, no salidas ejecutadas del motor. No uses datos reales.

## Fácil

Modelo (colección nueva):
```javascript
db.lote09F.insertOne({_id:10,sala:"rojo"})
db.lote09F.bulkWrite([
 {insertOne:{document:{_id:11,sala:"azul"}}},
 {insertOne:{document:{_id:10,sala:"verde"}}},
 {insertOne:{document:{_id:12,sala:"blanco"}}}
],{ordered:true})
```
Luego `db.lote09F.find({})`: 10/rojo y 11/azul. La tercera orden no se intenta. Si aparece 12, revisa la opción o si ya existía. Un lote escrito en una sola línea es igualmente válido si conserva esas órdenes.

## Intermedia

Modelo:
```javascript
db.lote09I.insertMany([{_id:20,sala:"Norte"},{_id:21,sala:"Sur"}])
db.lote09I.bulkWrite([
 {updateOne:{filter:{_id:20},update:{$set:{sala:"Este"}}}},
 {insertOne:{document:{_id:21,sala:"Oeste"}}},
 {insertOne:{document:{_id:22,sala:"Centro"}}}
],{ordered:false})
```
Consulta `db.lote09I.find({})`: 20/Este, 21/Sur, 22/Centro. En otra colección, repite con ordered:true: 20/Este y 21/Sur; no 22. Si 21/Oeste aparece, no respetaste la orden de inserción; reinstancia una copia limpia antes de comprobar.

## Difícil

Usa el patrón del fácil con ID inicial 30/original y la lista 31/nueva, 30/duplicada, 32/final. En ordenado con error queda 30/original y 31/nueva. La corrida de control cambia solo 30/duplicada a 33/duplicada y quedan 30/original, 31/nueva, 33/duplicada, 32/final. Si el compañero tiene razón, 31 desaparece en el primer caso; la observación discriminante es precisamente comprobar que 31 permanece. Otra prueba válida consulta por 31 inmediatamente después del error. Reintenta con 40 inicial, 41 nueva, 40 repetida, 42 final: comprueba 41 presente y 42 ausente.

## Recuperación después del intervalo

24 h: 50/ini y 51/a permanecen; 52 no se intenta. 7 días: 61/este y 62/sur permanecen, 63 aparece solo en modo libre; no reemplaza 62. 30 días: sin error quedan 70,71,72,73 en ambos modos, por lo que no distinguen la detención; coloca una repetición de 70 entre dos nuevas órdenes: la posterior solo se intenta en modo libre.

## Contraprueba de diseño

Caso difícil con error: el lote supone 31 persistente, no 32. Variante «deshacer todo» da solo 30; variante «continuar siempre» conserva 32. El caso control sin duplicado no distingue ambos modos. Se comprobó por traza manual de cada orden, no ejecución de MongoDB.

[Regresa al enunciado](../capitulos/09-operaciones-por-lotes.md)
