# 22 · Crea una plantilla para propuestas de cambio

[Anterior](21-agrupa-trabajo-para-una-entrega-con-hitos.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](23-revisa-una-linea-y-responde-con-un-cambio-comprobable.md)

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
