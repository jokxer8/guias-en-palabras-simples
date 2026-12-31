# 07 · Filtros y funciones auxiliares

[← Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 06](06-directivas-personalizadas-y-ngmodelcontroller.md)

Una lista antigua muestra códigos con un prefijo para facilitar su lectura, pero el dato original debe seguir intacto. Si un buscador muestra solo algunos elementos, tampoco significa que haya eliminado los demás. Antes de migrar, aprende a localizar la transformación y distinguirla de una edición.

**Capacidad observable:** predecir el texto y la lista que muestra una plantilla, verificar que el original no cambia, reconocer un filtro propio y reparar una transformación. **Requisitos:** [02](02-relaciona-modulos-controladores-y-vistas.md), [04](04-lee-directivas-de-presentacion-e-interaccion.md), [06](06-directivas-personalizadas-y-ngmodelcontroller.md). Lectura histórica AngularJS 1.8.3, sin instalar ni abrir una aplicación pública. Recuerda: el parser del capítulo anterior modifica el valor que llega al modelo; un filtro de presentación no tiene esa obligación.

## Aprende por partes

- Un **filtro** recibe un valor y devuelve otro para presentar. En una interpolación, la barra vertical `|` separa la entrada de la transformación, por ejemplo `{{panel.codigo | uppercase}}`; se lee «toma codigo y presenta mayúsculas». No es una asignación. Con codigo='a2' se espera A2 en ese sitio, pero codigo sigue siendo a2. `lowercase` hace lo contrario en textos.
- Los filtros admiten argumentos tras dos puntos: `panel.codigos | filter:'a'` toma una lista de cadenas y selecciona las que contienen a, sin distinguir mayúsculas de minúsculas por defecto. No confundas esto con igualdad exacta: la lista ['A2','b1','ca'] muestra A2 y ca, conservando las tres entradas originales. Si añades `:true` como comparador, exige igualdad exacta de valor (en estas cadenas distingue mayúsculas); úsalo solo cuando corresponde. No supone una comprobación de seguridad ni evita que otros datos estén en el modelo.
- Puedes encadenar filtros con otra barra; el siguiente recibe el resultado del anterior. Primero decide si se requiere cambiar el texto o seleccionar elementos. En una interpolación `| uppercase | lowercase` convierte primero a mayúsculas y luego a minúsculas.
- **Función auxiliar:** recibe argumentos y retorna un resultado. Como vimos en 06, `function(codigo) { ... }` nombra un parámetro local entre paréntesis; return entrega el resultado y no cambia la propiedad de donde vino. En JavaScript `+` une dos cadenas cuando ambas son texto: 'ID:' + 'b1' devuelve 'ID:b1'. Las comillas delimitan literales; el punto y coma cierra una instrucción.
- Un filtro propio se registra con `app.filter('etiqueta', function() { ... });`. El primer argumento es el nombre del filtro; la segunda función devuelve la función transformadora. En ella, `typeof codigo !== 'string'` significa «el tipo no es texto»; !== compara desigualdad estricta. Si no es texto, devolverlo sin cambios evita asumir que existe siempre un código válido. El valor devuelto 17 sigue siendo número; la interpolación lo representa como texto en el párrafo. En la plantilla, `etiqueta:'ID:'` pasa el prefijo como argumento adicional. Elegimos una función **pura**: mismo dato y argumento producen mismo resultado, sin modificar entrada ni otros estados. AngularJS puede evaluar filtros durante su trabajo de actualización y reutilizar resultados cuando no cambian sus entradas; evita escrituras y efectos secundarios.
- El ejemplo supone cadenas ASCII y una lista pequeña ficticia, sin datos sensibles. No uses filtros para autorizar acciones ni eliminar registros. Para modificar el modelo debes encontrar la edición explícita, no intentar hacerlo desde la presentación.

### Predice primero

El código es 'p3', la lista ['Sol','sur','asol']. Predice tres cosas: texto de etiqueta, filas visibles con comparador predeterminado 'sol', y dato original. ¿Cambiaría la selección si exige exactamente 'sol'?

<details>
<summary>Ejemplo guiado y comprobación de variantes</summary>

~~~javascript
var app = angular.module('inventario', []);
app.controller('PanelCtrl', function() {
  this.codigo = 'p3';
  this.codigos = ['Sol', 'sur', 'asol'];
});
app.filter('etiqueta', function() {
  return function(codigo, prefijo) {
    if (typeof codigo !== 'string') {
      return codigo;
    }
    return prefijo + codigo;
  };
});
~~~

