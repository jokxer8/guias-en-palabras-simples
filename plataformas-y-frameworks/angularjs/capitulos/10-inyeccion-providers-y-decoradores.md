# 10 · Inyección, providers y decoradores

[← Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 09](09-servicios-factories-y-constantes.md)

Un visor histórico de inventario debe presentar temperaturas con una unidad fija según la instalación, y anteponer un aviso a su etiqueta sin cambiar el cálculo. ¿Dónde se configura el servicio y dónde se adapta lo que entrega? Hoy leerás la preparación y uso de esas dependencias. AngularJS 1.8.3 es legado sin soporte oficial; no lo uses en proyectos nuevos.

**Capacidad observable:** relacionar nombres con argumentos, separar configuración y ejecución, reconocer proveedor y decorador, encontrar una regla equivocada. **Requisitos:** [02](02-relaciona-modulos-controladores-y-vistas.md), [03](03-reconoce-componentes-y-sus-alias.md), [09](09-servicios-factories-y-constantes.md).

## Aprende por partes

- **Inyección de dependencias:** en la lista `['unidad', 'escala', function(u, e) {...}]`, AngularJS busca unidad y escala en ese orden y entrega sus valores a u y e respectivamente. Renombrar u no cambia la búsqueda, pero invertir nombres sin invertir argumentos cambia el significado. La lista explícita protege frente a cambios de nombres de parámetros al compactar código. AngularJS también admitía inferir dependencias del nombre de argumentos; preferimos lista explícita para leer legado.
- **Provider (proveedor):** receta configurable que crea un servicio. `app.provider('lectura', function() {...})` registra una función constructora. Esta instancia tiene propiedades y métodos (09). AngularJS espera que el proveedor tenga un método especial `$get` que crea y devuelve el servicio. El signo $ aquí forma parte de un nombre propio, no es un operador.
- **Config:** antes de usar servicios, el módulo ejecuta funciones registradas con `app.config(...)`. Pueden solicitar constantes o proveedores, no instancias normales de servicios. Un proveedor registrado como lectura se solicita allí como lecturaProvider. En ejecución ordinaria los consumidores solicitan lectura, no lecturaProvider. AngularJS conserva el resultado del servicio durante la vida del mismo inyector; configurar después de usarlo no es el mecanismo normal.
- **Cierre de función:** si se declara `var unidad = 'C';` dentro de una función constructora, sus funciones internas pueden leer y modificar esa variable aunque se llamen más tarde. `var` declara una variable; `=` le asigna valor. `this.cambiaUnidad = function(nueva) { unidad = nueva; };` registra el método que modifica esa variable; no altera el nombre registrado.
- **Decorador:** `$provide.decorator('lectura', ...)` permite adaptar un servicio al crearlo sin duplicar sus consumidores. En config se inyecta `$provide` (objeto de registro); el decorador recibe `$delegate` (el servicio original), modifica su propiedad etiqueta y devuelve el objeto. `'Sensor ' + $delegate.etiqueta` concatena cadenas; a diferencia de la multiplicación de 09, aquí + une texto. No se registra un nuevo servicio independiente ni se modifica la unidad configurada. Evita decorar constantes: no admiten esta operación.
- En la receta, se usan dos funciones internas: cambiaUnidad espera texto; $get no necesita otras dependencias. En el controlador, `$scope.etiqueta = lectura.etiqueta` copia el texto al ámbito. Las llaves contienen el bloque o las propiedades de un objeto, los dos puntos separan propiedad y valor, y el punto lee una propiedad.

### Predice primero

La unidad inicial es C; la configuración elige F. El decorador antepone Sensor. ¿Qué texto recibe el controlador? ¿Qué texto recibiría si el proveedor no se configurara? ¿Podría pedir lectura dentro de la función config como si ya fuera el servicio?

<details>
<summary>Ejemplo guiado y comprobación de variantes</summary>

~~~javascript
var app = angular.module('visor', []);
app.provider('lectura', function() {
  var unidad = 'C';
  this.cambiaUnidad = function(nueva) { unidad = nueva; };
  this.$get = function() {
    return { etiqueta: unidad };
  };
});
app.config(['lecturaProvider', '$provide', function(lecturaProvider, $provide) {
  lecturaProvider.cambiaUnidad('F');
  $provide.decorator('lectura', ['$delegate', function($delegate) {
    $delegate.etiqueta = 'Sensor ' + $delegate.etiqueta;
    return $delegate;
  }]);
}]);
app.controller('VisorCtrl', ['lectura', '$scope', function(lectura, $scope) {
  $scope.etiqueta = lectura.etiqueta;
}]);
~~~

