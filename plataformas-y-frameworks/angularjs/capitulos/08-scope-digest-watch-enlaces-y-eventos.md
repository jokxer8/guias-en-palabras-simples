# 08 · Scope, digest, watch, enlaces y eventos

[← Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 07](07-filtros-y-funciones-auxiliares.md)

Una pantalla antigua tiene un encabezado con el estado y un cuadro interior que permite cambiarlo. El cuadro actualiza su texto, pero el encabezado queda atrás. ¿Es un fallo de actualización o se está escribiendo en otro ámbito? Aprende a separar propiedad, observación y notificación antes de migrar.

**Capacidad observable:** rastrear una propiedad entre ámbito padre e hijo, distinguir sustitución local de edición de un objeto compartido, interpretar el momento de una observación y elegir la dirección de un evento. **Requisitos:** [02](02-relaciona-modulos-controladores-y-vistas.md), [04](04-lee-directivas-de-presentacion-e-interaccion.md), [06](06-directivas-personalizadas-y-ngmodelcontroller.md) y [07](07-filtros-y-funciones-auxiliares.md). Solo lectura histórica AngularJS 1.8.3; no instalación ni red.

## Aprende por partes

- **Scope (ámbito)**: objeto de AngularJS que reúne datos y operaciones accesibles a expresiones de esa parte de la vista. En 02 viste `$scope`: sin alias, `{{estado}}` busca la propiedad estado en el ámbito asociado. Un ng-controller anidado crea otro ámbito que normalmente hereda propiedades del padre; primero busca las propias y luego las heredadas. No todos los ámbitos se heredan igual: los aislados tienen otro contrato, que se estudia más adelante.
- Si padre tiene `estado='Listo'` e hijo no tiene esa propiedad, ambos leen Listo. Asignar `$scope.estado = 'Pausa'` en el hijo crea su propiedad local (sombrea la del padre); padre sigue Listo. Si en cambio el padre guarda `$scope.ficha = { estado: 'Listo' }` y el hijo no redefine ficha, `$scope.ficha.estado = 'Pausa'` modifica el mismo objeto compartido. Las llaves del objeto contienen una propiedad y su valor, separados por dos puntos; el punto accede a esa propiedad. Reemplazar ficha entera en el hijo vuelve a crear una referencia local, aunque la propiedad se llame igual. No confundas con dos instancias independientes de un componente.
- **Enlace de datos:** ng-model edita la expresión que le indicaste; una interpolación presenta lo que resuelve en su ámbito. La función link de la directiva en 06 se ejecuta al enlazar la directiva, recibe su scope y puede registrar observaciones o acciones. No es lo mismo que volver a evaluar una expresión en cada actualización.
- **Digest:** AngularJS revisa expresiones observadas y puede volver a revisarlas hasta estabilizar los cambios. No ocurre una actualización automática por cada asignación JavaScript fuera de su contexto. Las directivas de AngularJS como ng-click participan en su ciclo de actualización. Para tareas externas, históricamente existía `$apply` para introducir una operación en el contexto del framework; no lo invoques indiscriminadamente desde un ciclo activo ni agregues callbacks externos en estas prácticas. Basta reconocer su propósito.
- **Watch:** `$scope.$watch('ficha.estado', function(nuevo, anterior) {...});` registra una expresión y una función que recibe nuevo y anterior. La primera llamada de un watch inicializado durante digest utiliza el valor actual como ambos argumentos; las posteriores reflejan cambios observados entre ciclos. No es una función que necesariamente se ejecuta una vez por cada escritura. Para omitir la inicialización y contar cambios hacemos `if (nuevo !== anterior)`; !==, ya visto, compara valores sin convertir tipos. `cantidad = cantidad + 1` suma uno a un número; con cero inicia un contador. Si dos escrituras transitorias vuelven al valor anterior antes de una observación estable, no garantizamos notificación intermedia.
- **Eventos de ámbito:** un mensaje con nombre y argumento se envía por la jerarquía, no cambia por sí solo una propiedad. `$scope.$on('aviso', function(evento, texto) {...});` escucha aviso; el primer argumento de la función corresponde al objeto evento (información sobre la notificación; aquí no necesitamos leerlo) y el segundo al dato enviado. `$scope.$emit('aviso', 'R1')` avisa al propio ámbito y luego a sus ancestros; `$scope.$broadcast('aviso', 'R1')` al propio ámbito y a sus descendientes. Un hermano no recibe por emitir desde otro hermano. Estas trazas no usan cancelación, propagación DOM ni seguridad.
- Para la guía, cada edición descrita ocurre en un ciclo separado y sin otro código que cambie valores. El evento no es una propiedad compartida; solo un receptor registrado que realice una escritura la modifica.

En el registro del controlador, la lista con nombre `'$scope'` y función final hace explícito qué objeto recibe el controlador (forma histórica que volveremos a estudiar en 10). Los corchetes agrupan la lista; el nombre y la función se separan con coma. La función asignada a notifica queda preparada para que el botón la llame.

### Predice primero

Padre inicia ficha.estado='Listo', cambios=0. Hijo comparte ficha sin redefinirla. La primera observación se inicializa, el hijo edita a Pausa y vuelve a editar Pausa en otro ciclo. ¿Qué lee cada ámbito y cuántos cambios cuenta el padre? ¿Qué ocurriría si el hijo redefiniese ficha por completo?

<details>
<summary>Ejemplo guiado y comprobación de variantes</summary>

