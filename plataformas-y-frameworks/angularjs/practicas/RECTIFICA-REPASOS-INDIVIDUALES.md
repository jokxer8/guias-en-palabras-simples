# Rectifica repasos individuales

<a id="capitulo-01"></a>

## Capítulo 01

[Regresa al capítulo 01](../capitulos/01-reconoce-angularjs-y-el-legado.md).

- 24 h: A indicio, versión pendiente; B versión histórica 1.6.0 documentada; ni una ni otra prueba seguridad.
- 7 días: conserva la copia autorizada del legado 1.8.3 para lectura y migración; nuevo público no AngularJS.
- 30 días: «seguridad no verificada»; pide inventario y documentación sin arrancarlo. Función aparente no equivale a seguridad.

<a id="capitulo-02"></a>

## Capítulo 02

[Regresa al capítulo 02](../capitulos/02-relaciona-modulos-controladores-y-vistas.md).

- 24 h: «Puesto R2» y «Puesto R8»; feria, FeriaCtrl y puesto no cambian.
- 7 días: `$scope.color = 'Azul';` y luego Verde (si cambias la asignación existente); predice el valor en la plantilla para ambas variantes.
- 30 días: llamar a module con lista vacía crea/reemplaza módulo; se pierde la inscripción de AvisoCtrl. Recupera mediante `angular.module('panel')`; verifica que el controlador sigue registrado y que la plantilla muestra ambos valores respectivos, sin confundir predicción con ejecución.

<a id="capitulo-03"></a>

## Capítulo 03

[Regresa al capítulo 03](../capitulos/03-reconoce-componentes-y-sus-alias.md).

- 24 h: {{vista.nivel}}; primero Bajo y luego Alto, sin cambiar alias ni propiedad.
- 7 días: agrega controllerAs: 'panel' a las opciones de turnoCaja; muestra 8 y 3 sin renombrar plantilla.
- 30 días: no aceptar. El texto fijo sería compartido por las dos vistas. En la traza hipotética cambia solo nota de la segunda instancia; primera Listo, segunda Espera, misma plantilla.

<a id="capitulo-04"></a>

## Capítulo 04

[Regresa al capítulo 04](../capitulos/04-lee-directivas-de-presentacion-e-interaccion.md).

- 24 h: ausente cuando falso; presente con texto Listo cuando verdadero.
- 7 días: {{codigo}}. Con X/Y se espera una fila por entrada; con [] ninguna. Se conserva colección e identidad local.
- 30 días: rechazar. Desde verdadero el botón alterna falso/verdadero; fijo false no vuelve. Desde falso, alternar produce verdadero mientras fijo false no cambia. Nota permanece Pendiente en todos los casos.

<a id="capitulo-05"></a>

## Capítulo 05

[Regresa al capítulo 05](../capitulos/05-clases-estilos-opciones-y-plantillas.md).

- 24 h: presente sin resalte y presente con resalte; no equiparar a ng-if.
- 7 días: ng-model="panel.turno"; pares turno/nota R2/Guardar y R1/Guardar.
- 30 días: ng-include="'b.html'"; con true/X se muestra X y hay resalte, con false/Y se muestra Y sin resalte. La condición no elige plantilla ni el texto.

<a id="capitulo-06"></a>

## Capítulo 06

[Regresa al capítulo 06](../capitulos/06-directivas-personalizadas-y-ngmodelcontroller.md).

- 24 h: con ng-model satisface dependencia; sin él no. El contrato no especifica transformación.
- 7 días: parser, modelo inicial r4 y posterior S5; formatter, modelo inicial r4, vista inicial R4 y modelo posterior s5.
- 30 días: sustituye formatter por parser; modelo j2/h3 en original y J2/H3 en reparado, nota Sin cambio. Ensayo independiente de nota «otro»: código k1 permanece y nota otro. No deducir que la escritura visible cambió a mayúsculas.
