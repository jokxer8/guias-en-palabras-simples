# 04 · Lee directivas de presentación e interacción

[← Portada](../README.md) · [Preparación](../PREPARA-TU-ENTORNO.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 03](03-reconoce-componentes-y-sus-alias.md)

Una lista antigua de paquetes debe mostrar una señal cuando se activa un aviso, presentar cada paquete y reflejar una nota que el usuario escribe. ¿Cómo sabes si la pantalla cambia por una condición o si se ha modificado un dato? Esa distinción ayuda a preservar el comportamiento correcto al migrar.

**Capacidad observable:** seguir una traza de datos y acciones con ng-if, ng-repeat, ng-click y ng-model; descubrir entre datos concretos una condición, colección o enlace incorrecto. **Requisitos:** [02](02-relaciona-modulos-controladores-y-vistas.md) (módulo, plantilla, ámbito, propiedades) y [03](03-reconoce-componentes-y-sus-alias.md) (instancia, alias y punto). Lectura conceptual de legado AngularJS 1.8.3, no instalación ni ejecución.

## Aprende cada regla antes de unirlas

Una directiva añade comportamiento a un elemento HTML. El nombre empieza con ng- en las cuatro reglas que estudiaremos. Primero observa qué hace cada una con campos de una instancia ficticia cuyo alias es panel.

1. **Condición:** `ng-if="panel.visible"` incluye el elemento cuando la expresión es verdadera y lo retira cuando es falsa. En JavaScript `true` y `false` representan valores lógicos, no texto entre comillas. Por ejemplo, `this.visible = false;` guarda falso. No confundir retirar un elemento con pintarlo invisible; tampoco elimina automáticamente el dato del controlador.
2. **Repetición:** una lista ordenada se escribe entre corchetes con valores separados por coma: `['A', 'B']`. Una entrada es un elemento de esa lista. En HTML, `<ul>` agrupa una lista y `<li>` representa una entrada. `ng-repeat="pieza in panel.piezas"` crea una entrada de vista por valor y define el nombre local pieza para cada repetición; `in` indica «en la lista». La plantilla `{{pieza}}` pide el valor de la repetición, no la lista entera. En este capítulo usamos valores de texto distintos: no abordamos aún identidad de repetidos ni seguimiento de elementos. Con lista vacía `[]` no hay entradas.
3. **Acción:** `<button type="button">` define un botón que no envía un formulario. `ng-click="panel.visible = !panel.visible"` ejecuta una asignación cuando se pulsa. El signo **!** invierte un valor lógico; primero calcula el lado derecho, después lo guarda a la izquierda. Falso pasa a verdadero y viceversa; no uses comillas alrededor de true o false. Aquí solo se cambia el estado local, sin peticiones de red.
4. **Modelo:** `<label>` agrupa un rótulo con su campo; `<input type="text">` es un campo de texto. `ng-model="panel.nota"` conecta su valor con la propiedad nota: muestra el valor inicial y, al editar texto válido en este caso, actualiza esa propiedad. En cambio, `{{panel.nota}}` muestra el dato en un párrafo sin editarlo. No convierte automáticamente datos en registros persistentes ni reemplaza validación.

Mantener propiedades dentro de la instancia con alias evita confundir variables locales de una directiva con los datos que deben sobrevivir a ella. No introducimos digest, watchers, formularios complejos ni directivas personalizadas; se estudian después.

### Predice primero

Si visible empieza en false, piezas contiene A/B y nota es «Revisar», anota qué aparece al inicio, qué cambia tras una pulsación y qué cambia tras editar la nota a «Listo». ¿Se borran los paquetes al retirar la señal?

<details>
<summary>Ejemplo guiado y comprobación de variantes</summary>

Fragmentos de papel de un módulo histórico ficticio. No incluyen bibliotecas ni implican abrir un sitio. No hay otros controladores o propiedades.

~~~javascript
var app = angular.module('envios', []);
app.controller('PanelCtrl', function() {
  this.visible = false;
  this.piezas = ['A', 'B'];
  this.nota = 'Revisar';
});
~~~

~~~html
<div ng-app="envios" ng-controller="PanelCtrl as panel">
  <p ng-if="panel.visible">Aviso activo</p>
  <ul><li ng-repeat="pieza in panel.piezas">{{pieza}}</li></ul>
  <button type="button" ng-click="panel.visible = !panel.visible">Cambiar aviso</button>
  <label>Nota <input type="text" ng-model="panel.nota"></label>
  <p>{{panel.nota}}</p>
</div>
~~~

| Momento | Señal | Entradas | Nota en campo y párrafo |
|---|---|---|---|
| Inicial | Ausente | A, B | Revisar |
| Primera pulsación | Presente | A, B | Revisar |
| Editar nota | Presente | A, B | Listo |
| Segunda pulsación | Ausente | A, B | Listo |

