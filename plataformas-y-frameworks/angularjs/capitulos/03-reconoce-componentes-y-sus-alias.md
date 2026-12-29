# 03 · Reconoce componentes y sus alias

[← Portada](../README.md) · [Preparación](../PREPARA-TU-ENTORNO.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 02](02-relaciona-modulos-controladores-y-vistas.md)

Una pantalla antigua de turnos contiene dos tarjetas iguales, pero cada tarjeta tiene que mantener su propio aviso. Antes de migrar la interfaz necesitamos saber dónde vive su dato, cómo se identifica cada tarjeta y qué parte muestra la plantilla.

**Capacidad observable:** reconocer una instancia de controlador, seguir sus propiedades hasta el alias de la vista y distinguir un controlador nombrado de un componente. **Requisitos:** [capítulo 02](02-relaciona-modulos-controladores-y-vistas.md), módulo, objeto, función, propiedad, interpolación y registro. Aquí hacemos lectura de AngularJS 1.8.3, sin instalar ni ejecutar una aplicación histórica.

## Qué cambia respecto a `$scope`

En el capítulo anterior escribíamos propiedades en el ámbito. El patrón `controllerAs` ofrece otra manera de nombrar en la plantilla el objeto del controlador. La palabra `this` significa el objeto receptor de la llamada; en un controlador construido por AngularJS, se refiere a esa instancia del controlador. Una instancia es una copia independiente en memoria de la estructura del controlador, con sus propios valores. No confundas dos instancias del mismo tipo ni el nombre del alias con el nombre del módulo.

En HTML, `ng-controller="AvisoCtrl as aviso"` vincula el controlador llamado AvisoCtrl bajo el alias aviso. La palabra **as** significa «como». La expresión `{{aviso.texto}}` pide la propiedad texto del objeto aviso; el punto es acceso a propiedad, no concatenación. En el cuerpo del controlador, `this.texto = 'Abierto';` asigna el dato a la instancia que AngularJS construye. La función sin parámetros `function() { ... }` no recibe explícitamente el ámbito en este ejemplo.

Un **componente** agrupa una plantilla HTML y un controlador en una pieza reutilizable. La opción `controller` describe la función asociada; `template` contiene la plantilla como una cadena. Para entregar opciones se usa un objeto literal: llaves sencillas agrupan pares de nombre y valor separados por comas; dos puntos separan el nombre de la opción de su valor (por ejemplo `template: 'texto'`). El método `app.component('avisoTurno', opciones)` registra la pieza en el módulo. En HTML, el nombre avisoTurno se escribe `<aviso-turno></aviso-turno>`: la mayúscula interior del nombre de JavaScript pasa a guion y minúscula en la etiqueta. El componente tiene por defecto el alias **$ctrl** en su plantilla interna. El signo $ forma parte del nombre. Un componente admite especificar otra opción `controllerAs`; si se escribe `controllerAs: 'tarjeta'`, la plantilla debe usar tarjeta.

### Predice primero

En una vista con alias aviso y propiedad texto «Abierto», ¿qué ocurriría si alguien escribe `{{texto}}` en vez de `{{aviso.texto}}`? Anota tu hipótesis antes de consultar los dos patrones.

<details>
<summary>Ejemplo guiado: dos maneras de organizar el dato</summary>

Se lee cada variante por separado. Solo hay un módulo y los fragmentos completos de cada variante; no hay otros ámbitos con propiedades homónimas. No son páginas instalables.

~~~javascript
var app = angular.module('turnos', []);
app.controller('AvisoCtrl', function() {
  this.texto = 'Abierto';
});
~~~

~~~html
<div ng-app="turnos">
  <div ng-controller="AvisoCtrl as aviso">
    <p>{{aviso.texto}}</p>
  </div>
</div>
~~~

El alias aviso señala la instancia; texto vale Abierto. Si conservas el registro y cambias la propiedad a 'Cerrado', esperas «Cerrado». Si suprimes aviso. en la plantilla, ya no solicitas la propiedad de esa instancia. No deduzcas que todos los valores sin alias fallan en un sistema real: podría existir otra propiedad en el ámbito. Aquí no existe.

Ahora la pieza puede registrar su propia plantilla:

~~~javascript
var app = angular.module('turnos', []);
app.component('avisoTurno', {
  controller: function() {
    this.texto = 'Abierto';
  },
  template: '<p>{{$ctrl.texto}}</p>'
});
~~~

~~~html
<div ng-app="turnos">
  <aviso-turno></aviso-turno>
  <aviso-turno></aviso-turno>
