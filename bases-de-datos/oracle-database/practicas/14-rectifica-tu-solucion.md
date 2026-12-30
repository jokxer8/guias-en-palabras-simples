# 14 · Rectifica tu solución

[Regresa al enunciado](../capitulos/14-diccionario-indices-planes-y-particiones.md)

Expectativas razonadas; no son salidas de un motor. Contrasta antes de abrir el siguiente reto.

## Fácil

SELECT index_name, table_name FROM user_indexes WHERE table_name = 'INVENTARIO'; resultado real pendiente. Si filtras por index_name, no responde a la pregunta por tabla. Reintenta con PEDIDOS.

## Intermedia

A:0,49; B:50,99; ID=50 en B. ID=100 no está cubierto por los rangos dados. Variante 48,50,51: A48; B50,51.

## Difícil

Falta 22, sobra 23. Revisar mismos datos, filtros y contexto antes de atribuir diferencia a índice; un índice no debe alterar filas lógicas. Plan estimado no prueba tiempos; medir ejecución comparable en entorno aislado. Variante: ambos devuelven 21,22 y no hay tiempos: identidad correcta, mejora de tiempo no acreditada.

## Recuperación después del intervalo

- 24 h: USER_INDEXES.
- 7 días: 19 A; 20 B.
- 30 días: No; resultado lógico difiere y tiempos no acreditados.

## Contraprueba de diseño

[Verificador de diseño compartido 13–14](verificar_13_14.py). Es un modelo de decisiones y datos ficticios, no ejecuta el motor. La comprobación positiva, el cambio de regla y su restauración deben distinguirse de una prueba del servicio real.
