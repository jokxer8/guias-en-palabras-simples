# 25 · Escribe notas de versión que se puedan comprobar

[Anterior](24-comprueba-documentacion-al-abrir-una-propuesta.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](26-manten-una-entrega-despues-de-publicarla.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras etiqueta, hito y pruebas.

Notas de versión enumeran cambios reales, limitaciones y evidencia; borrador permite revisión; etiqueta debe apuntar commit correcto.

**Predice antes de comprobar:** Predice qué se puede afirmar con una prueba de escritorio únicamente.

Alguien te pregunta qué cambió en la última entrega. Un título como «Mejoras generales» no le permite saber si debe actualizar ni cómo reconocer el cambio.

En el capítulo 15 comparaste etiquetas para saber qué cambió. Ahora usarás esa evidencia para escribir una nota útil para quien recibe la entrega: qué notará, qué pudo verificarse y qué falta confirmar. La etiqueta fija el alcance de lo que cuentas.

## ¿Por qué?
Una lista de commits explica cómo se hizo el trabajo. Las notas de versión explican qué cambió para quien lo usa y qué falta por confirmar.

## ¿Para qué?
La **etiqueta** identifica un punto del historial; la **publicación** de GitHub (release) puede reunir ese punto, una explicación y archivos de entrega. Un hito agrupa trabajo, pero no significa que ya lo entregaste.

## ¿Cómo?

![REFERENCIA: Commit exacto; CAMBIO: Qué se ve; PRUEBA: Qué se revisó; LÍMITE: Qué falta](../assets/25-esquema.svg)

```text
┌ BORRADOR DE PUBLICACIÓN ────────────────────┐
│ Etiqueta → versión exacta que estás contando│
│ Cambios  → qué notará quien usa el proyecto │
│ Pruebas  → qué comprobaste y en qué entorno  │
│ Límites  → qué no probaste todavía           │
└─────────────────────────────────────────────┘
```

1. En un repositorio tuyo de práctica, parte del hito del capítulo 21 o registra en local una mejora sencilla del README. Elige el cambio exacto por su identificador de commit; no uses la rama sin revisar dónde apunta.
2. Redacta un borrador. Escribe un cambio visible («El README ahora indica con qué archivo empezar»), enlaza al cambio concreto y añade una comprobación real («El enlace funciona desde la portada»). Anota también algo que no se comprobó, si aplica.
3. Con permiso de escritura, desde **Releases** elige **Draft a new release** y revisa la etiqueta y su destino. Si estás practicando solo la redacción, no necesitas crear una etiqueta ni publicar: guarda el texto localmente o conserva el borrador en el repositorio de práctica. No confundas la fecha del hito con la de publicación.

### Un ejemplo del portafolio

La [identidad gráfica V2 del Control Center](https://github.com/jokxer8/Jokxer-HomeLab-Overview/blob/main/docs/control-center/control-center.md) es un hito de diseño: cambió el emblema y se ajustó la cabecera. Los controles de verificación de los nueve archivos de identidad y las tres comprobaciones de estilos corresponden al despliegue revisado; no indican que el panel completo sea una versión nueva. La reconstrucción equivalente desde el código fuente no se da por confirmada. Es un ejemplo de redacción, no una publicación de versión del NAS ni una instrucción de acceso al panel.

## ¿Cuándo usarlo?
Cuando otras personas deban reconocer una actualización, instalarla o comparar su resultado. Si solo reordenaste notas internas, un commit bien descrito puede bastar.

**Ponlo a prueba:** Si solo comprobaste que la guía se abre en escritorio, propone una frase que refleje esa prueba sin afirmar que también funciona en móvil.

## Comprueba el resultado
Pídele a otra persona, o relee tú mismo en una segunda pasada: ¿se sabe qué cambió, en qué commit, con qué prueba y con qué límite? Cada afirmación de comprobación debe apuntar a una evidencia que tu audiencia pueda abrir.

## Un paso más
Las notas automáticas son un punto de partida, no una comprobación. Ordénalas por lo que una persona necesita saber y separa lo verificado de lo esperado.

**Fuente:** [GitHub Docs: gestionar publicaciones](https://docs.github.com/es/repositories/releasing-projects-on-github/managing-releases-in-a-repository).

## Tres retos independientes

Maqueta revisión B: enlace docs/agenda.md corregido, apertura mostrada. En intermedia se corrigen enlace y título, móvil no probado. Notas difíciles prometen «50% más rápido» sin mediciones.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta nota de cambio de un enlace. **Aceptación:** Redacta una nota que nombre el cambio preciso, su alcance y su evidencia.

### Intermedia · transfiere

Incluye dos arreglos, un pendiente y referencia de versión ficticia. **Aceptación:** Separa dos cambios de una limitación pendiente y asócialos con una revisión identificable.

### Difícil · decide

Notas anuncian rendimiento 50% sin datos; corrige. **Aceptación:** Distingue la afirmación de rendimiento sin medición de los resultados que sí tienen evidencia; deja explícita la prueba pendiente.

**Diagnóstico:** Si nota contradice diff, verifica comparación y corrige borrador.

[Pistas graduales](../practicas/25-pistas-3-0.md) · [Rectifica tu solución](../practicas/25-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Nota v0.3: enlace mapa corregido y revisión R1; cita comprobación de ruta.
- 7 días: En v0.3 revisión R2: arreglos enlace y título; móvil pendiente. Escribe notas separadas.
- 30 días: Borrador promete 30% más rápido sin mediciones. Retira afirmación y explica prueba pendiente.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 21–26](../EVALUACION-ACUMULATIVA.md#tramo-21-26). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 26](26-manten-una-entrega-despues-de-publicarla.md).
