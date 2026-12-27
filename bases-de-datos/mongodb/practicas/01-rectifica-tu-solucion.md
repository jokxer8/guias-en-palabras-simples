# Rectifica tu solución · Documentos, colecciones y conexión local

[Volver al capítulo](../capitulos/01-documentos-colecciones-y-conexion-local.md) · [Pistas](01-pistas.md)

Dentro de mongosh, ejecuta db.version() y db.getName(); después use museo_lab, db.getName() y show collections. El segundo nombre debe ser museo_lab; la versión permanece si es el mismo servidor. En una base nueva no hay colecciones y la selección sola no escribe documentos. Si ves otras colecciones, no las toques.


## Rectificación de los tres retos 3.0

El nombre cambia según use; versión permanece en el mismo servidor; elegir base sin escribir no crea físicamente documentos. Un resultado distinto exige revisar conexión autorizada.

La respuesta muestra la lógica y resultados esperados, no una medición nueva. Si tu resultado difiere, localiza el primer criterio incumplido; repite con un dato nuevo. Una alternativa es válida cuando satisface todos los criterios del enunciado y no altera información que se debía conservar.

Registra qué condición falló, qué verificaste y qué cambiaste; repite sin mirar esta página. Si la herramienta necesaria no está disponible, marca la ejecución pendiente y escribe la predicción por separado.

[Regresa al enunciado](../capitulos/01-documentos-colecciones-y-conexion-local.md)

## Diagnóstico de la regla y repetición breve

db.version pregunta al servidor; db.getName identifica base elegida; seleccionar no crea base persistente. show collections lista nombres.

Para recuperarla después de un intervalo, utiliza los datos de repaso de 24 h del capítulo. Predice primero la salida, aplica la regla que acabas de comprobar y anota la diferencia; si careces de entorno, distingue diseño de prueba.

## Desarrollo de cada reto

Reproduce en una base o esquema de laboratorio nuevo y vacío únicamente si lo tienes autorizado. La siguiente solución es un modelo razonado, no una salida ejecutada; para lectura utiliza los datos ficticios del enunciado.

~~~javascript
use biblioteca_lab
db.getName()
db.version()
show collections
use aula_lab
db.getName()
db.version()
show collections
use aula1_lab
db.getName()
show collections
use aula2_lab
db.getName()
show collections
~~~

Fácil: la ficha A muestra biblioteca_lab; intermedia A/B cambia el nombre, mantiene versión del mismo servidor. Difícil C/D: ambas selecciones son nuevas y sin colecciones; no hay prueba de existencia persistente. En una sesión real, si show collections devuelve algo, no borres nada: elige otra base desechable autorizada o trabaja en papel. Registra versión real solo si se observó.
