# 28 · Prácticas intermedias: prepara una contribución revisable

[Anterior](27-practicas-faciles-sigue-el-rastro-de-un-cambio.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](29-practicas-dificiles-entrega-y-corrige-una-version.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras reporte, propuesta y revisión.

Una contribución revisable tiene alcance pequeño, criterios y evidencia; comentario propio no equivale a revisión externa.

**Predice antes de comprobar:** Predice qué prueba detecta encabezado incorrecto.

Una guía de práctica tiene un enlace «Ejemplos» que apunta a un archivo inexistente. Deja una corrección que otra persona pueda revisar en minutos.

Antes de crear nada, decide qué evidencia va en cada lugar: qué falla en el reporte, qué línea cambia en la propuesta y qué observaste en la prueba. El hito indica a qué entrega se dirige el trabajo; no confirma por sí solo que el enlace funciona.

## ¿Por qué?

Una descripción que dice solo «arreglé el enlace» obliga al revisor a averiguar qué debía pasar.

## ¿Para qué?

Preparar una propuesta corta conectada con su reporte y dejar evidencia de que se abre el documento correcto.

## ¿Cómo?

Usa un repositorio privado propio, una plantilla y una rama de práctica; si nadie revisa, registra una autoevaluación, no una revisión aprobada.

![A: Reporte claro; B: Propuesta breve; C: Prueba precisa](../assets/28-esquema.svg)

### 1. Abre un reporte útil

En el repositorio de ejercicio, crea un reporte con una captura textual del enlace que falla, pasos y resultado esperado. Añádelo a un hito.

**Cómo sabes que lo lograste:** El problema tiene criterio de cierre y se distingue del plan de trabajo.

### 2. Prepara la propuesta

Usa una plantilla con Problema, Cambios y Prueba. Crea el documento de ejemplo en la rama si hace falta; evita cambios ajenos.

**Cómo sabes que lo lograste:** La diferencia muestra solo lo necesario y la propuesta enlaza al reporte.

### 3. Atiende una observación

Simula «el texto del enlace no describe su destino». Revisa el rótulo y comprueba el destino desde la rama de la propuesta.

**Cómo sabes que lo lograste:** Puedes abrir el vínculo y encontrar el encabezado esperado. El estado de la comprobación es honesto.

## ¿Cuándo usarlo?

Para correcciones acotadas con un resultado que se puede reproducir.

**Antes de rectificar:** Al rectificar, explica qué necesitaría ver otra persona para repetir tu comprobación. Si no intervino nadie más, describe tu propia revisión sin presentarla como aprobación externa.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](28-practicas-intermedias-prepara-una-contribucion-revisable-pistas.md) si te atoras y [Rectifica tu solución](28-practicas-intermedias-prepara-una-contribucion-revisable-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Si el repositorio no tiene revisión ajena, decir «auto-revisión» evita confundir evidencia con aprobación.

[Referencia técnica oficial](https://docs.github.com/es/communities/using-templates-to-encourage-useful-issues-and-pull-requests/about-issue-and-pull-request-templates).

## Tres retos independientes

README revisión A sin sección «Uso». En propuesta, docs/guia.md#viejo cambia a docs/guia.md#uso (encabezado Uso existe). El comentario pide pantallas adicionales al PR de enlace.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta ficha para sección ausente. **Aceptación:** Describe la sección ausente con ruta, comportamiento observado y criterio de cierre.

### Intermedia · transfiere

Propón solo corrección de enlace y anota prueba concreta. **Aceptación:** Delimita las líneas del cambio y registra una comprobación de ruta, ancla y contenido esperado.

### Difícil · decide

Comentario pide agregar pantallas fuera de objetivo; responde sin alterar plan. **Aceptación:** Redacta respuesta que conserva el alcance original y ubica la solicitud adicional como trabajo separado.

**Diagnóstico:** Si el enlace abre pero sección no coincide, comprueba ancla y contenido.

[Pistas graduales](../practicas/28-pistas-3-0.md) · [Rectifica tu solución](../practicas/28-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Ficha para sección de instalación ausente del README de maqueta; redacta criterio y ruta.
- 7 días: Propuesta cambia enlace mapa.md→docs/mapa.md y ancla #uso; registra comprobación.
- 30 días: Comentario solicita tres pantallas fuera de alcance; redacta respuesta respetando autorización.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 29](29-practicas-dificiles-entrega-y-corrige-una-version.md).
