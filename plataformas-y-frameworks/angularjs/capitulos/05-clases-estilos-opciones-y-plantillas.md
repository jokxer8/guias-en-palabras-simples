# 05 · Clases, estilos, opciones y plantillas

[← Portada](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Capítulo 04](04-lee-directivas-de-presentacion-e-interaccion.md)

Imagina que revisas un panel antiguo de turnos: un aviso debe resaltarse cuando está activo, un selector permite cambiar de turno y una ficha reutilizable muestra la selección. Al migrarlo interesa conservar el significado y no solo copiar su apariencia.

**Capacidad observable:** distinguir apariencia, lista de opciones, selección y contenido de plantilla; localizar un enlace incorrecto con dos estados de prueba. **Requisitos:** [03](03-reconoce-componentes-y-sus-alias.md) (alias y propiedad) y [04](04-lee-directivas-de-presentacion-e-interaccion.md) (condición, lista, ng-model). Lectura de AngularJS 1.8.3 sin soporte; no instalar ni ejecutar el legado.

## Aprende las piezas antes de leer la pantalla

- Una **clase CSS** es un nombre que permite aplicar reglas de apariencia. En CSS, el punto de `.resalte` selecciona elementos con esa clase; las llaves encierran las reglas y los dos puntos separan propiedad y valor: `.resalte { font-weight: bold; }` indica texto en negrita. El punto de CSS no tiene el mismo significado que el de `panel.activa`, que accede a una propiedad del objeto.
- **ng-class** acepta aquí un objeto literal escrito entre llaves: `ng-class="{'resalte': panel.activa}"`. El nombre entre comillas simples es la clave de clase; los dos puntos la relacionan con su condición. Cuando activa es true se añade resalte; cuando es false se retira. No retira el elemento como ng-if.
- **ng-style** recibe también un objeto, pero sus claves son propiedades CSS. `ng-style="{'font-size': panel.tamano}"` aplica el tamaño guardado en tamano, por ejemplo el texto `'18px'` (18 píxeles CSS). Las comillas de font-size protegen el guion del nombre; no es una resta. El dato original del panel no cambia por aplicar estilo. Usa texto explícito para comunicar el estado, no dependas solo de una apariencia.
- **Selector:** `<select>` presenta opciones y `ng-options="codigo for codigo in panel.codigos"` las obtiene de una lista. La primera palabra codigo indica el texto de la opción en este ejemplo de cadenas simples; después de for se nombra cada entrada y después de in la colección. **ng-model** guarda la selección en la propiedad señalada, no cambia la colección. Usaremos únicamente textos distintos y una selección inicial incluida en la lista; objetos y selección desconocida quedan para otra etapa.
- **Plantilla local:** `<script type="text/ng-template" id="ficha.html">` registra un fragmento HTML en la caché de plantillas de AngularJS cuando se procesa dentro de la aplicación. El atributo type indica que contiene plantilla, no JavaScript. `id` es su identificador. `ng-include="'ficha.html'"` recibe una expresión cuyo resultado es el texto ficha.html; las comillas simples internas hacen que sea texto fijo, no nombre de propiedad. En este ejemplo la plantilla está definida antes de incluirla; el fragmento incluido puede leer el alias de su ámbito padre. No uses una URL externa ni hagas solicitudes: si el nombre no coincide con lo disponible, informa que falta evidencia y no presupongas contenido cargado.

### Predice primero

En una ficha con activa=false, tamano='18px', codigos=['T1','T2'] y elegida='T1', anota si el aviso desaparece, qué opciones hay y qué texto cambia al escoger T2. Si activa pasa a true, ¿cambia la selección por ello?

<details>
<summary>Ejemplo guiado y comprobación de variantes</summary>

Se supone un único alias panel. Fragmentos ficticios para lectura, no una aplicación lista para lanzar.

~~~javascript
var app = angular.module('turnos', []);
app.controller('PanelCtrl', function() {
  this.activa = false;
  this.tamano = '18px';
  this.codigos = ['T1', 'T2'];
  this.elegida = 'T1';
});
~~~

~~~css
.resalte { font-weight: bold; }
~~~

~~~html
<div ng-app="turnos" ng-controller="PanelCtrl as panel">
  <script type="text/ng-template" id="ficha.html">
    <p>Turno {{panel.elegida}}</p>
  </script>
  <p ng-class="{'resalte': panel.activa}"
     ng-style="{'font-size': panel.tamano}">Aviso de turno</p>
  <p>Aviso activo: {{panel.activa}}</p>
  <label>Turno
    <select ng-model="panel.elegida"
            ng-options="codigo for codigo in panel.codigos"></select>
  </label>
  <div ng-include="'ficha.html'"></div>
</div>
~~~