~~~javascript
var app = angular.module('turnos', []);
app.controller('PadreCtrl', ['$scope', function($scope) {
  $scope.ficha = { estado: 'Listo' };
  $scope.cambios = 0;
  $scope.$watch('ficha.estado', function(nuevo, anterior) {
    if (nuevo !== anterior) {
      $scope.cambios = $scope.cambios + 1;
    }
  });
  $scope.$on('aviso', function(evento, texto) {
    $scope.mensaje = texto;
  });
}]);
app.controller('HijoCtrl', ['$scope', function($scope) {
  $scope.notifica = function() {
    $scope.$emit('aviso', 'R1');
  };
}]);
~~~

~~~html
<div ng-app="turnos" ng-controller="PadreCtrl">
  <p>{{ficha.estado}} · {{cambios}} · {{mensaje}}</p>
  <div ng-controller="HijoCtrl">
    <label>Estado <input type="text" ng-model="ficha.estado"></label>
    <p>{{ficha.estado}}</p>
    <button type="button" ng-click="notifica()">Notificar</button>
  </div>
</div>
~~~

| Observación | Estado padre | Estado hijo | Conteo padre |
|---|---|---|---:|
| Inicialización | Listo | Listo | 0 |
| Edición Pausa | Pausa | Pausa | 1 |
| Otra edición Pausa | Pausa | Pausa | 1 |

Si el hijo crea ficha propia antes de editar, el padre queda Listo y contador 0 mientras hijo lee Pausa. Al pulsar Notificar, el evento sube y el receptor del padre escribe mensaje='R1'; no edita ficha ni suma automáticamente.

![Ámbitos, observación y ruta de eventos](../assets/mapa-08.svg)

</details>

**Diagnóstico:** ante encabezado atrasado, comprueba nombre de propiedad y ámbito propietario antes de culpar al digest. Ante contador inflado, revisa si se contó la inicialización y si hubo valor diferente. Si una notificación no llega, dibuja receptor, emisor y sentido. No cambies el ciclo de actualización ni emitas eventos globales solo para ocultar una discordancia.

## Prácticas independientes

### 1 · Fácil — dos ámbitos

Padre tiene titulo='Caja' y ficha={zona:'Norte'}. Hijo hereda ambas propiedades. En un ensayo el hijo asigna titulo='Mostrador'; en otro, desde el estado inicial, cambia ficha.zona a 'Sur'. Predice valor del padre e hijo, identifica propietario y explica qué diferencia una propiedad local de un objeto compartido. Luego desde estado inicial el hijo reemplaza ficha por {zona:'Este'} y vuelve a trazar.

**Aceptación:** tres contrastes independientes; distingue reemplazo de objeto de modificación de propiedad.

### 2 · Intermedia — cuenta solo cambios observados

Un controlador observa ficha.turno, inicialmente 'M1', con cambios=0 y el watch del ejemplo (misma condición, expresión ficha.turno). Inicializa; luego en ciclos separados recibe M2, M2 y M3. Entrega tabla nuevo/anterior/conteo. El defecto consiste en sumar uno sin comparar valores dentro del listener. Predice cómo se desviaría durante inicialización y cambios, y corrige el fragmento. No presupongas que se llama al listener por la edición repetida.

**Aceptación:** distingue inicialización de cambio, dos cambios efectivos y edición repetida; repara sin añadir un nuevo contador.

### 3 · Difícil — una notificación no es un cambio automático

Árbol: raíz R, hijos A y B, y nieto C bajo A. Todos escuchan 'cierre' con un receptor que escribe únicamente su propio mensaje recibido; empiezan con mensaje propio='sin aviso'. El requisito es avisar a C, A y R, no B, cuando C termina. El legado ejecuta desde C `$scope.$broadcast('cierre', 'T5')`. C no tiene descendientes. Identifica quién recibe en original y reparado, cambia solo el método y repite desde C con 'T8'. En un tercer ensayo desde A se necesita informar a A y C, no R ni B: elige el método adecuado y da estados con 'T9'. No hay otros escuchas ni cancelaciones.

**Aceptación:** tres mensajes y conjuntos de destinatarios; explica cuándo se escribe cada mensaje, diferencia subir y bajar, no confunde con propagación DOM.

## Comprueba y repasa

Autonomía 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta.

- **24 h:** padre x=2, hijo sin x; hijo escribe x=5. Contrasta con padre ficha={x:2}, hijo modifica ficha.x a 5.
- **7 días:** watch inicia 'A', después ciclos 'B','B','C'; contador inicia 0. Justifica qué llamada no debe contarse.
- **30 días:** raíz P con ficha={codigo:'m1'}, hijo Q y hermano S. Q modifica ficha.codigo a 'n2' sin redefinir ficha, después emite 'fin' con 'n2'. P y Q escuchan y guardan mensaje local, S también escucha. Determina modelo compartido, texto de P si aplica uppercase del 07 y mensajes recibidos; repite si Q redefine ficha antes de editar. Todos comienzan sin mensaje.

[Pistas](../practicas/08-pistas.md) · [Rectifica tu solución](../practicas/08-rectifica-tu-solucion.md) · [Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-08).

**Verificación:** lectura y modelo acotado de ámbitos, observación y eventos; ejecución aislada de funciones JavaScript, no del ciclo real AngularJS. [Evidencias](../verificacion/README.md). Observación pedagógica pendiente.

Fuentes oficiales históricas: [scope](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/scope.ngdoc), [rootScope](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/rootScope.js), [directivas y link](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/directive.ngdoc).

**En curso:** módulo 3 (07–11); todavía faltan servicios, inyección y comunicación. [Siguiente → 09 · Servicios, factories y constantes](09-servicios-factories-y-constantes.md).
