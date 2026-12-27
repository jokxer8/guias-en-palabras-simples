# 13 · Prácticas difíciles: recupera y entrega una revisión

[Anterior](12-practicas-intermedias-ordena-cambios-que-llegaron-por-separado.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras conflicto, etiqueta y revertir.

Identificar entrega antigua no equivale a volverla actual; reversión nueva conserva historial; marcador no es solución.

**Predice antes de comprobar:** Predice qué queda en versión antigua, rama corregida y remoto.

Debes entregar el horario de un taller. Dos ramas cambiaron la misma fila y una entrega posterior introdujo un dato incorrecto. Tu tarea es conservar lo ocurrido y señalar la revisión que sí se puede usar.

El conflicto del 09, la reversión del 06 y la etiqueta del 10 resuelven problemas distintos: decidir una línea, deshacer un registro y señalar una entrega exacta. Antes de empezar, asigna esas herramientas a las etapas del taller y decide qué evidencia guardarás para cada una.

## ¿Por qué?

Mover una etiqueta o borrar un registro haría difícil saber qué recibió cada persona.

## ¿Para qué?

Para resolver un conflicto, corregir un cambio ya guardado y señalar la revisión exacta de una entrega.

## ¿Cómo?

Crea un repositorio desechable con un archivo que diga «Horario: 9:00». En dos ramas cambia la misma línea a 10:00 y a 11:00. Integra una rama y luego la otra. Cuando Git detenga la segunda integración, registra el conflicto y acuerda «Horario: 10:30». Después guarda un cambio separado que sustituya el horario por 00:00; reviértelo sin borrar el historial. Solo entonces crea la etiqueta anotada `taller-1`. No necesitas remoto ni debes publicar la etiqueta.

![Recorrido: Dos ramas difieren, Acuerdo en el archivo, Entrega con evidencia](../assets/13-esquema.svg)

## ¿Cuándo usarlo?

Cuando dos cambios válidos se contradicen y necesitas dejar evidencia de cómo se resolvieron.

**Antes de rectificar:** Al comparar tus resultados, distingue el identificador de la entrega del identificador del error. Explica por qué cambiar otro día el archivo actual no cambia lo que ya identifica `taller-1`.

## Comprueba tu resultado

Guarda el registro del conflicto, las dos ramas que dieron origen a la integración y el identificador de la revisión etiquetada. Al leer el archivo desde la etiqueta debe aparecer 10:30; el historial debe mostrar tanto el cambio a 00:00 como su reversión.

Intenta resolverlo primero. Si te atoras, abre [Pistas](13-practicas-dificiles-recupera-y-entrega-una-revision-pistas.md). Al terminar, abre [Rectifica tu solución](13-practicas-dificiles-recupera-y-entrega-una-revision-rectifica-tu-solucion.md) y compara tus evidencias.

## Un paso más

La rama seguirá avanzando. Consulta el archivo desde la etiqueta para comprobar lo que entregaste, no desde tu carpeta de trabajo.

**Fuentes:** [Integración](https://git-scm.com/docs/git-merge) · [Reversión](https://git-scm.com/docs/git-revert) · [Etiquetas](https://git-scm.com/docs/git-tag).

## Tres retos independientes

En el reto fácil, revisión A contiene una lista inicial y B agrega una línea; inicio apunta a A. En la intermedia, Sala 2 y Sala 3, con acuerdo de Sala 3. Para el difícil, considera revisión A inicial, B corrección, C fallo posterior y una reversión como revisión nueva.

Usa un repositorio local desechable distinto de trabajo real; para remoto usa maqueta o entorno de práctica autorizado. Entrega estado, historial o decisión según corresponda. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Identifica en papel dos commits y la etiqueta inicial; elige qué leer. **Aceptación:** Identifica el registro al que apunta la etiqueta y describe cómo leerlo sin cambiar la rama.

### Intermedia · transfiere

Combina dos cambios incompatibles con acuerdo explícito, verifica archivo. **Aceptación:** Muestra qué condición acordada aporta cada rama, cómo queda el texto y cómo verificaste ausencia de marcadores.

### Difícil · decide

Entrega corrección ficticia etiquetada y revierte un fallo posterior; prueba etiqueta, contenido y remoto. **Aceptación:** Documenta etiqueta estable, texto corregido, historial de la reversión y referencia remota; distingue los estados de cada uno.

**Diagnóstico:** Si la etiqueta cambia de contenido, revisa punto elegido, no recrees etiqueta a ciegas.

[Pistas graduales](../practicas/13-pistas-3-0.md) · [Rectifica tu solución](../practicas/13-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: A contiene lista X; B añade Y; inicio etiqueta A. Elige qué versión leer para probar X original.
- 7 días: Horario A-10 frente A-12 y acuerdo 12; explica resolución y prueba de contenido.
- 30 días: Entrega ficticia v1 apunta A, B añadió un error y C lo revierte; compara IDs, etiqueta y remoto sin fingir publicación.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Volver a la guía](../README.md).
