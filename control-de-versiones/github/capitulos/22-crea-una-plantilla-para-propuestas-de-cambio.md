# 22 · Crea una plantilla para propuestas de cambio

[Anterior](21-agrupa-trabajo-para-una-entrega-con-hitos.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](23-revisa-una-linea-y-responde-con-un-cambio-comprobable.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras plantilla, propuesta y revisión.

`.github/pull_request_template.md` es ruta convencional; Markdown agrupa preguntas con encabezados; rellenar no implica ejecutar prueba.

**Predice antes de comprobar:** Predice qué se queda sin evidenciar en plantilla «probado».

Una propuesta dice «arreglado», pero no indica qué cambió ni cómo comprobarlo. Eso obliga a pedir la misma información cada vez.

En el 16 diste una guía a quien informa un fallo. Esta vez el formulario ayudará a quien propone un cambio. El archivo `pull_request_template.md` define texto inicial: los encabezados `##` separan motivo, prueba e incidencia.

## ¿Por qué?

Una descripción breve con campos claros permite revisar sin adivinar.

## ¿Para qué?

Una plantilla rellena la descripción inicial; orienta a quien redacta, no comprueba que las respuestas sean verdaderas.

## ¿Cómo?

```text
Propuesta nueva → Motivo → Prueba y resultado → Incidencia relacionada.
```

En un repositorio privado propio, guarda este archivo como `.github/pull_request_template.md` en la rama predeterminada. Si ya hay una plantilla, usa un repositorio de práctica distinto.

```markdown
## Motivo del cambio

## Prueba y resultado observado

## Incidencia relacionada
```

Desde la rama predeterminada, crea una rama de práctica y registra en ella una corrección de una línea del README. Abre el formulario para comparar la rama con la predeterminada. Comprueba que aparece el texto, escribe un resultado real de la prueba y cancela antes de publicar. Puedes colocar `#número` de la incidencia del capítulo anterior sin cerrarla automáticamente.

## ¿Cuándo usarlo?

Cuando tu repositorio repite las mismas preguntas de revisión.

**Ponlo a prueba:** Antes de abrir el formulario, ensaya una respuesta concreta para un cambio ficticio. Si alguien escribe «probado» sin indicar qué vio, decide qué pregunta harías para que la revisión se pueda repetir.

## Comprueba el resultado

El formulario trae las tres secciones y la comparación contiene solo la línea prevista. No se creó una propuesta pública.

## Un paso más

Si el formulario sigue vacío, revisa primero el nombre del archivo y si ya está en la rama predeterminada; no intentes resolverlo copiando la plantilla a todas las ramas.

**Referencia:** [documentación oficial](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository).

**Verificación editorial:** flujo revisado con la documentación oficial; no ejecutado en una cuenta.

### Mapa de la idea · Proponer un cambio

Lee el recorrido sin asumir un resultado: Problema → Alcance y pruebas → Propuesta de cambio → Revisión.

~~~mermaid
flowchart LR
 A["Problema"] --> B["Alcance y pruebas"] --> C["Propuesta de cambio"] --> D["Revisión"]
~~~

## Tres retos independientes

Maqueta issue 2, revisión abc, corrige agenda.md→docs/agenda.md; la prueba está prevista, no realizada. La persona no tiene acceso a navegador en el caso difícil.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta tres campos de propuesta. **Aceptación:** Define tres campos con información que permita evaluar el propósito, el cambio y la prueba.

### Intermedia · transfiere

Añade pregunta por revisión/issue y rellena con caso ficticio. **Aceptación:** Rellena los campos con un caso ficticio y referencias identificables, diferenciando resultado observado de plan.

### Difícil · decide

Autor marca pruebas como hechas sin ejecutar; corrige plantilla. **Aceptación:** Formula un estado de pruebas que permita registrar explícitamente la no ejecución y su causa sin fingir resultados.

**Diagnóstico:** Si formulario no carga, comprueba ruta y rama predeterminada.

[Pistas graduales](../practicas/22-pistas-3-0.md) · [Rectifica tu solución](../practicas/22-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Define campos de propuesta para arreglo de enlace a mapa.
- 7 días: Rellena plantilla issue 4, PR propuesta A corrige mapa.md→docs/mapa.md, prueba en papel.
- 30 días: PR marca todas las pruebas hechas aunque no tiene navegador; cambia plantilla para permitir pendiente con motivo.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 21–26](../EVALUACION-ACUMULATIVA.md#tramo-21-26). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 23](23-revisa-una-linea-y-responde-con-un-cambio-comprobable.md).