Cambia ahora la lista inicial a `[]`: no esperes ninguna entrada. Cambiar la lista no indica por sí mismo que la señal se active. Si alguien reemplaza la asignación de ng-click por `panel.visible = true`, la primera pulsación parece funcionar, pero la segunda no vuelve a ocultar la señal. Detecta el fallo haciendo dos pulsaciones y vuelve a la inversión lógica.

![Cuatro directivas y datos independientes de la vista.](../assets/mapa-04.svg)

</details>

**Diagnóstico:** contrasta estado inicial, transición y reversión antes de corregir una expresión. Si las filas no aparecen, examina colección y nombre local; si aparece una nota pero no cambia, distingue propiedad del campo y propiedad del párrafo. La ausencia de señal no es autorización o seguridad. **Cuándo:** al leer una pantalla antigua, preparar casos de regresión y migrar; nunca recomendamos un proyecto nuevo con AngularJS sin soporte.

## Prácticas independientes

Traza sin ejecutar, con los datos exactos y sin mirar rectificaciones. Los grupos se leen por separado.

### 1 · Fácil — dos decisiones de vista

Una vista usa `<p ng-if="caja.activa">Disponible</p>` y `<li ng-repeat="item in caja.items">{{item}}</li>` (la segunda etiqueta está dentro de una lista). El alias caja señala una instancia.

- Caso A: activa=true; items=['R1','R2'].
- Caso B: activa=false; items=['R3'].
- Caso C: activa=true; items=[].

Entrega presencia de señal y entradas de lista en cada caso. Explica por qué la señal y la existencia de entradas son decisiones distintas.

**Aceptación:** tres trazas completas, distingue lista vacía y condición verdadera.

### 2 · Intermedia — repara una acción

Alias sala; estado inicial `this.abierta = true;`. La pantalla usa `<p ng-if="sala.abierta">Abierto</p>` y un botón con `ng-click="sala.abierta = false"`. El requisito es alternar la señal en cada pulsación. Conserva el estado inicial y el párrafo; corrige únicamente la expresión del botón. Traza estado inicial, dos pulsaciones y, para otro ensayo, empieza en false y pulsa una vez.

**Aceptación:** expresión corregida, cuatro transiciones/trazas justificadas; la primera coincidencia no basta.

### 3 · Difícil — dos campos y una vista

Un editor ficticio tiene este controlador:

~~~javascript
var app = angular.module('fichas', []);
app.controller('EditorCtrl', function() {
  this.titulo = 'Inicial';
  this.nota = 'Pendiente';
});
~~~

~~~html
<div ng-app="fichas" ng-controller="EditorCtrl as editor">
  <label>Título <input type="text" ng-model="editor.nota"></label>
  <p>{{editor.titulo}}</p>
  <p>{{editor.nota}}</p>
</div>
~~~

El requisito es que editar el título actualice título y conserve nota. Diagnostica qué propiedad escribe el campo; conserva controlador, alias y ambos párrafos. Corrige un único atributo. Entrega para original y corregido el par de propiedades después de escribir «Nuevo» y después «Final». Haz explícita la diferencia entre el campo visible y el dato que altera. No inventes otros campos o acciones.

**Aceptación:** dos ensayos con dos valores y estado preservado de nota, cambio mínimo, contraste de versión defectuosa y corregida.

## Comprueba y repasa

Autonomía 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta. Guarda aparte la disponibilidad de entorno.

- **24 h:** `<p ng-if="vista.listo">Listo</p>`; listo=false y luego true. Traza ambos estados sin cambiar el texto de la señal.
- **7 días:** panel.cods=['X','Y']; lista con `ng-repeat="codigo in panel.cods"` y texto `{{cod}}`. Sin otra propiedad cod, corrige solo la interpolación y predice con X/Y y una lista vacía.
- **30 días:** un botón alterna panel.abierto, inicial true. Un mantenimiento propone fijar false en lugar de invertir. Decide si aceptarías: traza dos pulsaciones y comprueba también inicial false con una pulsación. La nota «Pendiente» de panel debe seguir intacta.

[Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-04) · [Pistas](../practicas/04-pistas.md) · [Rectifica tu solución](../practicas/04-rectifica-tu-solucion.md).

**Verificación:** contraste documental, código JavaScript revisado sintácticamente y traza acotada; no ejecución de AngularJS, DOM real ni observaciones de aprendizaje. Consulta [evidencia](../verificacion/README.md) después de intentar.

Fuentes históricas oficiales: [ngIf](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngIf.js) · [ngRepeat](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngRepeat.js) · [ngClick](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngEventDirs.js) · [ngModel](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngModel.js).

**Siguiente:** [capítulo 05](05-clases-estilos-opciones-y-plantillas.md). El módulo 2 incluye los capítulos 03–06; su evaluación corresponde después de completar los cuatro.
