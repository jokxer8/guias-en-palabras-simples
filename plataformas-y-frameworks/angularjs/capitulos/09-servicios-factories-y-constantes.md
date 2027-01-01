# 09 · Servicios, factories y constantes

[← Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 08](08-scope-digest-watch-enlaces-y-eventos.md)

Imagina un antiguo portal de una biblioteca con dos pantallas que calculan días de préstamo. Una aplica siete días por libro; la otra todavía aplica cinco. Si la misma regla vive en dos controladores, corregir solo uno deja el portal incoherente. Hoy aprenderás a localizar la regla compartida, sin instalar ni ejecutar AngularJS, cuyo soporte oficial terminó en enero de 2022.

**Capacidad observable:** rastrear un servicio común, distinguir factory, service y constante, y detectar una dependencia equivocada. **Requisitos:** [02](02-relaciona-modulos-controladores-y-vistas.md), [03](03-reconoce-componentes-y-sus-alias.md), [07](07-filtros-y-funciones-auxiliares.md) y [08](08-scope-digest-watch-enlaces-y-eventos.md).

## Aprende por partes

- Un **servicio** es una pieza que AngularJS entrega a quien la necesita. Permite separar una regla o recurso común de los controladores que presentan la información. Normalmente AngularJS crea el servicio la primera vez que lo necesita y reutiliza su resultado dentro del mismo inyector (el objeto que entrega dependencias), no entre aplicaciones independientes.
- `app.constant('DIAS', 7)` registra un valor con un nombre; la coma separa nombre y valor. Las constantes también pueden utilizarse en configuración del módulo (10). No significa que un objeto registrado sea inmutable; aquí usamos un número.
- `app.factory('prestamos', ...)` registra una función creadora. La función devuelve el recurso con `return`, como en 06; el objeto devuelto tiene un método (propiedad que contiene una función) llamado plazo.
- `app.service('aviso', ...)` registra una función constructora: AngularJS crea una instancia con ella, de modo que asignar `this.texto = ...` configura una propiedad de esa instancia (03). No es necesario devolver un objeto. Ambas variantes sirven para compartir recursos; elige según el contrato ya presente.
- La lista `['DIAS', function(dias) {...}]` identifica por texto qué dependencia se entrega al argumento dias. Los corchetes encierran la lista, las comillas identifican un nombre exacto y la coma separa sus elementos. La función final recibe el argumento correspondiente a ese nombre. El parámetro local puede llamarse distinto. No se trata de variables globales.
- `return libros * dias;` devuelve el producto; el asterisco multiplica. En este ejemplo libros y días son números enteros no negativos, no hay límite ni fechas. `prestamos.plazo(2)` lee la propiedad plazo y llama a esa función con 2. Los paréntesis delimitan tanto parámetros al declarar como argumentos al llamar. La plantilla de 02 lee las propiedades del ámbito, no llama automáticamente al servicio.

### Predice primero

Dos controladores solicitan prestamos; uno calcula dos libros y otro tres. Con DIAS=7, ¿qué muestran? Si solo cambia DIAS a 4 antes de iniciar un módulo nuevo, ¿qué cambia? ¿Y si un controlador multiplica directamente por 7 sin pedir el servicio?

<details>
<summary>Ejemplo guiado y comprobación de variantes</summary>

~~~javascript
var app = angular.module('biblioteca', []);
app.constant('DIAS', 7);
app.factory('prestamos', ['DIAS', function(dias) {
  return { plazo: function(libros) { return libros * dias; } };
}]);
app.service('aviso', function() {
  this.texto = 'Plazo calculado';
});
app.controller('EntradaCtrl', ['prestamos', '$scope', function(prestamos, $scope) {
  $scope.total = prestamos.plazo(2);
}]);
app.controller('SalidaCtrl', ['prestamos', '$scope', function(prestamos, $scope) {
  $scope.total = prestamos.plazo(3);
}]);
~~~

