# 12 · Formularios y validación

[← Capítulo 11](11-datos-compartidos-y-bindings.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · **Siguiente (pendiente):** 13 · Consulta el Plan Maestro

Un catálogo antiguo solicita un nombre de estante de tres a seis caracteres. Interesa saber por qué ocurre un error y si un envío inválido mantiene el registro anterior.

**Capacidad observable:** Leer estados de controles y detectar una validación omitida en el envío. **Requisitos:** lectura de [capítulo anterior](11-datos-compartidos-y-bindings.md); [preparación opcional](../PREPARA-TU-ENTORNO.md).

## Aprende cada pieza

- AngularJS 1.8.3 es legado sin soporte. Lee fragmentos, no descargues bibliotecas ni publiques el formulario.
- `<form name="registro" ng-submit="guardar(registro)">` registra un controlador de formulario y evalúa expresión al enviar. `name="estante"` nombra un control; `ng-model` conecta la vista al ámbito (04–06). `required` impide texto vacío; `ng-minlength="3"` y `ng-maxlength="6"` fijan límites de longitud. Usa solo letras ASCII sin espacios en estos datos para evitar ambigüedades.
- `registro.estante.$touched` significa que el campo perdió el foco. `$invalid` es estado inválido y `$valid` el válido; el signo $ pertenece al nombre. `$error.required`, `$error.minlength` y `$error.maxlength` indican pruebas fallidas. `&&` exige dos condiciones, `!` niega.
- `ng-disabled` cambia el atributo del botón; no reemplaza la condición dentro de guardar. En el comportamiento predeterminado ngModel puede dejar el valor del modelo como undefined en una entrada inválida, aunque el campo muestre texto. No confundas texto visible, modelo y último envío aceptado. `novalidate` permite que el ejemplo use el estado del formulario AngularJS para informar errores sin depender de avisos nativos; no desactiva las reglas de AngularJS. No usar este patrón como diseño nuevo.

![Control de formulario: Estado válido: registra; Error: conserva último](../assets/mapa-12.svg)

## Ejemplo progresivo

Fragmento de vista bajo un controlador de práctica:
```html
<form name="registro" ng-submit="guardar(registro)" novalidate>
  <label for="estante">Nombre del estante</label>
  <input id="estante" name="estante" ng-model="nombre"
    required ng-minlength="3" ng-maxlength="6">
  <p role="alert" ng-if="registro.estante.$touched && registro.estante.$invalid">Revisa el nombre</p>
  <button type="submit" ng-disabled="registro.$invalid">Guardar</button>
</form>
<p>{{ ultimo }}</p>
```
Dentro del controlador con $scope inyectado (02):
```javascript
$scope.ultimo = 'Sin envío';
$scope.guardar = function(formulario) {
  if (!formulario.$valid) { return; }
  $scope.ultimo = $scope.nombre;
};
```
Simula pérdida de foco y envío (o traza llamada directa a guardar) con '', AB, ABC, ABCDEF, ABCDEFG. Predice estado del control, último envío y aviso.

<details>
<summary>Después de predecir: compara</summary>

Vacío y AB inválidos, aviso tras perder foco. ABC y ABCDEF válidos, se registran. ABCDEFG inválido y último permanece ABCDEF. El error de vacío corresponde a required, el de AB a minlength y el de ABCDEFG a maxlength.

</details>

## Diagnóstico

Si siempre muestra error, verifica que el formulario y control tengan los nombres de la referencia. Si el botón se deshabilita pero guardar cambia último al llamarlo con control inválido, falta la regla interna. El código del cliente no garantiza seguridad de servidor.

## Prácticas independientes

### Fácil · Sala

Nombre de sala de 2–4 letras ASCII, obligatorio. Traza vacío,A,AB,ABCD,ABCDE con foco perdido y modifica atributos.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Intermedia · Archivo

Regla 3–5 letras, ultimo empieza Sin envío. Traza ABC, AB, ABCDE, ABCDEF y la llamada directa a guardar para cada entrada. Entrega tabla.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

### Difícil · Aviso

Formulario registro, control estante y regla 3–6. Aviso mira registro.codigo.$invalid y guardar no comprueba estado. Corrige ambos y contrasta AB, ABC, ABCDEFG, incluyendo pérdida de foco y llamada directa.

**Aceptación:** entrega todas las trazas solicitadas, explica la regla y contrasta los casos límite o las referencias indicadas; trabaja con los datos ficticios dados y conserva la predicción original.

[Pistas graduales](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md).

## Cierra tu sesión

Registra [autonomía 0–4](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md#a-evaluación-formativa-autonomía), ayuda y entorno.

- **24 h:** diferencia errores para vacío, AB, ABC, ABCDEFG.
- **7 días:** regla 2–4, último tras AB, A, ABCD.
- **30 días:** referencia registro.sala pero input name="codigo"; repara aviso y conserva validación al enviar.

[Rectifica repasos individuales](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-12).

**Fuentes primarias:** [form.js](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/form.js), [validators.js](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/validators.js). Consultadas 02/01/2027. **Verificación:** [contraste de modelos y límites](../verificacion/README.md); no acredita ejecución del framework ni aprendizaje.

[Anterior: 11](11-datos-compartidos-y-bindings.md) · [Siguiente: plan del capítulo 13](../PLAN-MAESTRO.md)
