# 02 · Relaciona módulos, controladores y vistas

[← Portada](../README.md) · [Preparación](../PREPARA-TU-ENTORNO.md) · [Plan Maestro](../PLAN-MAESTRO.md)
[← Capítulo 01](01-reconoce-angularjs-y-el-legado.md)

La cartelera de un almacén contiene el mensaje «Puesto norte». La persona encargada quiere saber por qué la palabra cambia si se modifica un dato. Vamos a leer un ejemplo histórico, descubrir de dónde sale el texto y diagnosticar nombres que no coinciden.

**Capacidad observable:** seguir la identidad del módulo, controlador y propiedad del ámbito hasta el resultado; construir una variante que modifica únicamente el dato necesario. **Requisitos:** [01](01-reconoce-angularjs-y-el-legado.md), que explica HTML y texto de atributos. Recuerda qué distingue una versión histórica y por qué no ejecutaremos la copia.

## Reconoce las piezas por etapas

**A. Plantilla HTML.** Una etiqueta `<div>` agrupa contenido. `<p>` es un párrafo; sus cierres `</div>` y `</p>` indican fin de grupo o párrafo. El atributo `ng-app="almacen"` identifica módulo de la aplicación; `ng-controller="PuestoCtrl"` señala el controlador para el grupo. Estos nombres distinguen mayúsculas y minúsculas. Una plantilla es un texto con lugares para mostrar datos. Con AngularJS, `{{zona}}` son dos pares de llaves que piden mostrar el valor de la propiedad zona; fuera del framework el navegador no resuelve esa expresión. No son un dato guardado.

**B. JavaScript mínimo de lectura.** Un objeto reúne propiedades nombradas; por ejemplo, la propiedad zona puede valer el texto «Norte». Una función contiene instrucciones. `function($scope) { ... }` declara una función y nombra el objeto que recibe entre paréntesis; las llaves sencillas delimitan el cuerpo. AngularJS entrega el ámbito, `$scope`, donde el controlador coloca datos para la vista; el signo $ forma parte del nombre. Punto accede a una propiedad, igual asigna un valor, comillas simples delimitan texto, punto y coma termina una instrucción. Por ejemplo, `$scope.zona = 'Norte';` guarda «Norte» en la propiedad zona de ese ámbito; no lo guarda en una base de datos.

**C. Registro de la aplicación.** Módulo: colección de piezas de la app; controlador: función que prepara estado y reglas de una vista; ámbito: objeto que contiene los datos disponibles allí. `angular` es el objeto que ofrece la biblioteca histórica; `angular.module('almacen', [])` llama a module con dos argumentos separados por coma: nombre y lista vacía de módulos requeridos. Omitir esa lista, `angular.module('almacen')`, recupera el módulo existente; repetir la creación con lista vacía puede sustituir su definición. No son equivalentes.

`var app = ...;` declara un nombre para guardar el módulo. `app.controller(...)` llama a su método de registro. Entre paréntesis se pasan el nombre y una lista, delimitada por corchetes: la cadena '$scope' y la función que recibirá ese objeto. Es un modo explícito histórico de pedir ese ámbito; no requiere memorizar todavía el sistema general de inyección. Los puntos suspensivos de estas explicaciones indican fragmento omitido, **no** código literal.

**Por qué y para qué:** si no coinciden los nombres, el framework no encuentra lo registrado. Si el dato cambia pero la plantilla apunta a otra propiedad, el texto no refleja el cambio. El enlace de datos es la conexión entre modelo y vista; no equivale a almacenar en disco. Leeremos interpolación, que muestra un valor; la edición desde controles se tratará más tarde.

### Predice primero

Con módulo almacen, controlador PuestoCtrl y propiedad zona = «Norte», ¿qué texto esperas en una vista que contiene «Puesto {{zona}}»? ¿Qué cambiaría si el controlador asignara «Sur» sin modificar nombres? Anota la predicción antes de abrir el ejemplo.

<details>
<summary>Ejemplo guiado: observación y modificación</summary>

**Lectura de dos fragmentos que pertenecerían a un proyecto histórico aislado.** No son una página completa ni una instrucción para cargar AngularJS. No hay biblioteca, servidor ni ejecución.

~~~html
<div ng-app="almacen">
  <div ng-controller="PuestoCtrl">
    <p>Puesto {{zona}}</p>
  </div>
</div>
~~~

~~~javascript
var app = angular.module('almacen', []);
app.controller('PuestoCtrl', ['$scope', function($scope) {
  $scope.zona = 'Norte';
}]);
~~~

Traza: módulo almacen creado; PuestoCtrl registrado en él; grupo HTML vinculado con ese controlador; propiedad zona del ámbito vale Norte; salida esperada si la biblioteca se carga correctamente: «Puesto Norte». Sustituye solo Norte por Sur. La traza produce «Puesto Sur» sin modificar plantilla. Mantén el nombre zona.

**Comprobación de fallo:** si el párrafo pidiera `{{sector}}` (propiedad inexistente en este ámbito ficticio), no mostraría Norte; la interpolación carece del valor pedido. Si ng-app nombrara otro módulo no definido, el inicio fallaría; no confundirlo con dato vacío. Para diagnosticar, primero compara módulo, después controlador y finalmente propiedad; cambia solo una condición, regresa al caso normal y comprueba ambos valores. Si la página muestra las llaves tal cual, no asegures que AngularJS está funcionando: quizá es HTML sin procesar. No ejecutes un sitio para demostrarlo.

