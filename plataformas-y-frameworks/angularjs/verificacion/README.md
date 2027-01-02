# Evidencia de revisión de los capítulos 01–02

**Corte: 28 de diciembre de 2026.** Evidencia del autor; consulta después de intentar las prácticas. No es una prueba de ejecución del framework ni una evaluación de estudiantes.

| Capacidad | Defecto plausible | Datos discriminantes | Método y resultado |
|---|---|---|---|
| Reconocer legado | Dar por confirmada versión por atributo, seguridad por funcionamiento | Fichas con atributo y versión ausente, versión 1.8.3 documentada sin ejecución, objetivo de nueva aplicación pública | Lectura manual separa indicio, fuente de versión, seguridad y decisión. |
| Rastrear texto | Cambiar valor o nombre equivocado | Norte/Sur con misma propiedad; módulo incorrecto; propiedad inexistente | Traza de los fragmentos exactos, 17 contrastes documentales en conjunto. |
| Reparar | Mirar solo valor e ignorar módulo o propiedad; recrear módulo | 5/9, C4/T7, Sur/Oeste, segunda creación con lista vacía | Se detectan discordancias originales y variante incorrecta; se repite traza reparada. |

Comando de repetición: desde esta guía, `python3 -B verificacion/verificar_lectura_01_02.py`. El script extrae texto de cuatro bloques JS y de HTML, contrasta nombres con reglas acotadas a estos enunciados; no interpreta JavaScript, AngularJS ni HTML como navegador. Prueba de diseño, no resultado ejecutado de AngularJS. Se comprobó sintaxis de los cuatro bloques JavaScript literales con `node --check` (Node 24.24.0/Linux); no se llamó a una biblioteca. La portada y los dos diagramas SVG se analizaron como XML y se renderizaron a 380 px con Inkscape para inspección visual.

