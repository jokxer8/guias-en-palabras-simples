# 06 · Directivas personalizadas y ngModelController

[← Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 05](05-clases-estilos-opciones-y-plantillas.md)

Un formulario antiguo guarda códigos de productos en mayúsculas, aunque la persona los escriba en minúsculas. ¿Se transforma el dato al escribir o solo se cambia lo que aparece en pantalla? Antes de migrar, debes entender el contrato que conecta campo, modelo y regla de transformación.

**Capacidad observable:** identificar una directiva personalizada y su dependencia de ngModel; seguir ambas direcciones del dato, encontrar una transformación en la dirección equivocada y justificar el cambio mínimo. **Requisitos:** [02](02-relaciona-modulos-controladores-y-vistas.md), [03](03-reconoce-componentes-y-sus-alias.md), [04](04-lee-directivas-de-presentacion-e-interaccion.md) y [05](05-clases-estilos-opciones-y-plantillas.md). Solo lectura histórica AngularJS 1.8.3; no ejecutar ni instalar bibliotecas.

## Aprende el contrato

- AngularJS permite registrar una **directiva propia** mediante `app.directive('codigoMayus', function() { ... });`. El primer argumento es el nombre de registro; la función siguiente devuelve un objeto de opciones mediante `return`. En HTML los nombres normalizados se expresan con guiones: codigoMayus se encuentra como atributo `codigo-mayus`. Un atributo sin valor puede activar esa directiva. Las llaves agrupan las instrucciones de la función o las opciones del objeto, y las comas separan argumentos u opciones.
- `restrict: 'A'` limita su uso a atributo; `require: 'ngModel'` pide el controlador que proporciona ng-model en ese elemento. **NgModelController** es ese objeto de control del valor; no es el controlador de negocio PanelCtrl ni el alias panel. Sin ng-model, la dependencia requerida no está satisfecha.
- `link: function(scope, element, attrs, model) { ... }` define una función que AngularJS invoca al enlazar una instancia: los argumentos representan ámbito, elemento, atributos y controlador requerido. En nuestro caso solo usamos model, el cuarto argumento; no escribimos directamente en el DOM. No confundas elegir el nombre local model con registrar otro ng-model.
- Dentro de ese objeto existen dos listas de funciones: **$parsers** para convertir el valor desde la vista hacia el modelo al editar; **$formatters** para convertir del modelo hacia la vista cuando corresponde. El carácter $ forma parte del nombre histórico, no es un operador aritmético. `model.$parsers.push(...)` añade una función a la lista; push incorpora al final un elemento, aquí una función. El retorno de esa función es el valor que pasa a la siguiente etapa. En nuestro caso aislado hay solo una transformación; validación, orden de múltiples transformaciones y ciclo de digest se estudiarán después.
- Para leer la función usaremos `if (typeof value === 'string')`. typeof obtiene un texto que identifica el tipo (string es texto); === compara igualdad estricta sin convertir tipos. if ejecuta las instrucciones entre llaves si la condición es verdadera. `value.toUpperCase()` devuelve una versión en mayúsculas del texto, sin editar el valor original por sí mismo. El primer return sale con ese resultado; el último return conserva valores de otro tipo. En las trazas del campo de texto trabajaremos con códigos ASCII no vacíos y válidos.
- Un parser que transforma el modelo no garantiza que el texto que la persona está escribiendo cambie en el acto. Un formatter no garantiza guardar el texto transformado. No son reglas de autorización, seguridad ni validadores por sí solas.

### Predice primero

El modelo inicia con 'a1'; una persona escribe 'b2' en el campo. Si solo existe un parser que convierte a mayúsculas, anota el modelo inicial, modelo posterior y si puedes afirmar que la vista muestra B2 inmediatamente. Compara con una regla que solo use formatters.

<details>
<summary>Ejemplo guiado y comprobación de variantes</summary>

~~~javascript
var app = angular.module('catalogo', []);
app.controller('PanelCtrl', function() {
  this.codigo = 'a1';
});
app.directive('codigoMayus', function() {
  return {
    restrict: 'A',
    require: 'ngModel',
    link: function(scope, element, attrs, model) {
      model.$parsers.push(function(value) {
        if (typeof value === 'string') {
          return value.toUpperCase();
        }
        return value;
      });
    }
  };
});
~~~

~~~html
<div ng-app="catalogo" ng-controller="PanelCtrl as panel">
  <label>Código <input type="text" ng-model="panel.codigo" codigo-mayus></label>
  <p>Dato: {{panel.codigo}}</p>
</div>
~~~

