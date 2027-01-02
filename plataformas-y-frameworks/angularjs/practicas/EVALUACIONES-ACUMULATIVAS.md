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

<a id="modulo-2"></a>

## Módulo 2

**Capítulos 03–06 · Mantener un selector de estaciones.** Solo lectura de legado 1.8.3, sin conectarlo ni instalarlo. Se permite consultar vocabulario de los cuatro capítulos; registra ayudas. Debes explicar, no solo copiar una reparación.

Componente y directiva de una aplicación ficticia (el módulo ya existe):

~~~javascript
app.component('fichaEstacion', {
  controllerAs: 'ficha',
  controller: function() {
    this.activa = false;
    this.opciones = ['S1', 'S2'];
    this.codigo = 'S1';
    this.nota = 'Conservar';
  },
  template: '<p>{{ficha.codigo}}</p>'
});
app.directive('notaMayus', function() {
  return {
    restrict: 'A',
    require: 'ngModel',
    link: function(scope, element, attrs, model) {
      model.$formatters.push(function(value) {
        if (typeof value === 'string') {
          return value.toUpperCase();
        }
        return value;
      });
    }
  };
});
~~~

La vista literal del componente se amplía con estos fragmentos (se supone que se insertan en su plantilla y comparten el alias ficha):

~~~html
<p ng-class="{'resalte': ficha.activa}">Estado</p>
<button type="button" ng-click="ficha.activa = true">Alternar</button>
<label>Estación <select ng-model="ficha.nota"
    ng-options="opcion for opcion in ficha.opciones"></select></label>
<p>{{ficha.codigo}}</p>
<label>Nota <input type="text" ng-model="ficha.nota" nota-mayus></label>
~~~

Req. Estado debe permanecer presente aunque la clase alterne. El botón debe alternar en cada pulsación. Selector debe modificar solo codigo. Al editar nota debe guardarse en mayúsculas sin transformar el valor inicial. Deben mantenerse independientes dos instancias del componente.

1. Identifica etiqueta normalizada, alias y propiedades iniciales. Predice clase y presencia al iniciar, tras dos pulsaciones, y en un ensayo desde activa=true con una pulsación. Traza antes y después de corregir.
2. Selecciona S1 y después S2; entrega pares codigo/nota originales y corregidos. Conserva opciones y enlace de nota.
3. En ensayos independientes después de restaurar el estado inicial, escribe 'invierno' y 'verano' en el campo nota. Contrasta modelo inicial con modelo posterior para directiva original y corregida; distingue lo que se guarda de lo que se ve. Señala dependencia requerida.
4. Reparaciones mínimas: el botón, el selector y la lista de transformación. Conserva el resto. En dos instancias iniciales, cambia código y nota de una sola; explica por qué la otra debe permanecer intacta.

**Entregable:** tres pares de trazas y una justificación de independencia. **Rúbrica (100 puntos):** contrato de componente e independencia 20; presencia/clase y alternancia en todos los casos 25; dos selecciones conservando nota 25; dirección de transformación, dependencia y dos entradas 25; evidencia conceptual y límites 5. Esenciales: no confundir clase con presencia; dos pulsaciones; reparar modelo del selector y preservar nota; distinguir parser de formatter sin alterar modelo inicial; no presentar predicción como ejecución. Umbral 80/100 con esenciales satisfechos; autonomía 0–4 aparte según [rúbrica común](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).

[Pistas](EVALUACIONES-PISTAS.md#modulo-2) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-2) · [Refuerzo 03](../capitulos/03-reconoce-componentes-y-sus-alias.md) · [Refuerzo 04](../capitulos/04-lee-directivas-de-presentacion-e-interaccion.md) · [Refuerzo 05](../capitulos/05-clases-estilos-opciones-y-plantillas.md) · [Cierre 06](../capitulos/06-directivas-personalizadas-y-ngmodelcontroller.md). Continuación: 07 en el [Plan Maestro](../PLAN-MAESTRO.md).

<a id="recuperacion-2"></a>

### Recuperación del módulo 2

El reloj comienza al completar 03–06 y resolver esta evaluación.

- **24 h:** párrafo Estado con ng-class resalte y activa=false/true; explica presencia y clase. Alterna dos veces desde true; compara con asignación fija true.
- **7 días:** alias zona, opciones=['Z1','Z2'], elegida='Z1', nota='Guardar'. Selector enlazado a nota por error, ficha pide elegida. Repara y contrasta ambas selecciones con original, conserva nota.
- **30 días:** registro app.component de fichaZona, con alias panel, cada instancia inicia codigo='z4' y nota='Conservar'; input codigo usa directiva mayúsculas con require ngModel y formatter, nota no usa directiva. Debe guardar código en mayúsculas solo al editar. Repara y contrasta w2/v5 en una instancia, y nota «otro» en un ensayo distinto; registra estado de segunda instancia. Indica la etiqueta del componente y el contrato de dependencia. No ejecutes AngularJS.

[Rectifica después de intentar](EVALUACIONES-RECTIFICACION.md#recuperacion-2).

<a id="modulo-3"></a>
## Módulo 3 · Capítulos 07–11

[Retorno al cierre 11](../capitulos/11-datos-compartidos-y-bindings.md) · [Pistas](EVALUACIONES-PISTAS.md#modulo-3) · [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-3).

Un visor de archivo antiguo incluye filtro de etiquetas, factory que multiplica cantidad por factor, proveedor configurable y componente. Filtro convierte a mayúsculas sin escribir en fuente; etiquetas iniciales ['Mapa','Libro']. Factory factor 2 calcula cantidades 0,3. Un proveedor inicia zona Norte, config cambia a Sur, $get devuelve {texto:zona}; decorador adapta a «Zona: » + texto. Componente recibe ficha < (id 7, estado A), salida & vm.recibe(codigo); en ensayo separado reasigna objeto y modifica estado a B. Traza filtro y fuente, dos resultados del servicio, texto con y sin configuración, efectos de referencia y salida con locales {id:7} y después {codigo:7}. Detecta fallos: modificación de fuente, factor fijo incorrecto, decorador que fija Norte, mutación de referencia y clave de salida errónea. Explica un digest después de cambio del padre.

**Entregable:** tablas, predicción, reparación, explicación y evidencia del entorno. Ayuda: consulta los capítulos ya publicados y pistas después de intentar. **Esenciales:** transformación no destructiva, servicio compartido, fases de dependencia, referencias y salida correctas. [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos): comprensión 15, planificación 15, funcionamiento 25, errores 15, organización 10, pruebas 10, explicación 10; ≥80 y esenciales observados; sin ejecución real no se acredita esa parte.

<a id="recuperacion-3"></a>
**Recuperación después del cierre:** 24 h: factor 3 con 0 y 2, compón salida codigo=4. 7 días: proveedor Norte configurado Este y filtro de nombres Sol/Luna, traza original y adaptado. 30 días: entrada < con ficha 8/Nuevo pasa a Cerrado por mutación; propón salida para que padre decida y contrasta ID 8 y 10. [Rectificación](EVALUACIONES-RECTIFICACION.md#modulo-3) · [Refuerzo 09](../capitulos/09-servicios-factories-y-constantes.md) · [Refuerzo 10](../capitulos/10-inyeccion-providers-y-decoradores.md) · [Continúa 12](../capitulos/12-formularios-y-validacion.md).
