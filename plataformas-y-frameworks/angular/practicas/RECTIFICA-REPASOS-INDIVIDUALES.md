# Rectifica los repasos individuales

Consulta solo después de resolver los casos. Son resultados documentales esperados, no observaciones de estudiantes.

<a id="capitulo-01"></a>

## Capítulo 01

[Regresa al capítulo](../capitulos/01-que-es-angular-y-primera-app.md).

- 24 h: HTML marca párrafo Puerta 2, CSS controla su color, programación responde al botón; el navegador presenta el contenido.
- 7 días: cambia title en el HTML anfitrión a Vivero de prueba; cuerpo Quedan 4 plantas intacto.
- 30 días: cambia la etiqueta de apertura y cierre en el anfitrión a panel-patio para coincidir con selector. Aparece Sala 4 si el resto funciona; cambiar solo el texto no repara montaje.

<a id="capitulo-02"></a>

## Capítulo 02

[Regresa al capítulo](../capitulos/02-componentes-plantillas-y-estilos.md).

- 24 h: p seleccionado por la regla, «8 puestos» azul marino. Sustituye p por h1 para seleccionar Mercado; no se impone color explícito al párrafo con esa regla.
- 7 días: template del archivo TypeScript pasa a Cupo 7; title del HTML a Agenda semanal; h1 Taller permanece.
- 30 días: selector pasa a punto-info, luego cambia p por h1 en la regla CSS. Primero recupera el montaje (p azul), después corrige que solo h1 tenga la declaración azul. Mantén el resto intacto. No mezcles el diagnóstico de montaje con el de apariencia.

Si fallaste, vuelve al concepto anterior y cambia un dato antes de volver a comparar. Registra ayuda y entorno.

<a id="capitulo-03"></a>
## Capítulo 03

[Regresa al capítulo](../capitulos/03-estado-datos-y-eventos.md).

- 24 h: después de dos clics queda 3; lee `{{ cantidad() }}` si la señal se llamó cantidad.
- 7 días: `[disabled]="cantidad() === 2"`; desde cero, mostrar 1, 2 y 2; la pestaña Visita no cambia.
- 30 días: defectuoso 6→5→5; repara `this.cantidad.set(this.cantidad() - 1)` si el nombre de señal es cantidad. Repite 6→5→4 y luego hasta cero, bloqueado.

<a id="capitulo-04"></a>
## Capítulo 04

[Regresa al capítulo](../capitulos/04-condiciones-listas-e-identidad.md).

- 24 h: una fila Reloj, clave 12, sin aviso.
- 7 días: (8,Fotos),(1,Fotos) → (1,Fotos),(8,Fotos) → (1,Fotos),(8,Planos), claves IDs estables.
- 30 días: cero debe mostrar aviso, uno no; el defecto hace lo contrario. Corrige a length === 0 y verifica que con dos tampoco aparece aviso.

<a id="capitulo-05"></a>
## Capítulo 05

[Regresa al capítulo](../capitulos/05-comunica-componentes-con-entradas-y-salidas.md).

- 24 h: Lago baja de padre a hijo como entrada; al pulsar, Lago sube como salida. Padre cambia Ninguna a Lago.
- 7 días: la entrada del segundo hijo pasa de 8 a 12 sin emisión. La selección anterior permanece; al pulsar la segunda, se emite 12.
- 30 días: sustituye el argumento fijo por $event en ambas escuchas necesarias. Pulsar A no detecta el defecto, B sí; después de corregir, B produce B y A produce A.

<a id="capitulo-06"></a>
## Capítulo 06

[Regresa al capítulo](../capitulos/06-directivas-host-y-accesibilidad.md).

- 24 h: clase presente y aria-pressed="true"; reflejan la entrada actual.
- 7 días: desde false, true, false, true; clase presente, ausente, presente y atributo true, false, true. Nombre Marcar constante.
- 30 días: con false el contorno no debería aplicarse (la clase fija true lo deja). Recupera lectura de la entrada en el enlace de clase; con true la clase reaparece. El atributo representa estado en los dos casos y no sustituye el contraste visual. Comprueba ambos, no solo true.

<a id="capitulo-07"></a>

## Capítulo 07

[Regresa al capítulo](../capitulos/07-pipes-filtros-y-ordenamiento.md).

- 24 h: vista 8 COCO; fuente 8,1.
- 7 días: claves 4,2,9; fuente 9,2,4.
- 30 días: con sort original, fuente 3,7. Recupera [...lista].sort(...) para devolver 3,7 y conservar 7,3; comprueba ambos arreglos.

<a id="capitulo-08"></a>

## Capítulo 08

[Regresa al capítulo](../capitulos/08-servicios-e-inyeccion.md).

- 24 h: ambas 4,3,2,1.
- 7 días: ambas 3,1,1; botón inactivo desde 1.
- 30 días: retira proveedor local; las dos vistas leen la raíz desde inicio de una sesión nueva. Alterna tres consumos de uno desde 3 y un intento posterior: 3,2,1,0,0 en ambas.

<a id="capitulo-09"></a>

## Capítulo 09

[Regresa al capítulo](../capitulos/09-ciclo-de-vida-limpieza-y-resize.md).

- 24 h: Medición 960, Medición 810, Panel retirado, ningún mensaje a 750.
- 7 días: amplia a 510, amplia a 500, estrecha a 499, amplia a 501; tras cerrar no hay actualización a 420.
- 30 días: quedan dos escuchas registradas; un evento produce dos mediciones aun cerrado. Añade ngOnDestroy con removeEventListener y misma función; repite y verifica cero mediciones cerradas.

<a id="capitulo-10"></a>

## Capítulo 10

[Regresa al capítulo](../capitulos/10-rutas-navegacion-y-paginas-hijas.md).

- 24 h: /sala → /sala/mapa, Exposición y Mapa; /sala/horario conserva dirección, Exposición y Horario.
- 7 días: /sala → /sala/horario; /sala/mapa sigue Mapa; /sala/horario sigue Horario. full preserva los dos destinos explícitos.
- 30 días: /horario lleva a NoEncontrada; cambia el enlace a /sala/horario y verifica Exposición con Horario. /horario sigue inválida, no se crea una ruta ficticia para ocultar el defecto.

<a id="capitulo-11"></a>
## Capítulo 11

[Retorno](../capitulos/11-guards-resolvers-y-carga-diferida.md). 2 no, 3/4 sí. 0 cancela al hijo, 1 lo activa y resuelve Mapa listo. Con 3 va a /a, no a /b; ningún permiso del cliente autoriza datos privados por sí solo.

<a id="capitulo-12"></a>
## Capítulo 12

[Retorno](../capitulos/12-formularios-dirigidos-por-plantilla.md). 1 y 5 válidos; 0 y 6 no. Último 3,3,2. Cambia método a <=4 y entero: 4 sí,5 y 3.5 no; conserva resultado.
