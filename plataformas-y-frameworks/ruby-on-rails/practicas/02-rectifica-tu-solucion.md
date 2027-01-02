# 02 · Rectifica tu solución

[Capítulo](../capitulos/02-entorno-y-primer-recurso.md) · [Pistas](02-pistas.md)

Consulta después del intento. Estos resultados son razonados, no pruebas del framework.

## Fácil · Versiones

A no cumple Ruby >=3.2; B cumple la base Ruby/Rails y muestra Bundler, pero debe comprobar versiones específicas, dependencias del proyecto y entorno aislado; C no tiene el comando Rails disponible. Elige la ruta conceptual donde falte entorno. La existencia del nombre Rails no garantiza compatibilidad. Reintenta evaluando Ruby 3.2 con Rails 8.1 y Bundler ausente.

## Intermedia · Turno

Declara `get "/turno", to: "avisos#mostrar"` dentro del bloque de rutas, usa el mismo archivo y cambia solo la acción a `render plain: "Turno 4"`, después `render plain: "Turno 7"`. GET /turno devuelve 200 en ambas versiones con su contenido correspondiente; /aviso no está declarado y devuelve 404. Restaura la primera cadena y comprueba. Si la respuesta anterior persiste, verifica qué aplicación y proceso estás consultando antes de cambiar más archivos. Reintenta con /cupo y textos «Cupo 3» / «Cupo 0».

## Difícil · Dos errores

/aviso no está registrado y devuelve 404; /panel sí conduce a mostrar y responde 200 con Mesa 2. Mantén la declaración get y modifica en avisos_controller.rb a `render plain: "Mesa 5"`. Comprueba /panel antes y después (Mesa 2 y Mesa 5) y /aviso aún 404. Si el puerto no coincide con el anunciado por el servidor de práctica, corrige la dirección de la petición en lugar de detener el proceso ajeno. Un puerto diferente puede corresponder a otro programa o a ninguno; no presupongas su estado. Reintenta con /panel, Mesa 7 → Mesa 0 y puerto local 3010.

Registra autonomía 0–4 y entorno por separado. [Rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md).
