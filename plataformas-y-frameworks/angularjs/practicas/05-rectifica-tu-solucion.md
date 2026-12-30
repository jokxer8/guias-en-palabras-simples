# Rectifica tu solución · capítulo 05

[← Regresa al capítulo](../capitulos/05-clases-estilos-opciones-y-plantillas.md)

Compara después de intentar; registra autonomía.

## Práctica 1

Los tres conservan el texto Entrega. A: sin resalte, 16px; B: resalte, 16px; C: resalte, 20px. Sustituir por ng-if retira el párrafo en A: no conserva la presencia requerida. Si suponías que urgente decide el tamaño, contrasta A y B. Reintento: urgente=false y 20px frente a true y 20px.

## Práctica 2

En el original, tras elegir M1/M2 los pares elegida/nota son M1/M1 y M1/M2. En el reparado, con ng-model="agenda.elegida", son M1/Revisar y M2/Revisar. La colección conserva M1/M2 en ambos; el segundo ensayo revela que la ficha original no sigue la selección. No cambies la ficha para ocultar la modificación indebida. Reintento: opciones N1/N2, elegida=N1, nota='Pendiente'; comprueba las dos selecciones.

## Práctica 3

Original muestra Resumen en ambos estados, contenedor sin resalte en Patio/falso y con resalte en Aula/verdadero. Cambia ng-include a "'detalle.html'": se espera Patio sin resalte y Aula con resalte. El id no registrado no acredita contenido local y no debe probarse mediante solicitudes. Cambiar la clase o escribir Patio fijo no resolvería los dos casos. Reintento: plantillas corta.html con texto fijo y larga.html con panel.nota; nota Norte/falso y Sur/verdadero.
