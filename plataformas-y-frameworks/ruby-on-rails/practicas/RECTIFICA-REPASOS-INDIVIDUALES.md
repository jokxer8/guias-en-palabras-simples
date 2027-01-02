# Rectifica los repasos individuales

Consulta después del intento. Resultados conceptuales, no ejecución.

<a id="capitulo-01"></a>

## Capítulo 01

[Regresa al capítulo](../capitulos/01-que-es-rails-y-la-web.md).

- 24 h: navegador pide, servidor responde y navegador interpreta HTML.
- 7 días: 9−4=5 y 9−9=0 en modelo; controlador transmite y vista representa. La vista no modifica la disponibilidad.
- 30 días: comprueba ruta en /agenda2; en /agenda, compara dato del modelo con lo entregado por el controlador y luego con la vista. Sin registro intermedio no puedes afirmar cuál de las últimas piezas falló.

<a id="capitulo-02"></a>

## Capítulo 02

[Regresa al capítulo](../capitulos/02-entorno-y-primer-recurso.md).

- 24 h: http es protocolo, 127.0.0.1 dirección local, 3000 puerto y /horario ruta.
- 7 días: modifica la cadena en avisos_controller.rb, conserva GET /estado.
- 30 días: cambia a http://127.0.0.1:3010/agenda; deja el otro programa intacto. Comprueba la respuesta esperada y pide http://127.0.0.1:3010/inexistente, que debe devolver 404 si no existe ruta.