La configuración trabaja con el proveedor y registra la adaptación; la creación de lectura obtiene F, la adaptación devuelve etiqueta Sensor F y el controlador copia ese texto. En una configuración nueva sin cambiaUnidad recibiría Sensor C. Solicitar lectura directamente en config no entrega la instancia normal: se está en otra fase. No estamos convirtiendo temperaturas; es solo una etiqueta.

![Configuración, creación y consumo](../assets/mapa-10.svg)

</details>

**Diagnóstico:** si no se encuentra una dependencia, compara el nombre de registro, la fase y el orden de la anotación. Si el dato se obtiene pero la etiqueta es incorrecta, revisa configuración y decorador por separado. No ocultes el error creando una segunda instancia fuera del inyector.

## Prácticas independientes

### 1 · Fácil — orden y nombres

Se registran constant('ZONA', 'Este') y constant('TURNO', 'Noche'). Un controlador pide ['ZONA', 'TURNO', function(z,t){...}] y guarda z como zona y t como turno. Predice los valores. Una variante pide ['TURNO', 'ZONA', function(z,t){...}] con las mismas asignaciones. Repara sin cambiar los registros y prueba un nuevo módulo con Oeste y Mañana.

**Aceptación:** dos datos iniciales y dos nuevos; distingue nombre registrado y parámetro.

### 2 · Intermedia — dos fases

Provider 'mensaje' empieza con variable prefijo='General'; método cambia(nuevo) asigna prefijo; $get devuelve {texto:prefijo}. La configuración debe llamar cambia('Urgente') antes de crear el servicio. El fragmento defectuoso solicita ['mensaje', function(m){ m.cambia('Urgente'); }]. Indica por qué no se obtiene el proveedor, reescribe la lista y predice texto con y sin la configuración. Luego identifica qué nombre debe solicitar el controlador para leer texto.

**Aceptación:** fase, anotación reparada, ambos valores y consumidor correcto.

### 3 · Difícil — adaptación sin borrar configuración

Un proveedor 'ficha' empieza categoria='Libro', posee cambia(nueva) y $get devuelve {texto:categoria}. Configuración del módulo A selecciona Revista y registra un decorador que añade '[Cat] ' delante de texto y devuelve el delegado. El módulo B selecciona Mapa con la misma adaptación. El legado usa en cambio `$delegate.texto = '[Cat] Libro'; return $delegate;`. Predice ambos textos correctos y defectuosos, repara la asignación y añade un tercer ensayo sin configurar categoría. Explica por qué ese tercer ensayo no detecta el fallo por sí solo.

**Aceptación:** tres contrastes, reparación preserva el valor del proveedor, distingue fase y adaptación.

## Comprueba y repasa

Autonomía 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta.

- **24 h:** constantes CIUDAD='Santo Domingo' y DIA='Lunes', lista DIA, CIUDAD y parámetros ciudad, dia; traza y corrige.
- **7 días:** proveedor codigo empieza A, configuración cambia a B; $get devuelve {texto:codigo}. Indica qué nombre solicita config y qué nombre el consumidor.
- **30 días:** factory de 09 devuelve {texto:'Norte'} y decorador antepone 'Zona: '. Dos consumidores leen el texto; repite con factory que devuelve Sur. Una variante siempre asigna 'Zona: Norte'; identifica qué dato detecta el defecto.

[Pistas](../practicas/10-pistas.md) · [Rectifica tu solución](../practicas/10-rectifica-tu-solucion.md) · [Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-10).

**Verificación:** registro inerte y trazas de funciones JavaScript, no fases reales de AngularJS ni navegador. [Evidencias](../verificacion/README.md). Observación pedagógica pendiente.

Fuentes oficiales históricas: [inyección](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/di.ngdoc), [proveedores](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/providers.ngdoc) e [inyector](https://github.com/angular/angular.js/blob/v1.8.3/src/auto/injector.js).

**Módulo 3:** continúa al [capítulo 11, datos compartidos y bindings](11-datos-compartidos-y-bindings.md).

[Siguiente: capítulo 11](11-datos-compartidos-y-bindings.md)
