# Rectifica tu solución · capítulo 03

[← Regresa al capítulo](../capitulos/03-reconoce-componentes-y-sus-alias.md)

Compara solo después de intentar; registra tu autonomía.

## Práctica 1

La instancia de CajaCtrl se conoce mediante caja; propiedad codigo='A5' → «A5» y codigo='Z9' → «Z9». El alias y la propiedad son constantes. Si se confundiera caja con codigo o se omitiera el prefijo, no se pediría la propiedad de esa instancia. Revisa ambas partes y repite con F3 y K6.

## Práctica 2

La plantilla usa ficha; el componente por defecto ofrece $ctrl. Agrega **controllerAs: 'ficha'** entre las opciones (separa con coma del par anterior o posterior). Así ficha.color solicita la propiedad de la instancia: Verde, luego Naranja si se cambia solo el valor. Cambiar el valor con alias discordante no lo resuelve. Una plantilla $ctrl.color sería otra vía, prohibida aquí. Reintento: alias tarjeta, propiedad texto='Sí' y después 'No', conserva plantilla tarjeta.texto.

## Práctica 3

A reconoce dos instancias de estadoMesa; inicialmente las dos Libre. B reconoce la primera, estado-sala no corresponde a ningún componente registrado en el caso. Corrige solo estado-sala a estado-mesa (apertura y cierre), obteniendo dos instancias Libre. Si la primera cambia su propiedad estado a Ocupada, la segunda sigue Libre; la plantilla de ambas continúa leyendo la propiedad local de cada instancia. No afirmes que la etiqueta desconocida causa siempre un error de inicio; simplemente no activa ese componente. Variante válida: tabla con cuatro entradas y sus estados. Reintento: componente avisoCaja, segunda etiqueta aviso-fila inexistente; corrige para dos tarjetas con «Lista» y «Revisión».
