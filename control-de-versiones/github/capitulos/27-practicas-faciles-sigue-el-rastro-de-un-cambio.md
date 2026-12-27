# 27 · Prácticas fáciles: sigue el rastro de un cambio

[Anterior](26-manten-una-entrega-despues-de-publicarla.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](28-practicas-intermedias-prepara-una-contribucion-revisable.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras repositorio, issue, PR, hito y entrega.

Ficha abierta y cambio fusionado son estados diferentes; Release señala versión; paquete puede no existir.

**Predice antes de comprobar:** Predice si PR pendiente forma parte de una entrega anterior.

Alguien dijo «ya lo arreglé», pero no sabes si habló de una propuesta, una prueba o una entrega. Lee el tablero ficticio como si acabaras de llegar al equipo.

Aquí no vas a publicar nada. El reporte narra el problema; la propuesta registra el cambio; y la versión señala lo entregado. El tablero y el hito hablan de planificación. Lee cada parte como respuesta a una pregunta distinta antes de mirar la maqueta.

## ¿Por qué?

Un estado verde en un sitio no certifica todo el proceso.

## ¿Para qué?

Ubicar un reporte (issue), una propuesta (pull request), su revisión, un hito, un tablero de proyecto, una versión y un paquete.

## ¿Cómo?

Usa la maqueta sin publicar nada. Un hito agrupa trabajo por entrega; el tablero organiza cómo avanza ese trabajo.

![#12: Reporte; #13: Propuesta; v1.2: Versión previa](../assets/27-esquema.svg)

### 1. Sigue la referencia

En la maqueta, README indica por dónde empezar, reporte #12 pide arreglar una fecha, propuesta #13 enlaza #12, el proyecto la muestra «En revisión» y el hito es 1.3.

**Cómo sabes que lo lograste:** Escribe dónde se explica el problema, dónde se discute el cambio y dónde figura su objetivo de entrega.

### 2. Separa el estado de la evidencia

La revisión pide cambios. El registro de comprobaciones muestra «Enlaces: aprobado» y «Fecha: sin ejecutar».

**Cómo sabes que lo lograste:** Decide si el enlace prueba por sí solo que la fecha quedó corregida.

### 3. Encuentra lo que recibió otra persona

La última versión disponible es 1.2 y muestra un paquete de ejemplo publicado para esa entrega.

**Cómo sabes que lo lograste:** Aclara si el paquete de 1.2 incluye la propuesta #13.

## ¿Cuándo usarlo?

Cuando debes entender qué pasó en un repositorio sin alterar su contenido.

**Antes de rectificar:** Al corregir tu práctica, indica qué estados no permiten decir «entregado». Da una razón basada en una evidencia que todavía no aparece en la maqueta.

## Pistas y rectificación

Intenta primero las tres actividades. Luego consulta [Pistas](27-practicas-faciles-sigue-el-rastro-de-un-cambio-pistas.md) si te atoras y [Rectifica tu solución](27-practicas-faciles-sigue-el-rastro-de-un-cambio-rectifica-tu-solucion.md) para comparar qué observaste y cómo lo comprobaste.

## Un paso más

Un paquete es algo que se distribuye o instala; puede tener una versión y una publicación distinta de la entrega que describe sus cambios.

[Referencia técnica oficial](https://docs.github.com/es/get-started/learning-about-github/github-glossary).

## Tres retos independientes

Issue2 enlace roto, PR7 fusionado, prueba no registrada. Release v1 apunta A solo con README; PR8 añade manual en B. Difícil: tablero Hecho, hito cerrado, tag v1→A, main→B.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Issue 2 abierto, PR7 fusionado; identifica qué falta. **Aceptación:** Presenta las dos fichas con sus estados y especifica qué criterio adicional verificar antes de cerrar la incidencia.

### Intermedia · transfiere

Release 1 contiene commit A; PR8 añade archivo en B; determina qué ve lector. **Aceptación:** Relaciona versión, commit y propuesta, comprobando qué archivos corresponden a la revisión entregada.

### Difícil · decide

Tablero Hecho, hito cerrado y etiqueta vieja: redacta diagnóstico. **Aceptación:** Explica qué demuestra cada estado y qué consulta de la etiqueta y sus archivos distinguiría una entrega efectiva.

**Diagnóstico:** Si estados parecen contradictorios, verifica revisiones en vez de inferir.

[Pistas graduales](../practicas/27-pistas-3-0.md) · [Rectifica tu solución](../practicas/27-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Issue 9 abierto y PR10 fusionado; indica prueba necesaria para cierre.
- 7 días: Release v0.2 apunta A; B agrega manual. Determina contenido visible al descargar v0.2.
- 30 días: Tablero Hecho, hito cerrado, etiqueta anterior: clasifica evidencia sin anunciar nueva entrega.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 28](28-practicas-intermedias-prepara-una-contribucion-revisable.md).