Referencias primarias contrastadas: [fin oficial de soporte](https://docs.angularjs.org/misc/version-support-status), fuentes históricas oficiales de [módulos](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/module.ngdoc), [controladores](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/controller.ngdoc) y [enlace de datos](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/databinding.ngdoc). Se consultó el texto fuente de la versión 1.8.3 porque el sitio de documentación muestra aviso de fin de soporte y no carga el contenido de las páginas mediante lectura textual.

No se descargó AngularJS, ni se instaló software, sino que se usaron herramientas de revisión ya disponibles. Entorno de AngularJS y observaciones pedagógicas pendientes; estos objetivos son deliberadamente de lectura y razonamiento.

## Corte adicional · 29 de diciembre de 2026 (03–04)

| Capacidad | Defecto plausible y caso discriminante | Comprobación de autor |
|---|---|---|
| Alias y componente | Alias por defecto no coincide con ficha.color; valor cambiado no arregla nombre; dos instancias con estados diferentes. | Cinco fragmentos JavaScript literales de ambos capítulos pasaron sintaxis Node y se llamaron sus controladores como funciones constructoras mediante registro inerte. Se contrastó alias, plantilla, valores y objeto separado. |
| Condición y repetición | Activa verdadera con lista vacía, condición falsa con lista no vacía. | Traza de presencia y cardinalidad independiente, tres datos discriminantes. |
| Acción | Asignar falso siempre parece funcionar desde true una vez; falla en segunda pulsación y desde false. | Modelo lógico de transición correcta, mutante fijo y restaurada. |
| Edición | Escribir nota donde debería cambiar título, aunque el campo parece editable. | Contraste de pares de propiedades para Nuevo y Final, mutante y reparación. |

Desde esta carpeta ejecuta `python3 -B verificacion/verificar_lectura_03_04.py` **después de resolver** los retos. Resultado: 33 contrastes acotados; 5 fragmentos JavaScript literales con `node --check` y ejecución de funciones constructoras (Node 24.24.0/Linux). El registro es un objeto inerte, no AngularJS; no interpreta expresiones de plantilla, ng-model, directivas ni navegador. Los contrastes de estado son modelos de diseño, no pruebas de comportamiento del framework. No se instaló ni descargó AngularJS.

Fuentes oficiales históricas: [componentes](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/component.ngdoc), [ngIf](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngIf.js), [ngRepeat](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngRepeat.js), [ngClick](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngEventDirs.js) y [ngModel](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngModel.js). En ese corte, el módulo 2 (03–06) aún estaba abierto. Pruebas reales del framework y observación pedagógica pendientes.

## Corte adicional · 30 de diciembre de 2026 (05–06)

| Capacidad | Defecto discriminante | Evidencia de autor |
|---|---|---|
| Apariencia/selección/plantilla | ng-if oculta el texto, modelo dirige edición a nota, plantilla fija no cambia con datos | Modelo acotado de presencia, tamaño, clase, pares elegida/nota, contenido en caché simulado; contrastes originales y reparados. |
| Contrato de directiva | Confundir atributo, dependencia y controlador de negocio | Se extraen los objetos devueltos de los bloques JavaScript literales mediante registro inerte y se verifica require, restrict y nombre. |
| Dirección de transformación | Formatter transforma al mostrar pero no al guardar; parser solo en la dirección contraria | Node ejecuta las funciones registradas en listas parser/formatter simuladas con b7, c9 y número 75 (comprobación defensiva); se contrasta cambio de lista y restauración literal. |
| Módulo 2 | Botón fijo falla al alternar; campo usa propiedad equivocada; instancias distintas | Casos de dos pulsaciones, dos elecciones, dos objetos controladores construidos aparte; modelo conceptual, no framework. |

Desde esta ruta, después de intentar los retos, ejecuta `python3 -B verificacion/verificar_lectura_05_06.py`. Resultado: 54 contrastes acotados, incluidos dos SVG válidos; cuatro bloques JavaScript literales de los capítulos y evaluación con `node --check` y ejecución de funciones mediante registro inerte (Node 24.24.0/Linux). Las llamadas no usan ningún AngularJS, DOM, caché de navegador, digest ni ciclo real de ngModel. Los dos SVG se renderizaron con Inkscape a 380 px y se inspeccionaron visualmente. No se instaló la biblioteca. La evaluación del módulo 2 ya está disponible; su efectividad con lectores, AngularJS runtime y navegador siguen pendientes.

Fuentes primarias contrastadas en la versión v1.8.3: [ngClass](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngClass.js), [ngStyle](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngStyle.js), [ngOptions](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngOptions.js), [ngInclude](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngInclude.js), [script de plantilla](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/script.js), [ngModel/NgModelController](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/directive/ngModel.js), [directivas](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/directive.ngdoc).

## Corte adicional · 31 de diciembre de 2026 (07–08)

| Capacidad | Defecto discriminante | Evidencia de autor |
|---|---|---|
| Presentación y selección | Confundir el dato con el texto filtrado o comparar exactamente cuando se busca contenido | Modelo ASCII acotado: cuatro listas y búsquedas, tamaño/lista original preservados; cuatro pares de vistas de cadenas. |
| Filtro propio | Invertir prefijo y cadena; transformar también número | Tres bloques JavaScript literales comprobados con Node; la función etiqueta/rotulo distingue posición de prefijo y 17 sin convertir. Se ejecutan original, variante y restauración. |
| Alcance y watch | Confundir propiedad local y objeto compartido; contar inicialización | Modelo de tres escrituras en ámbitos y tres trazas de observaciones; callback literal con conteo 0/1/2 frente a 1/2/3 sin guardia; restablecimiento reproduce resultado inicial. |
| Eventos | Broadcast desde la hoja no alcanza a sus ancestros | Árbol acotado de cuatro nodos con cinco recorridos. El registro inerte invoca literalmente notifica y escucha aviso, no propaga eventos reales. |

Después de intentar las prácticas, desde esta ruta: `python3 -B verificacion/verificar_lectura_07_08.py`. Resultado: **40 contrastes acotados**, incluidos dos SVG válidos, tres bloques JavaScript literales con `node --check` y nueve ejecuciones de registro inerte en Node 24.24.0/Linux; modificaciones de prueba en directorio temporal y restauración literal. Las reglas de búsqueda, herencia, observación y recorrido son modelos documentales con datos de los ejercicios, no llamadas a AngularJS. Los SVG se renderizaron a 380 px e inspeccionaron visualmente sin cortes. Sin AngularJS runtime, DOM, ciclo real digest, red, instalaciones ni observación pedagógica. El módulo 3 (07–11) está abierto, no se adelanta su evaluación.

Fuentes primarias contrastadas: [filtros](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/filter.ngdoc), [filter](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/filter/filter.js), [scope](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/scope.ngdoc), [rootScope](https://github.com/angular/angular.js/blob/v1.8.3/src/ng/rootScope.js) y [directivas](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/directive.ngdoc).

## Corte adicional · 1 de enero de 2027 (09–10)

| Capacidad | Defecto discriminante | Evidencia de autor |
|---|---|---|
| Constante, factory, service y consumidor | Factor fijo coincide inicialmente; cambiar el factor muestra divergencia, cero no basta. | JavaScript literal en registro inerte, valores 14/21, 8/12, mutante 14/12 y restauración; constructor aviso, cero. |
| Configuración, proveedor y decorador | Etiqueta fija ignora nueva unidad; la configuración por defecto no detecta. | JavaScript literal en registro inerte, configuración F/R, adaptación fija F bajo R, restauración y caso C; llamadas manuales, no fases reales de AngularJS. |
| Prácticas | Regla duplicada, unidad incorrecta, nombre/orden y prefijo literal. | Contrastes acotados independientes de productos, estados, nombres y categorías; no ejecución de framework. |

Después de intentar las prácticas, ejecuta desde esta ruta `python3 -B verificacion/verificar_lectura_09_10.py`. Resultado: **26 contrastes acotados**, incluidas 9 ejecuciones de JavaScript literal y 9 comprobaciones de sintaxis (Node 24.24.0/Linux; registro inerte, no inyector real) y XML de dos SVG, renderizados a 380 px con Inkscape y revisados visualmente. Sin AngularJS, DOM, instalación ni prueba de aprendizaje. Módulo 3 (07–11) en curso, no se adelanta evaluación. Fuentes primarias: [servicios](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/services.ngdoc), [inyección](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/di.ngdoc), [proveedores](https://github.com/angular/angular.js/blob/v1.8.3/docs/content/guide/providers.ngdoc).

## Módulo 3 cerrado; capítulo 12 publicado · 2 de enero de 2027

`node verificacion/verificar_lectura_11_12.mjs` desde la carpeta de la guía: Node v24.24.0, 10 contrastes independientes de lógica JavaScript correctos. No prueban bloques literales del framework. Detectan, según la ruta, omisión de igualdad o de regla de enteros, escritura de propiedad compartida frente a reemplazo, clave local distinta y conservación del último envío. Los cuatro diagramas de estas dos rutas tienen XML válido y se renderizaron con Inkscape a 380 px para revisar proporción y legibilidad; se corrigieron flechas que sugerían una secuencia en lugar de alternativas. Se diferencian trazas conceptuales y ejecución: no se instaló Angular ni AngularJS, no se verificó compilación TypeScript, inyector, navegación, validadores integrados, digest, DOM o interacción real del navegador; tampoco aprendizaje. El cierre tiene evaluación y rectificación específicas; módulo 4 comienza en 12.