| Entrada o acción | Clase resalte | Tamaño | Opciones | Ficha esperada |
|---|---|---|---|---|
| Inicial | No | 18px | T1, T2 | Turno T1 |
| Elegir T2 | No | 18px | T1, T2 | Turno T2 |
| Cambiar activa a true y tamano a '22px' (traza hipotética) | Sí | 22px | T1, T2 | Turno T2 |

El párrafo Aviso de turno permanece en los tres casos. Si alguien reemplaza ng-class por ng-if, desaparece cuando activa es false; el significado no es equivalente. Si cambia el modelo a una propiedad distinta, el selector puede responder sin actualizar la ficha esperada. Comprueba tanto la selección como el texto de salida.

![Mapa de apariencia, selección y plantilla](../assets/mapa-05.svg)

</details>

**Por qué y cuándo:** usa esta distinción al inventariar reglas visuales y contratos de una pantalla antes de migrarla. Una clase no concede permiso, ni una selección comprueba seguridad. Comprueba que estado y texto se entienden también sin una regla visual.

## Prácticas independientes

### 1 · Fácil — el aviso que no desaparece

Un párrafo fijo «Entrega» usa `ng-class="{'resalte': caja.urgente}"` y `ng-style="{'font-size': caja.medida}"`. Datos A urgente=false, medida='16px'; B urgente=true, medida='16px'; C urgente=true, medida='20px'. La regla resalte coloca negrita. Traza presencia, clase y tamaño para A, B y C; explica el fallo de sustituir ng-class por ng-if.

**Aceptación:** tres trazas; en particular, A conserva Entrega sin clase. No deduces el tamaño de la condición.

### 2 · Intermedia — selector sin alterar una nota

Un alias agenda tiene codigos=['M1','M2'], elegida='M1' y nota='Revisar'. La ficha pide `{{agenda.elegida}}`. El selector defectuoso contiene `ng-model="agenda.nota" ng-options="codigo for codigo in agenda.codigos"`. Para el ensayo de cambio se elige explícitamente M1 y luego M2 (no supongas la opción visual inicial del enlace defectuoso). Corrige un atributo sin cambiar datos ni ficha; traza los pares elegida/nota originales y reparados tras ambas selecciones.

**Aceptación:** las dos selecciones actualizan solo elegida en la versión reparada; nota conserva Revisar, opciones intactas.

### 3 · Difícil — ficha local y estado independiente

Un panel tiene nota='Patio' y activa=false. Las dos plantillas están registradas antes de su uso:

~~~html
<script type="text/ng-template" id="resumen.html"><p>Resumen</p></script>
<script type="text/ng-template" id="detalle.html"><p>{{panel.nota}}</p></script>
<div ng-class="{'resalte': panel.activa}" ng-include="'resumen.html'"></div>
~~~

El requisito exige mostrar la nota, siempre conservar el fragmento y resaltar solo cuando activa es true. La clase resalte indica negrita. Repara el nombre incluido sin tocar plantillas, condición ni datos. Contrasta original y corregido para Patio/falso y Aula/verdadero; explica qué ocurre con el requisito si se propone un identificador no registrado. No hagas ninguna solicitud de red.

**Aceptación:** dos estados y contraste; distingues contenido, clase del contenedor y ausencia de evidencia sobre una plantilla desconocida.

## Comprueba y repasa

Autonomía 0 sin resolver · 1 con solución · 2 con pistas · 3 sin ayuda · 4 explica y adapta.

- **24 h:** caja.activa=false/true, ng-class con resalte. Predice presencia del párrafo y clase.
- **7 días:** selector con ['R1','R2'], ng-model en panel.nota por error, vista pide panel.turno. Corrige solo el modelo. Nota inicial «Guardar», turno inicial R1; selecciona R2 y R1.
- **30 días:** caché con a.html (texto fijo «A») y b.html (texto `{{sala.codigo}}`); inclusión actual a.html, estado sala.activa true/false separado de sala.codigo='X'/'Y'. Repara inclusión y comprueba ambas combinaciones sin red, justificando por qué no cambias ng-class.

[Pistas](../practicas/05-pistas.md) · [Rectifica tu solución](../practicas/05-rectifica-tu-solucion.md) · [Rectifica repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-05).

**Verificación:** contraste documental histórico y modelos acotados; no ejecución del framework, DOM real ni aprendizaje observado. [Evidencias](../verificacion/README.md).

Fuentes oficiales históricas 1.8.3: [ngClass](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngClass.js), [ngStyle](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngStyle.js), [ngOptions](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngOptions.js), [ngInclude](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngInclude.js), [script de plantilla](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/script.js).

**Siguiente:** [Capítulo 06](06-directivas-personalizadas-y-ngmodelcontroller.md).
