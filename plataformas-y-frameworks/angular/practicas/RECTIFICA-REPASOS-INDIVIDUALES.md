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
