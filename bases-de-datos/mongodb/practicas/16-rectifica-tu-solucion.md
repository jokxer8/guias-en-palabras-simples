# 16 · Rectifica tu solución

[Regresa al enunciado](../capitulos/16-practica-intermedia-agrupacion-y-modelo.md)

Expectativas razonadas; no son salidas de un motor.

## Fácil

db.ventas.aggregate([{$group:{_id:'$zona',total:{$sum:'$unidades'},n:{$sum:1}}},{$sort:{total:-1,_id:1}}]); Este 5/1, Norte 5/2, Sur 5/2. Si cuentas solo positivos Norte queda 1; si omites desempate no garantizas el orden. Reintento: cambia 5/Este a 6, queda Este primero con 6.

## Intermedia

Autores A1/Aída y A2/Luz; libros conservan L1/A1,L2/A1,L3/A2. Una actualización del autor; la recuperación de nombre exige consulta adicional/agrupación futura según diseño, no sucede mágicamente. Si duplicas nombre, dos cambios y riesgo de inconsistencias. Reintento: Luz pasa a Luisa, solo A2 cambia.

## Difícil

Ordenado: 41 insertado, 40 duplicado, 42 no intentado. En desordenado 42 puede insertarse y hay que inspeccionar estado; no afirmar orden de ejecución. Consulta por identidad y conserva 40 original; inserta 42 si faltante bajo decisión autorizada. Reintento: lote 43/a,40/b,44/c deja 43 y no intenta 44 si ordenado.

## Recuperación después del intervalo

- 24 h: A 5/2; B 5/1.
- 7 días: Una, conservando referencias.
- 30 días: 8 guardado,9 error,10 no intentado; solo añadir faltante con comprobación.

## Contraprueba de diseño

[Comprobaciones de datos y decisiones 15–16](verificar_15_16.py). Modelo documental con datos ficticios; no ejecuta el motor ni acredita recuperación real.