**Cuándo usarlo:** al leer código de legado para localizar un dato o diseñar una prueba de regresión de migración. No uses AngularJS en una nueva aplicación pública.

![El módulo registra controlador y la plantilla muestra dato del ámbito.](../assets/mapa-02.svg)

</details>

## Prácticas independientes

Escribe primero tu predicción y cómo comprobarías cada decisión; trabaja en papel o notas ficticias, sin ejecutar un legado. Abre las ayudas solo cuando las necesites.

### 1 · Fácil — traza

Datos: módulo sala, controlador SalaCtrl, propiedad turno con valor «3» como texto. Plantilla: `<p>Turno {{turno}}</p>` dentro del grupo vinculado correctamente. Traza las tres identidades y el texto que esperas; repite cambiando únicamente el valor a «8».

**Aceptación:** dos trazas distintas, mismo módulo/controlador/propiedad; no afirma ejecución.

### 2 · Intermedia — lectura y reparación

Un fragmento ficticio tiene `<div ng-app="taller"><div ng-controller="MesaCtrl"><p>Mesa {{mesa}}</p></div></div>`. La declaración JavaScript es:

~~~javascript
var app = angular.module('taller', []);
app.controller('MesaCtrl', ['$scope', function($scope) {
  $scope.numero = '5';
}]);
~~~

Conserva el HTML, el módulo y el controlador. Identifica la discordancia, escribe la línea de asignación corregida y predice qué se vería para 5 y 9. Marca dónde permanece la propiedad numero en la versión original.

**Aceptación:** modifica solo la propiedad asignada, conserva identidades, muestra ambas predicciones. El fragmento defectuoso no se acepta por parecer correcto.

### 3 · Difícil — transferencia y diagnóstico

Dos fichas ficticias, sin otras aplicaciones ni controladores. Revisa por separado:

~~~html
<!-- Ficha A -->
<div ng-app="archivo">
  <div ng-controller="CajaCtrl"><p>Caja {{codigo}}</p></div>
</div>
<!-- Ficha B -->
<div ng-app="bodega">
  <div ng-controller="CajaCtrl"><p>Caja {{codigo}}</p></div>
</div>
~~~

Los textos entre las marcas <!-- y --> son comentarios HTML, no visibles. Para **cada ficha por separado** únicamente existe este registro JavaScript:

~~~javascript
var app = angular.module('archivo', []);
app.controller('CajaCtrl', ['$scope', function($scope) {
  $scope.codigo = 'C4';
}]);
~~~

El requisito es conservar el módulo archivo y su controlador. Entrega tabla que indique qué ficha tiene inicio coherente y cuál no, su diagnóstico y reparación mínima. Tras reparar, prevé el texto con valor C4 y T7. Explica por qué mirar solo codigo no descubre ambas incidencias y por qué la salida predicha no valida la ejecución real.

**Aceptación:** identifica el punto de ruptura sin atribuir a la propiedad un fallo de inicio, conserva el registro, compara dos valores y registra límites.

## Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa:** 0 sin resolver, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Registra aparte la ejecución pendiente. Repite con otros datos si consultaste la solución.

- **24 h:** módulo feria, controlador FeriaCtrl, ámbito puesto='R2', plantilla `<p>Puesto {{puesto}}</p>`. Predice y cambia a R8.
- **7 días:** módulo caja creado; el HTML refiere caja y CajaCtrl; el controlador da campo etiqueta='Azul', la plantilla pide color. Conserva HTML y registro de CajaCtrl: escribe la asignación que falta y predice el caso Azul y Verde.
- **30 días:** un proyecto viejo declara módulo panel con lista vacía, registra AvisoCtrl, y vuelve a llamar a module con panel y lista vacía antes del inicio. Suponiendo que no se vuelve a registrar AvisoCtrl, explica el riesgo, propone conservar el acceso sin recrear el módulo, y qué comprobarías con mensaje «Listo» y «Espera».

[Rectifica los repasos después de intentarlos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-02).

[Pistas](../practicas/02-pistas.md) · [Rectifica tu solución](../practicas/02-rectifica-tu-solucion.md).

**Verificación:** revisión documental y traza de papel; no se ejecutó AngularJS ni se observó aprendizaje con estudiantes. La lectura no equivale a una prueba del navegador.

Fuentes: [Módulos (fuente histórica 1.8.3)](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/module.ngdoc) · [Controladores](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/controller.ngdoc) · [Enlace de datos](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/databinding.ngdoc).

**Siguiente:** [Evaluación del módulo 1](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1); después continúa con [03](03-reconoce-componentes-y-sus-alias.md).

**Cierre del módulo:** comprueba si puedes reconocer un legado, distinguir evidencia y seguridad, y rastrear y reparar los nombres hasta la plantilla ante datos diferentes. Consulta la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md), el [encargo independiente](../practicas/EVALUACIONES-ACUMULATIVAS.md#modulo-1) y el [refuerzo desde capítulo 01](01-reconoce-angularjs-y-el-legado.md). Solo vocabulario de 01–02 durante el intento; registra cualquier ayuda extra. Los [repasos del módulo](../practicas/EVALUACIONES-ACUMULATIVAS.md#recuperacion-1) empiezan después de terminarlo y realizar esa evaluación.
