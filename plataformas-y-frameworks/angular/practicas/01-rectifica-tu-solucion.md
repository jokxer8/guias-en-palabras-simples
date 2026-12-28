# 01 · Rectifica tu solución

[Capítulo](../capitulos/01-que-es-angular-y-primera-app.md) · [Pistas](01-pistas.md)

Consulta después del intento. Los resultados son modelos razonados, no ejecuciones certificadas.

## Fácil · Identificar

(a) HTML estructura el encabezado «Recepción»; (b) CSS modifica su tamaño; (c) programación responde al evento. Angular organiza y relaciona las piezas; el navegador presenta el resultado y ejecuta JavaScript. Un aviso fijo puede estar en HTML sin framework. Si llamaste a Angular un lenguaje, separa qué código se escribe (por ejemplo TypeScript) de qué herramienta lo organiza. Reintenta: una etiqueta «Piso 2», texto verde y actualizarlo al pulsar. Clasifica y explica.

## Intermedia · Aviso

En el anfitrión cambia únicamente `<title>Kiosco de lectura</title>`; en la configuración inicial usa `template: '<p>Pausa 15 minutos</p>'` y luego `template: '<p>Servicio disponible</p>'`. Mantén el selector `app-root`, clase y arranque. En ambos estados la pestaña dice Kiosco de lectura; dentro se muestra el aviso correspondiente. Vuelve a la plantilla inicial. Si ambos cambian, inspecciona los archivos y restaura title: una sustitución de texto global no discrimina contenido y pestaña. Otra solución válida puede conservar nombres del Playground siempre que coincidan y se registren. Repite con pestaña «Laboratorio» y avisos «Sin turno»/«Turno asignado».

## Difícil · Diagnóstico

El HTML contiene `<panel-turno></panel-turno>`; cambia el selector a `selector: 'panel-turno'`. El resto queda igual. Compara que el montaje ya apunta a la zona correcta; se espera «Turno 8». La segunda plantilla «Turno 9» permite comprobar que no solo se alteró un texto fijo del anfitrión. Cambiar únicamente el texto no soluciona que Angular no encuentre el selector. Si sigue vacío, revisa que el arranque use la clase Aviso y que el editor compile la versión correcta. Cambiar el anfitrión sería otra solución en un proyecto libre, pero aquí incumple la restricción expresada. Reintenta con anfitrión `<puesto-info></puesto-info>`, selector `panel-turno` y aviso «Mesa 3». Registra el cambio y el resultado esperado (o real, si ejecutas).

Registra autonomía 0–4 y entorno por separado. [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
