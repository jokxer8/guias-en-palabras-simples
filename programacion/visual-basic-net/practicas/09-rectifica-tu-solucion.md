# 09 · Rectifica tu solución

[← Capítulo](../capitulos/09-genericos-y-linq.md) · [Pistas](09-pistas.md)

Consulta después de tu intento. Resultados razonados, no ejecuciones en SDK .NET para Visual Basic.

## Fácil

Usa List(Of Integer), From caja In cajas Where caja >= 4 Select caja. Se esperan 4 y 7, origen 4. Con = 4 pierde 7. Reintento: 4, 6, 1 → 4, 6.

## Intermedia

List(Of String) From {"A","B","A","C","B"}; Where turno = "B" Select turno. Sale B,B; origen 5. Una selección que solo conserva una B confunde registros con categorías. Reintento: B,A,B,B → B,B,B.

## Difícil

Where dato >= 4 AndAlso dato <= 7 Select dato. Sale 4,6,6,7, origen 6. El resultado 4,7 es compatible con una condición de igualdad en vez de rango; contrasta 6. Otra solución: For Each e If. Reintento: 3,5,8,7,4 → 5,7,4.

## Repasos individuales

- **24 h:** 3,5,3; cinco entradas. Igualdad pierde 5.
- **7 días:** A,A; 2 apariciones, 4 originales.
- **30 días:** 2,3; cero no cumple >0. Prueba 0,1,3,4 antes y después.

La corrección no acredita autonomía por sí sola; repite con los datos nuevos indicados y compara tu traza.
