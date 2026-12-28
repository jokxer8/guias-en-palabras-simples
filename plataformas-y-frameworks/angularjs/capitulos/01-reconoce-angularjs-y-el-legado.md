# 01 · Reconoce AngularJS y el legado

[← Portada](../README.md) · [Preparación](../PREPARA-TU-ENTORNO.md) · [Plan Maestro](../PLAN-MAESTRO.md)


Imagina que te entregan las instrucciones de una cartelera de turnos de un taller ficticio. Quieres saber de dónde salen las letras que ves en la pantalla, y si puedes arreglarla sin poner en riesgo el taller. Este capítulo te enseña a reconocer una tecnología histórica y decidir cómo estudiarla sin arrancarla.

**Capacidad observable:** separar indicio, versión confirmada y decisión de mantenimiento; justificar por qué un caso nuevo no se trata como un legado existente. Requisitos: ninguno técnico. Empieza imaginando qué harías antes de encender un equipo antiguo que te prestan.

## Las piezas de una página

Una página web se compone de instrucciones que un navegador interpreta. HTML describe estructura (encabezados, párrafos, controles); CSS describe apariencia; JavaScript permite expresar reglas y modificar el estado, como el turno mostrado. Un **framework** ofrece reglas y piezas para organizar ese trabajo: no es un lenguaje nuevo. El **editor** abre el texto de un archivo; un navegador interpreta una página. Para reconocer tecnología basta leer texto, no ejecutarlo.

Un atributo HTML añade información a una etiqueta. Por ejemplo, en la escritura `<p>Turno 2</p>`, las marcas entre < y > nombran un párrafo, y la barra / en su cierre indica dónde termina. Un atributo histórico como `ng-app="taller"` asocia un fragmento HTML a una aplicación AngularJS llamada taller (se estudiará en 02); las comillas encierran el texto del nombre. Es un indicio de AngularJS 1.x, no una prueba del número de versión ejecutado.

La versión indica qué edición de la herramienta está presente. `1.8.3` es una versión histórica de AngularJS; comprobarla en un inventario o archivo autorizado ayuda a reconocerla. No concluyas que existe solo por ver un nombre. Angular moderno tiene una familia y documentación diferentes; no cambies nombres suponiendo que son compatibles.

**Legado**: sistema existente que aún requiere mantenimiento. **Fin de soporte**: quienes mantenían oficialmente el producto ya no garantizan correcciones. AngularJS terminó soporte oficial en enero de 2022. Que la página siga funcionando no garantiza seguridad, y un nombre moderno no acredita una versión vigente. Para desarrollo nuevo selecciona una tecnología mantenida; para legado documenta, aísla y planifica migración.

### Predice primero

Caso de la cartelera: el inventario autorizado indica AngularJS 1.8.3, y el archivo contiene el atributo ng-app. El equipo necesita conservar turnos ficticios, pero te pide una nueva cartelera pública. Anota si esos dos encargos merecen la misma decisión y qué evidencia podría faltar.

<details>
<summary>Ejemplo guiado: observación y modificación</summary>

El inventario confirma una versión histórica para esta ficha de caso, no el entorno actual. El atributo permite localizar el punto de inicio de la aplicación. Para el mantenimiento de lo existente, leer primero y conservar una copia autorizada, con un plan de migración. Para el nuevo sitio, evitar AngularJS. Si el inventario solo dijera «Angular», sin versión, registrar desconocido y pedir evidencia documental antes de decidir.

**Cambio controlado:** sustituye solo el inventario por «desconocido», conserva ng-app. Ya no puedes anotar 1.8.3 como confirmado. Aún puedes recomendar lectura y aislamiento de la copia; no arranques servidores para identificarla.

**Error habitual:** equiparar "parece Angular" con "usa AngularJS 1.8.3". El síntoma es un informe que da un número de versión sin fuente. Localiza la evidencia que lo respalda; si no existe, marca pendiente y no simules certeza. Comprueba que el número desapareció del informe, pero el indicio sigue documentado.

![Identifica evidencia antes de decidir.](../assets/mapa-01.svg)

</details>

## Prácticas independientes

Escribe primero tu predicción y cómo comprobarías cada decisión; trabaja en papel o notas ficticias, sin ejecutar un legado. Abre las ayudas solo cuando las necesites.

### 1 · Fácil — reconocimiento

Una ficha A indica HTML con ng-app y versión desconocida; una ficha B indica AngularJS 1.8.3 en inventario autorizado. Escribe para cada una si la tecnología es indicio o versión confirmada, y qué fuente necesitarías si falta confirmación.

**Aceptación:** distingue ambos grados de certeza y no propone ejecutar.

### 2 · Intermedia — decisión

Un archivo de catálogo de objetos contiene CSS y JavaScript sin atributo ng-app; su inventario menciona «Angular» sin versión. Otro archivo de agenda antigua contiene ng-app y un inventario autorizado AngularJS 1.7.9. El objetivo es un producto nuevo público de agenda. Clasifica la evidencia de ambos y explica qué decisión tomarías sobre la tecnología de ese producto y qué conservarías para estudiar el legado.

**Aceptación:** no atribuye versión al primero, reconoce el segundo como legado, distingue continuidad del mantenimiento de una decisión nueva.

### 3 · Difícil — diagnóstico

Recibes un informe: «Sitio X funciona, usa ng-app y es AngularJS 1.8.3 seguro». El inventario de X solo dice «AngularJS, versión pendiente»; no tienes autorización para arrancarlo ni datos de producción. Construye informe corregido de tres líneas: evidencia, límite de conocimiento, acción. Compara con un sitio Y cuyo inventario sí confirma AngularJS 1.8.3 pero no ha sido probado. Explica cómo detectas una conclusión que no se desprende de los datos y qué conservarías.

**Aceptación:** diferencia versión desconocida/confirmada y funcionamiento/seguridad no verificados; no ejecuta, publica ni descarga dependencias.

## Comprueba lo aprendido y vuelve a practicar

**Autonomía formativa:** 0 sin resolver, 1 con solución, 2 con pistas, 3 sin ayuda, 4 explica y adapta. Registra aparte la ejecución pendiente. Repite con otros datos si consultaste la solución.

- **24 h:** ficha A con ng-app sin versión, B con inventario AngularJS 1.6.0. Identifica qué puede afirmarse y qué no.
- **7 días:** un catálogo legado muestra ng-app y su inventario 1.8.3; una solicitud nueva exige un sitio público. Escribe dos decisiones distintas y su causa.
- **30 días:** un informe da por seguro un portal que carga sin error y dice «AngularJS, versión pendiente». Corrige su campo de seguridad y define la evidencia que solicitarías sin iniciar la aplicación.

[Rectifica los repasos después de intentarlos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-01).

[Pistas](../practicas/01-pistas.md) · [Rectifica tu solución](../practicas/01-rectifica-tu-solucion.md).

**Verificación:** revisión documental y traza de papel; no se ejecutó AngularJS ni se observó aprendizaje con estudiantes. La lectura no equivale a una prueba del navegador.

Fuentes: [Estado oficial de soporte](https://docs.angularjs.org/misc/version-support-status) · [Angular actual](https://angular.dev/overview) · [Versión histórica 1.8.3](https://github.com/angular/angular.js/tree/v1.8.3).

**Siguiente:** [Siguiente · capítulo 02](02-relaciona-modulos-controladores-y-vistas.md)
