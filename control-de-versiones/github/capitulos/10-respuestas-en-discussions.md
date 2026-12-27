# 10 · GitHub Discussions: comprueba una respuesta marcada

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](09-leer-un-error-en-actions.md) · [Siguiente →](11-reportar-un-enlace-roto.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras búsqueda y fuente oficial.

Discussion conversación comunitaria; respuesta marcada indica elección del hilo, no garantía técnica; cita versión y fuente.

**Predice antes de comprobar:** Predice si respuesta más votada siempre está marcada; separa ambos datos.

**Antes de empezar:** Vuelve a los ejemplos de rama y flujo manual si no reconoces esos términos. Solo vas a leer. Consulta: [08](08-github-actions.md), [09](09-leer-un-error-en-actions.md).

Ya encontraste una respuesta en un foro. ¿Resuelve tu pregunta o una parecida? **Meta:** leer una respuesta marcada y contrastar una afirmación concreta con la ayuda oficial. **Tiempo estimado:** 8 minutos. Solo vas a leer: no hace falta responder, votar ni ejecutar el código del hilo.

![Ruta de lectura: pregunta original, respuesta marcada, documentación oficial y conclusión.](../../../assets/ruta-respuesta-discussions.svg)

Una respuesta marcada destaca lo que ayudó en un hilo. Para verificarla separa la pregunta exacta del consejo: **elegir** una rama al ejecutar no es lo mismo que **preseleccionarla** de antemano.

## 1. Encuentra la respuesta que marcaron en el hilo

- **¿Por qué?** Un hilo puede tener varios comentarios. El primero o el más reciente no necesariamente es el que se marcó.
- **¿Para qué?** Para ubicar la respuesta destacada y distinguirla de las demás opiniones.
- **¿Cómo?** Abre [GitHub Community #137079](https://github.com/orgs/community/discussions/137079). La pregunta es si se puede preseleccionar otra rama al lanzar un flujo manual, sin cambiar la rama predeterminada. Busca **Answered** junto al encabezado y abre el enlace a la respuesta de `therealdwright`. Los comentarios de abajo también pueden aportar contexto, aunque no estén marcados.
- **¿Cuándo usarlo?** Cuando un resultado de búsqueda te lleva a una conversación larga y quieres ubicar rápido la respuesta destacada.

![Maqueta del encabezado de Discussions: la marca Answered identifica la respuesta de therealdwright.](../../../assets/interfaz/10-1-respuesta.svg)

## 2. Comprueba qué parte puedes aplicar

- **¿Por qué?** La marca indica que el hilo destacó una respuesta. No garantiza que todas sus afirmaciones sigan vigentes.
- **¿Para qué?** Para distinguir lo que GitHub documenta de una solución sugerida para el caso de otra persona.
- **¿Cómo?** Compara el hilo con la sección [Web browser de la ayuda oficial](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow#running-a-workflow). La ayuda confirma dos cosas: el archivo del flujo debe existir en la rama predeterminada para habilitar el disparo manual, y el menú **Branch** permite elegir la rama de esa ejecución. Ese paso confirma la selección manual; no demuestra que puedas fijar otra selección inicial desde el YAML. No copies el ejemplo de despliegue del hilo para verificar esta diferencia.
- **¿Cuándo usarlo?** Antes de copiar una solución, sobre todo si toca una rama compartida o un despliegue.

![Maqueta comparativa: el hilo pregunta por preseleccionar; la documentación confirma cómo seleccionar la rama al ejecutar.](../../../assets/interfaz/10-2-contraste.svg)

**Ponlo a prueba:** Antes de leer el hilo, escribe qué tendría que decir la ayuda para confirmar cada afirmación. Termina con una conclusión que separe lo documentado de lo que aún no puedes afirmar.

## Comprueba que lo entendiste

- [ ] Puedo indicar qué persona escribió la respuesta marcada y volver al hilo.
- [ ] Puedo anotar una conclusión con su límite: «La ayuda explica cómo elegir la rama al ejecutar. No encontré allí una opción de YAML para cambiar la selección inicial».
- [ ] Puedo explicar la diferencia entre **rama predeterminada del repositorio** y **rama elegida para una ejecución**.

Si desaparece el indicador o el hilo cambia, da prioridad a la documentación oficial y no atribuyas a GitHub lo que solo dice un comentario.

[GitHub: cómo se destacan las respuestas](https://docs.github.com/en/discussions/managing-discussions-for-your-community/moderating-discussions#marking-a-comment-as-an-answer)

## Tres retos independientes

Maqueta: Ana pregunta dónde revisar log; Beto comenta que mire historial; Carla sugiere Summary y aparece marcada. Para el segundo, A explica versión 1 y B versión 2; usas versión 2. Los nombres son ficticios.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Clasifica pregunta, comentario y solución en maqueta. **Aceptación:** Identifica la pregunta, el comentario y la indicación de aceptación en la maqueta sin confundir aceptación con verificación.

### Intermedia · transfiere

Compara dos respuestas sobre versión diferente; anota fuente oficial relevante. **Aceptación:** Anota las versiones implicadas y una referencia oficial pertinente, y justifica cuál afirmación necesita comprobarse.

### Difícil · decide

Una respuesta marcada pide publicar token. Decide cómo actuar. **Aceptación:** Explica el riesgo de compartir una credencial y propone una consulta segura que no dependa de publicarla.

**Diagnóstico:** Si respuesta contradice documentación, verifica contexto/versión antes de aplicar.

[Pistas graduales](../practicas/10-pistas-3-0.md) · [Rectifica tu solución](../practicas/10-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Maqueta pregunta «Dónde revisar run?» respuesta A comentada B marcada; distingue tres elementos.
- 7 días: Dos respuestas para versión 1 y 2: la primera supone menú antiguo; indica qué referencia oficial de versión buscar.
- 30 días: Respuesta aceptada recomienda pegar token; explica cómo pedir ayuda sin exponerlo.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar discussion, pregunta, comentario, aceptación y alcance de versión y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](07-github-packages.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 11](11-reportar-un-enlace-roto.md).