~~~html
<div ng-app="inventario" ng-controller="PanelCtrl as panel">
  <p>{{panel.codigo | etiqueta:'ID:' | uppercase}}</p>
  <ul><li ng-repeat="codigo in panel.codigos | filter:'sol'">{{codigo}}</li></ul>
</div>
~~~

El filtro etiqueta añade el prefijo sin editar el estado; uppercase transforma su resultado; la lista repetida recibe solo coincidencias. Se espera ID:P3 y Sol/asol. Si agregas :true a filter, ninguna coincide exactamente con sol. En ambos casos los tres originales siguen disponibles y codigo conserva p3.

![El filtro recibe y devuelve otra presentación sin alterar el dato](../assets/mapa-07.svg)

</details>

**Diagnóstico:** cuando una fila desaparezca, compara primero lista original y lista filtrada. Si una búsqueda deja fuera una coincidencia parcial, verifica el comparador antes de cambiar los datos. Si la etiqueta aparece en minúsculas, lee el orden de filtros: no asumas que el modelo cambió. Al migrar, registra qué transformación es visual y conserva una prueba que detecte la pérdida del original.

## Prácticas independientes

### 1 · Fácil — dos vistas del mismo código

Modelo inicial ficha.serie='m7'. Dos párrafos muestran `{{ficha.serie | uppercase}}` y `{{ficha.serie | lowercase}}`. En un segundo ensayo el modelo es 'N8'. Predice ambos textos y el valor conservado en los dos ensayos; señala si alguno modifica el dato. No ejecutes AngularJS.

**Aceptación:** tabla con dos estados y sus dos vistas; distingue original de los dos resultados.

### 2 · Intermedia — búsqueda exacta o parcial

Lista de cadenas panel.zonas=['Sol','asol','sol','mar']. La pantalla usa `ng-repeat="zona in panel.zonas | filter:'sol'"` y `{{zona}}`. Se pide mostrar solo la que sea exactamente 'sol'. Propón el cambio mínimo; compara original y reparado. Repite con la búsqueda 'mar', lista ['Marea','mar','sol'] y compara también el contador de elementos originales antes y después.

**Aceptación:** las dos búsquedas discriminan contenido parcial de igualdad; no se eliminan entradas de ninguna lista.

### 3 · Difícil — reparar el contrato de etiqueta

En una pantalla de paquetes se exige mostrar prefijo seguido del dato, conservando el original; una entrada numérica debe mantenerse sin transformar. La función registrada contiene un defecto:

~~~javascript
app.filter('rotulo', function() {
  return function(valor, marca) {
    if (typeof valor !== 'string') {
      return valor;
    }
    return valor + marca;
  };
});
~~~

La plantilla usa `{{ficha.codigo | rotulo:'REF:'}}`. Traza para 'x5', 'z2' y número 17. Modifica únicamente el retorno de cadenas y repite para las mismas tres entradas. Entrega tabla con valor original, presentación original y corregida; explica por qué no pondrías una escritura al modelo en esa función.

**Aceptación:** dos cadenas no vacías diferentes, un valor no textual; prefijo en posición solicitada sin modificar los valores originales. Sin cambio de plantilla ni ejecución real.

## Comprueba y repasa

Autonomía 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta.

- **24 h:** modelo 'R4', predice lowercase y original; repite con 'T9'.
- **7 días:** lista ['Norte','prenorte','norte'], búsqueda 'norte'. Compara filter y filter con :true y número original de entradas.
- **30 días:** exige guardar una edición textual 'b7' en mayúsculas y mostrar un prefijo 'ID:' sin guardar ese prefijo. Modelo inicial 'a4'. Decide qué parte corresponde al parser de 06 y cuál a la etiqueta de 07; compara modelo y presentación inicial y posterior, y repite con 'c8'.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md) · [Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-07).

**Verificación:** revisión documental y función JavaScript aislada; [evidencias](../verificacion/README.md). No AngularJS ni navegador real, ni observaciones con estudiantes.

Fuentes oficiales históricas: [filtros](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/filter.ngdoc), [filter](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/filter/filter.js).

**En curso:** módulo 3 (07–11). No evalúes todavía los temas futuros. [Capítulo 08 →](08-scope-digest-watch-enlaces-y-eventos.md)