Con la regla inicial la entrada muestra 14 y la salida 21. Con 4 obtiene 8 y 12; una regla duplicada de siete en la entrada produciría 14 y 12. La segunda versión demuestra que ambos deben depender de la pieza común. Con aviso, la propiedad texto de la instancia se mantiene independiente del cálculo. No confundas una función devuelta por factory con una instancia construida mediante service.

![Constante, factory y dos consumidores](../assets/mapa-09.svg)

</details>

**Diagnóstico:** rastrea dónde se registra la regla, qué nombre se pide y quién realiza el cálculo. Si dos pantallas divergen aun solicitando el mismo servicio, distingue entradas diferentes de reglas duplicadas. No cambies el framework ni expongas el legado para hacer esta lectura.

## Prácticas independientes

### 1 · Fácil — una regla común

Un módulo ficticio define constant('PUNTOS', 6). Su factory puntos devuelve un método total que multiplica cantidad por la constante, como el ejemplo. Un controlador usa total(5), otro total(0). Calcula ambas salidas con PUNTOS=6 y con un módulo nuevo de PUNTOS=3. Una variante fija la regla del primer controlador multiplicando por 6. Detecta cuál resultado demuestra el defecto, corrígelo e indica por qué el cero no basta para comprobarlo.

**Aceptación:** cuatro salidas correctas, variante diferenciada y reparación.

### 2 · Intermedia — recurso o instancia

Tres registros de lectura: constant('LIMITE', 8); factory('medida', function(){ return { unidad:'kg' }; }); service('rotulo', function(){ this.unidad = 'caja'; });. Un consumidor de medida lee unidad y otro de rotulo hace lo mismo. Predice qué reciben ambos y qué valor numérico entrega LIMITE. El legado cambió la factory medida para que devuelva { unidad:'caja' }; el requisito mantiene kg para medida y caja para rotulo. Repara únicamente el registro incorrecto y predice ambos resultados.

**Aceptación:** diferencia número, objeto devuelto e instancia; prueba dos consumidores sin cambiar rotulo.

### 3 · Difícil — comparte reglas, no todos los estados

En un módulo de tickets hay constant('TARIFA', 9), una factory importe que devuelve calcular(cantidad) mediante cantidad * tarifa, y dos controladores. A llama calcular(4); B llama calcular(7). Cada uno guarda su propio total en su ámbito, inicialmente sin valor. En una versión defectuosa B usa directamente 7 * 9. Traza primero ambos valores con tarifa=9. En un módulo de prueba nuevo tarifa=5: identifica qué pantalla sigue con valor antiguo y cambia solo el cálculo defectuoso. A vuelve a usar calcular(1) y guarda su total; B no vuelve a calcular. Explica por qué ambos comparten regla y no necesariamente total.

**Aceptación:** dos módulos y una edición individual; identifica defecto oculto por datos iniciales, conserva estado de B.

## Comprueba y repasa

Autonomía 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta.

- **24 h:** tarifa 8, cantidad 3; repite en módulo nuevo con tarifa 2 y compara regla duplicada de 8.
- **7 días:** factory devuelve {texto:'Norte'}, service asigna this.texto='Sur'; distingue los recursos y sus textos.
- **30 días:** dos ámbitos independientes muestran un cálculo de servicio común (capítulos 08–09); factor 4, cantidades 2 y 5. Solo el primero recalcula con 3, sin escribir el otro. Traza valores y explica por qué compartir servicio no equivale a compartir propiedad.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md) · [Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-09).

**Verificación:** lectura y JavaScript aislado mediante registro inerte; no prueba AngularJS ni el navegador. [Evidencias](../verificacion/README.md). Observación pedagógica pendiente.

Fuente oficial histórica: [servicios](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/services.ngdoc) y [recetas de proveedores](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/providers.ngdoc).

**En curso:** módulo 3 (07–11). [Siguiente → 10 · Inyección, providers y decoradores](10-inyeccion-providers-y-decoradores.md).
