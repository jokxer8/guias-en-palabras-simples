# Evaluaciones acumulativas · AngularJS de legado

[Plan Maestro](../PLAN-MAESTRO.md) · [Capítulos](../capitulos/README.md)

<a id="modulo-1"></a>

## Módulo 1

**Capítulos 01–02 · Un inventario antiguo de puestos.** Resuelve sin biblioteca, navegador conectado ni sistema real. Solo se permite consultar el vocabulario de los dos capítulos; registra cualquier pista adicional. No abras la rectificación antes de entregar.

Ficha P: inventario autorizado AngularJS 1.8.3, aplicación existente que se debe conservar para analizar migración. Ficha Q: HTML con ng-app, versión no documentada, solicitud de una nueva aplicación pública. Decide qué se confirma en cada caso y el camino seguro.

El único JS disponible para la ficha P es:

~~~javascript
var app = angular.module('puestos', []);
app.controller('SectorCtrl', ['$scope', function($scope) {
  $scope.sector = 'Sur';
}]);
~~~

HTML de P:

~~~html
<div ng-app="puestos">
  <div ng-controller="SectorCtrl">
    <p>Sector {{area}}</p>
  </div>
</div>
~~~

Mantén el registro y los nombres de la plantilla. Localiza la incidencia y corrige lo mínimo para que el valor Sur aparezca, y vuelve a trazar con Oeste. Identifica qué pasaría si alguien crea de nuevo el módulo puestos con lista vacía después de registrar SectorCtrl. No corras el código ni modifiques sistemas reales.

**Entregable:** ficha de evidencias/decisiones P y Q, comparación de traza antes/después con ambos valores, explicación de la incidencia de registro. Distingue resultado esperado de observado. Requisito esencial: no atribuir seguridad a una versión, no recomendar producción con AngularJS, no confundir el dato con la identidad del módulo; reparar la propiedad sin modificar plantilla y detectar segunda creación. Registra autonomía 0–4 aparte de la [rúbrica de 100 puntos](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Umbral orientativo 80/100 con esenciales completos; no evaluar ejecución con entorno indisponible, este encargo es conceptual.

[Ayudas acumulativas](EVALUACIONES-PISTAS.md#modulo-1) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-1) · [Refuerzo 01](../capitulos/01-reconoce-angularjs-y-el-legado.md) · [Cierre 02](../capitulos/02-relaciona-modulos-controladores-y-vistas.md). Continúa con el [capítulo 03](../capitulos/03-reconoce-componentes-y-sus-alias.md); consulta el [plan](../PLAN-MAESTRO.md).

<a id="recuperacion-1"></a>

### Recuperación del módulo 1

El reloj empieza después de completar 01–02 y esta evaluación.

- **24 h:** inventario 1.8.3 de agenda vieja y petición de una nueva web. Anota la decisión de cada una, con evidencia y límites.
- **7 días:** módulo archivo y controlador CajaCtrl; asignación `$scope.folio = 'A5';` pero plantilla pide codigo. Repara solo la asignación; predice A5 y B9.
- **30 días:** el HTML refiere panel y AvisoCtrl; JS crea panel, registra AvisoCtrl con texto estado='Pausa', recupera panel sin lista vacía y la plantilla pide estado. Un colega propone agregar lista vacía a la recuperación; justifica si aceptas ese cambio, qué se perdería y dos trazas con Pausa y Continuar conservando el registro.

[Rectifica después de intentar](EVALUACIONES-RECTIFICACION.md#recuperacion-1).