| Caso | Modelo inicial | Vista inicial esperada | Modelo después de escribir b2 |
|---|---|---|---|
| Solo parser | a1 | a1 | B2 |
| Solo formatter (cambiar únicamente $parsers por $formatters) | a1 | A1 | b2 |
| Sin transformación | a1 | a1 | b2 |

En los tres casos el modelo inicial sigue siendo a1; no se ejecuta un parser al iniciar solo por mostrar el dato. El párrafo presenta la propiedad del modelo, por eso interesa comprobar tanto ese dato como el campo. Si el requerimiento es guardar mayúsculas después de editar, cambiar solamente el estilo o el formatter falla. No atribuyas a este ejemplo el comportamiento exacto del cursor, renderizado o persistencia de un navegador real.

![Direcciones del valor en NgModelController](../assets/mapa-06.svg)

</details>

**Por qué y cuándo:** al mantener y migrar una regla antigua, identifica qué dirección se transforma y qué controles reciben la directiva. Documenta expectativas antes de reemplazarla por una regla de tecnología con soporte.

## Prácticas independientes

### 1 · Fácil — el contrato del atributo

Un módulo antiguo ya tiene registrada una directiva llamada `serieMayus` con `restrict: 'A'` y `require: 'ngModel'`. Compara A: `<input ng-model="ficha.serie" serie-mayus>`; B: `<input serie-mayus>`; C: `<input ng-model="ficha.serie" serie-otra>` y D: `<serie-mayus></serie-mayus>`. No existen otras directivas de este ejercicio. Indica en cada caso si se activa serieMayus y si su dependencia está satisfecha; no deduzcas que transforma sin ver link.

**Aceptación:** distingue activación, falta de dependencia y restricción A; no presupone una transformación.

### 2 · Intermedia — dos sentidos del dato

Un campo de texto tiene modelo inicial 'm4'. Su directiva de mayúsculas aplica exactamente la función del ejemplo; opción A la registra en $parsers, B en $formatters. Compara vista inicial y modelo inicial; después de escribir n5 y, en otro ensayo, p8, predice el modelo. El requisito es transformar al mostrar el valor inicial sin cambiarlo hasta una edición posterior normal (sin transformación al guardar). Elige la opción y justifica dos contrastes. No describas un navegador ejecutado.

**Aceptación:** tabla con ambos sentidos y dos entradas; el modelo inicial queda m4 en las dos opciones y los resultados de editar difieren.

### 3 · Difícil — dos campos, una sola regla

En la siguiente pantalla se exige que solo el código editado se guarde en mayúsculas, no la nota. Modelo inicial codigo='a3', nota='Guardar'. El fragmento se añade al módulo cuya creación ya conoces.

~~~javascript
app.directive('codigoMayus', function() {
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

~~~html
<input type="text" ng-model="panel.codigo" codigo-mayus>
<input type="text" ng-model="panel.nota">
<p>{{panel.codigo}} / {{panel.nota}}</p>
~~~

Analiza el defecto sin modificar HTML ni la función de transformación. Repara solo la lista elegida. Contrasta el dato original y corregido al editar codigo a 'b7' y luego 'c9', sin editar nota; haz un ensayo separado editando solo nota a 'pendiente'. Explica si el código inicial 'a3' se transforma por tu corrección antes de la primera edición.

**Aceptación:** dos entradas discriminantes y una prueba independiente de nota; el modelo inicial no muta; conserva el selector de atributos y la dependencia.

## Comprueba y repasa

Autonomía 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta.

- **24 h:** regla serieMayus, atributo serie-mayus con/sin ng-model. Indica qué exige el contrato.
- **7 días:** solo parser de mayúsculas y modelo inicial 'r4'; escribe s5. Contrasta con formatter solo.
- **30 días:** código inicial 'k1', nota «Sin cambio». Se exige guardar código en mayúsculas tras editar; el autor emplea formatter en campo código y no aplica directiva a nota. Repara y compara tras j2 y h3, luego edita solo nota a «otro». Distingue modelo y apariencia.

[Pistas](../practicas/06-pistas.md) · [Rectifica tu solución](../practicas/06-rectifica-tu-solucion.md) · [Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-06).

**Verificación:** lectura fuente histórica y pruebas de la función JavaScript aislada, no ejecución de AngularJS, DOM ni observación pedagógica. [Evidencias](../verificacion/README.md).

Fuentes oficiales históricas: [guía de directivas](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/directive.ngdoc), [ngModel/NgModelController](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngModel.js).

**Cierre 03–06:** realiza [evaluación módulo 2](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-2) y sus recuperaciones; después, capítulo 07 previsto en el [Plan Maestro](../PLAN-MAESTRO.md).
