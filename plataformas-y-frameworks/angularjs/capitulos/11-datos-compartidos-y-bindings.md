# 11 · Datos compartidos y bindings @, <, =, &

[← Capítulo 10](10-inyeccion-providers-y-decoradores.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente 12](12-formularios-y-validacion.md)

En un visor legado de libros, la portada muestra un nombre, recibe una ficha y comunica una selección. Si modifica la ficha directamente, otra pantalla puede cambiar sin pedirlo.

**Capacidad observable:** Distinguir cuatro contratos de bindings y explicar por qué una entrada de objeto no protege sus propiedades. **Requisitos:** lectura de [capítulo anterior](10-inyeccion-providers-y-decoradores.md); [preparación opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

- AngularJS 1.8.3 carece de soporte; esto es lectura de código legado, nunca una aplicación nueva ni instalación. Relee [03](03-reconoce-componentes-y-sus-alias.md) para componente y alias, [08](08-scope-digest-watch-enlaces-y-eventos.md) para ámbito y digest.
- `bindings` describe entradas y acciones del componente. `'@'` recibe texto de atributo, incluso interpolación (03). `'<'` recibe una expresión del padre en una dirección: reasignar la propiedad local no cambia el nombre del padre. Si recibe un objeto, ambos pueden apuntar al mismo objeto; modificar una propiedad compartida sí afecta al padre. `'='` enlaza una expresión asignable en ambos sentidos al sincronizar. `'&'` recibe una función que evalúa una expresión del padre con valores locales.
- En HTML, `titulo="Libro"` es texto, `ficha="vm.libro"` una expresión sobre objeto y `cantidad="vm.copias"` expresión asignable. `al-elegir="vm.selecciona(id)"` conecta una acción. Los nombres camelCase del JavaScript se convierten en atributos separados por guiones. `this.alElegir({ id: this.ficha.id })` aporta un objeto de valores locales: la clave id coincide con el parámetro de la expresión. No es una llamada directa al controlador padre.
- `$ctrl` representa el controlador del componente (03). En el padre usaremos alias vm. Los datos son sintéticos, sin servidor. Cada variante empieza desde el mismo estado.

![Padre y componente: Entrada: texto o dato; Salida: acción o escritura](../assets/mapa-11.svg)

## Ejemplo progresivo

Lee este fragmento en un módulo ficticio app ya declarado en 02:
```javascript
app.component('tarjeta', {
  bindings: { titulo: '@', ficha: '<', cantidad: '=', alElegir: '&' },
  template: '<button ng-click="$ctrl.elegir()">{{ $ctrl.titulo }}</button>',
  controller: function() {
    this.elegir = function() { this.alElegir({ id: this.ficha.id }); };
  }
});
```
En la vista padre:
```html
<tarjeta titulo="Libro" ficha="vm.libro" cantidad="vm.copias"
  al-elegir="vm.selecciona(id)"></tarjeta>
```
Estado ficticio: vm.libro={id:7,nombre:'Mapa'}, vm.copias=2; selecciona(id) conserva el ID elegido. Predice clic, reasignar ficha local a otro objeto, cambiar ficha.nombre en la referencia inicialmente compartida y asignar cantidad=3.

<details>
<summary>Después de predecir: compara</summary>

Clic selecciona 7; reasignar ficha local no reemplaza vm.libro; mutar nombre en la referencia original cambia el nombre observado por ambos; asignar cantidad=3 se sincroniza con el padre después del digest. El título es texto Libro.

</details>

## Diagnóstico

Si el padre recibe undefined, compara clave id con la expresión. Si cambia el objeto sin intención, identifica mutación de propiedad frente a reasignación. El vínculo < no congela objetos; emite acción para que el dueño del dato decida.

## Prácticas independientes

### Fácil · Revista

Componente recibe etiqueta @ con Revista y costo < desde vm.precio=8. Predice texto y efecto de reasignar costo local a 12; entrega dos trazas.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Intermedia · Fichas

vm.ficha={id:9,estado:"A"}, binding <. En ensayos separados reasigna ficha local a {id:4,estado:"B"} o modifica su estado a C. Entrega ambos resultados y propuesta sin mutación.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Difícil · Elección de caja

vm.cajas=4 con =; item < tiene id 11. Acción & al-elegir con expresión vm.guarda(codigo) pero hijo aporta {id:11}. Predice asignar cajas=2 y pulsar; repara contrato y repite ID 25.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

[Pistas graduales](../practicas/11-pistas.md) · [Rectifica tu solución](../practicas/11-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.

- **24 h:** @ con título Taller y < con número 5; reasigna local a 8.
- **7 días:** vm.objeto={id:3,estado:"nuevo"} con <; cambia estado a listo; después en ensayo separado reemplaza referencia local.
- **30 días:** salida & usa vm.recibe(clave) y locales {id:12}; corrige y contrasta 12 y 19.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-11).

**Cierre del módulo 3:** [evaluación acumulativa](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-3), [pistas](../practicas/EVALUACIONES-PISTAS.md#modulo-3), [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#b-evaluación-acumulativa-100-puntos) y [rectificación](../practicas/EVALUACIONES-RECTIFICACION.md#modulo-3). Consulta ayudas solo después del intento; refuerza capítulos previos si falla y continúa al 12.

**Fuentes primarias:** [compile.js](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/compile.js), [component](https://docs.angularjs.org/guide/component). Consultadas 02/01/2027. **Verificación:** [contraste de modelos y límites](../verificacion/README.md); no acredita ejecución del framework ni aprendizaje.

[Anterior: 10](10-inyeccion-providers-y-decoradores.md) · [Siguiente: 12](12-formularios-y-validacion.md)
