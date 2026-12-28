# Rectifica tu solución · capítulo 02

[← Vuelve al capítulo](../capitulos/02-relaciona-modulos-controladores-y-vistas.md)

Consulta después del intento; registra autonomía y conserva tu primera decisión.

## Práctica 1

Sala es el nombre del módulo sala, SalaCtrl es el controlador, turno es la propiedad. Con turno='3' se espera «Turno 3»; con turno='8', «Turno 8». Si cambias el nombre de la propiedad en vez del valor, la plantilla ya no accede al dato: comprueba que ambos nombres siguen coincidiendo. Variante válida: dibujar las dos rutas completas. Reintento: turno='6' y turno='1', mismos identificadores.

## Práctica 2

La plantilla pide mesa y la función original pone numero='5' en el ámbito. Corrige a `$scope.mesa = '5';`; deja intactos taller y MesaCtrl. Espera «Mesa 5», cambia a 9 y espera «Mesa 9». En original, numero existe pero mesa no; el síntoma esperado es que no se muestra el valor. Una comprobación de nombres detecta el error antes de cargar el sitio. Alternativa razonable en otro encargo sería cambiar la plantilla si se permitiera, pero aquí está fuera de restricción. Reintento: la plantilla pide fila y el controlador declara sitio='B'; conserva HTML y corrige para valores B y D.

## Práctica 3

A coincide: archivo → CajaCtrl → codigo='C4' → «Caja C4». B falla antes de buscar el controlador porque no hay módulo bodega; no es un campo vacío. Corrige ng-app de B a archivo. Ambas trazas predicen «Caja C4» y después «Caja T7» cambiando solo el valor. Conservar archivo era requisito, así que renombrar el registro no es alternativa válida aquí; en otro encargo se podría alinear todo a otro nombre. Revisa desde el inicio y registra ejecución pendiente. Reintento: módulo mapa, controlador VistaCtrl, propiedad punto='L1'; ficha B refiere museo, y solo existe mapa; repara y compara L1 con L9.
