# Evidencia técnica · Ruby on Rails

[← Portada](../README.md). No consultes este registro antes de resolver las prácticas.

Corte 02/01/2027. Revisados capítulos 01–02 con las fuentes oficiales de Rails 8.1 y el índice histórico. Ruby, rails y bundle no están disponibles en el entorno aislado consultado; no se instalaron. No se ejecutaron los bloques Ruby ni un servidor, ni se validó en navegador la respuesta HTTP. Observación de estudiantes pendiente.

## Contraprueba de diseño

Ejecuta desde la raíz con Python 3: `python3 plataformas-y-frameworks/ruby-on-rails/verificacion/verificar_modelo_01_02.py`. Su código modela el resultado de las tarjetas y despacho, no representa el runtime Ruby/Rails. Resultado real: 16/16 contrastes lógicos. Capítulo 01: cifra fija acierta por coincidencia para capacidad 6 y ocupación 1, falla para ocupación 6 y al corregir la representación recupera cero. Capítulo 02: ruta existente, cambio de texto, ruta desconocida, restauración; los modelos distinguen estado y cuerpo, no ejecutan HTTP. Las comprobaciones de versión se resolvieron documentalmente: A insuficiente, B cumple base, C comando ausente. El caso de puerto incorrecto no permite certificar conexión.

Revisados los enunciados y sus soluciones con datos literales. Las prácticas son resolubles mediante fichas sin requisitos futuros. Pruebas originales–mutantes–restauradas del framework siguen pendientes; jamás se consideran sustituidas por este contraste.

Los tres SVG se renderizaron a 380 px y se inspeccionaron visualmente en entorno local; etiquetas y contraste legibles. No es revisión del render de GitHub. El módulo inicial cierra en 04: la señal de evaluación acumulativa ausente es esperada mientras 03–04 no estén publicados. No se inventa una evaluación de cierre anticipada.
