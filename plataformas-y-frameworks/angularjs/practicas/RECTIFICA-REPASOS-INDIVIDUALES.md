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
