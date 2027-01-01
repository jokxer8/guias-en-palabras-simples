# Rectifica tu solución · capítulo 09

[← Regresa al capítulo](../capitulos/09-servicios-factories-y-constantes.md)

Compara tu razonamiento, localiza el error y repite con datos diferentes. Anota qué cambió y por qué.

## Práctica 1

Con PUNTOS=6: 30 y 0; con PUNTOS=3: 15 y 0. El primero defectuoso da 30 en ambos módulos; el cero no diferencia nada. Detecta con 5 y factor 3, sustituye el cálculo local por puntos.total(5), repite y confirma 15 sin alterar el otro. Otra prueba: cantidad 2 con factor 3 debe dar 6.

## Práctica 2

LIMITE entrega 8; medida entrega un objeto con kg y rotulo una instancia con caja. La factory alterada produce caja/caja. Revisa el retorno de medida y restablece { unidad:'kg' }; no cambies el constructor. Contrasta ambas lecturas kg/caja y confirma que LIMITE sigue 8. Una variante que cambia solo rotulo no soluciona medida.

## Práctica 3

Tarifa 9: A=36, B=63 tanto correcto como defectuoso. Tarifa 5: correcto A=20, B=35; defectuoso A=20, B=63. B tiene regla duplicada, debe guardar importe.calcular(7). Luego A recalcula importe.calcular(1), A=5, B=35 porque son totales de ámbitos distintos. Repite con nueva tarifa 2: 8 y 14; recalcular A da 2 sin alterar 14.
