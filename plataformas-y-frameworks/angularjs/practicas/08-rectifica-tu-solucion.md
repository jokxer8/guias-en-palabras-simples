# Rectifica tu solución · capítulo 08

[← Regresa al capítulo](../capitulos/08-scope-digest-watch-enlaces-y-eventos.md)

No compares hasta entregar tu explicación.

## Práctica 1

Ensayo título: padre Caja, hijo Mostrador; este último crea una propiedad propia. Ensayo zona: padre Sur e hijo Sur, porque ficha es la misma referencia heredada. Ensayo reemplazo: padre Norte, hijo Este, porque ficha completa queda como propiedad propia. El error es asumir que toda escritura del hijo actualiza al padre; las tres trazas distinguen ambos caminos. Puedes representar identidad de objeto con flechas en vez de tabla; verifica si ambas flechas siguen apuntando al mismo objeto. Reintento: padre color='Azul', ficha={color:'Azul'}, hijo escribe color='Rojo', luego en ensayos separados edita ficha.color a Verde y reemplaza ficha por {color:'Negro'}.

## Práctica 2

Inicialización nuevo=M1, anterior=M1, conteo corregido 0, mutante 1. M2/M1: 1 frente a 2; M2 repetido: no se llama al listener, sigue 1 frente a 2; M3/M2: 2 frente a 3. Conserva la condición `if (nuevo !== anterior) { $scope.cambios = $scope.cambios + 1; }`. El fallo es contar la inicialización; el duplicado no agrega llamada al listener para esta expresión primitiva. Una variante equivalente excluye la primera llamada por otro medio, siempre que no descarte un cambio auténtico. Reintento desde T4, ciclos T5,T5,T6,T4; tabla de llamadas y conteos original/corregido.

## Práctica 3

Original: únicamente C recibe T5 (los demás quedan «sin aviso»). Sustituye $broadcast por $emit: C, A y R reciben T5; B conserva «sin aviso». En ensayo independiente T8, C/A/R reciben T8. Desde A, para T9 usa $broadcast: A y C reciben T9, R/B quedan sin aviso. El defecto es la dirección y no un registro ausente. Puedes presentar un árbol coloreado en vez de tabla siempre que marque estados locales. Reintento: desde B, envía X1 hacia R y B sin incluir A ni C; luego desde R envía X2 a todos. Indica ambos métodos y destinatarios.