</div>
~~~

Cada etiqueta corresponde a una instancia independiente con texto «Abierto». Si en una observación hipotética la primera instancia pasa a «Cerrado» y la segunda conserva «Abierto», esperamos textos distintos. No se ha implementado aún un botón ni una entrada para cambiar el estado. El registro del componente conserva su plantilla; no contiene ni almacena los estados particulares de cada instancia.

![Relación entre dos instancias y alias internos de componente.](../assets/mapa-03.svg)

</details>

**Diagnóstico:** ante un anuncio ausente, revisa el nombre registrado y la etiqueta, el alias visible en esa plantilla y la propiedad exacta de la instancia. Distingue que no se haya encontrado el componente de que la plantilla pida la propiedad equivocada. Comprueba con dos valores distintos y restaura el caso anterior. **Cuándo:** durante inventario, diagnóstico y preparación de migración; no es una receta de producción ni una verificación del navegador.

## Prácticas independientes

No ejecutes el legado. Presenta la respuesta y su justificación antes de consultar pistas.

### 1 · Fácil — recupera el alias

En un grupo con `ng-controller="CajaCtrl as caja"`, el único controlador registrado asigna `this.codigo = 'A5';`. La plantilla pide `{{caja.codigo}}`. Traza instancia, alias, propiedad y resultado con A5 y luego Z9. Explica qué nombre permanece si cambia solamente el valor.

**Aceptación:** dos trazas distintas; alias y propiedad conservados; resultado esperado, no observado.

### 2 · Intermedia — diagnostica una tarjeta

En módulo patio, el único registro y uso son:

~~~javascript
var app = angular.module('patio', []);
app.component('fichaPatio', {
  controller: function() {
    this.color = 'Verde';
  },
  template: '<p>{{ficha.color}}</p>'
});
~~~

~~~html
<div ng-app="patio"><ficha-patio></ficha-patio></div>
~~~

Conserva nombre, plantilla y valor; agrega una sola opción de registro para que el alias coincida. Predice Verde y Naranja. Explica por qué cambiar solamente el dato no resuelve el fallo.

**Aceptación:** opción correcta, ubicación sintáctica y dos trazas; no cambiar otros elementos.

### 3 · Difícil — importa cómo identificas una instancia

En módulo taller, componente `estadoMesa` registrado con plantilla `<p>{{$ctrl.estado}}</p>` y controlador que asigna `this.estado = 'Libre';`, compara estas dos copias del HTML, independientes de otros componentes:

- A: `<estado-mesa></estado-mesa><estado-mesa></estado-mesa>`
- B: `<estado-mesa></estado-mesa><estado-sala></estado-sala>`

Ambas están dentro del grupo `ng-app="taller"`. No existe estadoSala. En cada ficha decide qué se reconoce; marca dónde no hay instancia de estadoMesa y explica cómo recuperar **dos** tarjetas correctamente vinculadas sin agregar otro registro. En una traza de papel, asigna luego «Ocupada» a la primera instancia y «Libre» a la segunda. No supongas que editar una plantilla es editar un dato en memoria.

**Aceptación:** distingue elemento no registrado de instancia reconocida; dos estados independientes tras reparar B; no atribuye ejecución al ejercicio.

## Comprueba y repasa

Autonomía formativa 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta. La ejecución es un estado aparte.

- **24 h:** alias vista, instancia con propiedad nivel='Bajo'; escribe interpolación y traza con Bajo/Alto.
- **7 días:** componente `turnoCaja` con alias predeterminado, plantilla `{{panel.numero}}`, propiedad numero='8'. Conserva plantilla, corrige el registro y predice 8/3.
- **30 días:** componente `notaFila` usado dos veces, ambos con propiedad nota='Listo'. Un colega sugiere fijar el texto «Espera» dentro de la plantilla para cambiar solo la segunda tarjeta. Decide si aceptarías el cambio, qué dato tendría que cambiar en una traza aislada y qué resultado preservarías de la primera.

[Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-03) · [Pistas](../practicas/03-pistas.md) · [Rectifica tu solución](../practicas/03-rectifica-tu-solucion.md).

**Verificación:** contraste documental de AngularJS 1.8.3 y modelo acotado de lectura; no ejecución de AngularJS ni observación de alumnos. [Registro](../verificacion/README.md).

Fuentes históricas oficiales: [componentes](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/component.ngdoc) · [controladores](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/controller.ngdoc).

**Siguiente:** [04 · Lee directivas de presentación e interacción](04-lee-directivas-de-presentacion-e-interaccion.md).
