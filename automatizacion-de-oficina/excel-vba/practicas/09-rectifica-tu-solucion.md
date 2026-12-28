# 09 · Rectifica tu solución

[← Capítulo](../capitulos/09-formato-condicional-y-rangos-combinados.md) · [Pistas](09-pistas.md)

Consulta después de tu intento. Resultados razonados, no ejecuciones en Excel de escritorio con VBA.

## Fácil

Usa xlGreaterEqual sobre A2:A6, colores en A3,A4,A6; tras A3=2 solo A4,A6. Si usas xlGreater obtienes solo A4. Comprueba valores y regla. Reintento: 5,6,1 con umbral 5.

## Intermedia

CountA=1 en primera, no combinar; en segunda 0, se permite A1:C1.Merge. Si solo compruebas C1 pierdes la nota B1. Alternativa: no combinar ningún caso. Reintento: A1 Título, C1 Nota, B1 vacía: no combinar.

## Difícil

xlGreaterEqual,6 da A3,A4,A6; A2 cambia al cambiar su valor a 7. CountA B1:C1=1 y no combinar. La regla estricta deja solo A4 inicialmente; cambia operador y revisa rango, conserva nota. Reintento 3,4,8 con >=4, C1 ocupada: no combinar.

## Repasos individuales

- **24 h:** A3/A4; valor intacto.
- **7 días:** A3:A5 verdes; CountA=1 no combina.
- **30 días:** A2:A4; usar xlLess omite A4; comprobar 0,2,4,6. No combinar rango de datos.

La corrección no acredita autonomía por sí sola; repite con los datos nuevos indicados y compara tu traza.
