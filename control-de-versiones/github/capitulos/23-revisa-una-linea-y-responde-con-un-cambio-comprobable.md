# 23 · Revisa una línea y responde con un cambio comprobable

[Anterior](22-crea-una-plantilla-para-propuestas-de-cambio.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](24-comprueba-documentacion-al-abrir-una-propuesta.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras diff y comentario.

Comentario en línea se vincula a ubicación; propuesta actualiza diff; comentario resuelto no demuestra aceptación técnica.

**Predice antes de comprobar:** Predice qué prueba resolvería comentario sobre ruta relativa.

En el README de prueba se promete «Ejecuta el ejemplo en cualquier carpeta», pero el archivo de ejemplo tiene una ubicación concreta. ¿Cómo señalas el problema para que se pueda resolver y comprobar?

No es lo mismo dejar una nota sobre toda la propuesta que señalar la línea que contiene la instrucción incorrecta. En **Archivos cambiados**, el `+` indica una línea añadida. Enlaza allí la observación y explica qué prueba distinguiría la instrucción útil de la que hace perder el archivo.

## ¿Por qué?
«Revisa el README» obliga a buscar el problema. Una observación útil indica qué frase falla, en qué situación y qué resultado espera.

## ¿Para qué?
En una propuesta de cambio, la vista **Archivos cambiados** compara la versión de origen con la de destino. Un comentario en línea se vincula a una parte concreta de esa comparación.

## ¿Cómo?

```text
Maqueta: Archivos cambiados → README.md
+ Ejecuta el ejemplo en cualquier carpeta.   [ + comentar ]
  Observación: ¿desde qué carpeta se ve ejemplos/datos.txt?
                 ↓
+ Desde la raíz del repositorio, abre ejemplos/datos.txt.
```

1. En tu repositorio **privado de práctica**, asegúrate de que ya existe `ejemplos/datos.txt` con datos ficticios. Abre una propuesta desde una rama nueva a la rama predeterminada. En la rama nueva agrega al README solo la frase del primer ejemplo.
2. En **Archivos cambiados** (*Files changed*), localiza la línea añadida y usa el botón de comentario junto a ella. Escribe una nota concreta: «Desde una carpeta distinta, esta ruta relativa no apunta al ejemplo. ¿Podemos indicar que se abre desde la raíz?». Si la interfaz ofrece ambas opciones, envíala como comentario individual. Si no permite comentar tu línea, deja la observación en la conversación citando el archivo y el fragmento exacto.
3. Edita esa misma rama, reemplaza la frase por la corregida y registra el cambio. No abras otra propuesta. Desde la raíz de una copia de práctica, abre `ejemplos/datos.txt` y anota si el contenido coincide. Responde con el identificador del nuevo commit y el resultado que realmente observaste.

## ¿Cuándo usarlo?
Cuando la duda corresponde a una línea concreta. Si el problema afecta al propósito completo de la propuesta, explícalo en la conversación general.

**Ponlo a prueba:** Imagina que otro README dice «abre el archivo desde aquí», pero no nombra la carpeta. Redacta un comentario breve que permita corregirlo y comprobarlo sin adivinar. No hace falta publicarlo.

## Comprueba el resultado
La propuesta sigue siendo la misma, la comparación final contiene la instrucción corregida y tu comentario enlaza la prueba. Si nadie revisó el cambio, deja «autorrevisión de práctica», no «aprobado por otra persona».

## Un paso más
«Resuelto» indica que la conversación se dio por terminada; no demuestra que la documentación funciona. Guarda la prueba antes de cerrar la conversación.

**Fuente:** [GitHub: revisar cambios propuestos](https://docs.github.com/en/pull-requests/how-tos/review-pull-requests/reviewing-proposed-changes-in-a-pull-request).

**Verificación editorial:** Flujo de la interfaz revisado con la documentación oficial, no ejecutado en una cuenta.

### Mapa de la idea · Revisar una línea

Lee el recorrido sin asumir un resultado: Cambio visible → Pregunta concreta → Corrección comprobable → Nueva revisión.

~~~mermaid
flowchart LR
 A["Cambio visible"] --> B["Pregunta concreta"] --> C["Corrección comprobable"] --> D["Nueva revisión"]
~~~

## Tres retos independientes

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Escribe comentario para nombre archivo incorrecto. **Aceptación:** Cita línea o fragmento, motivo de la observación y comprobación concreta del nombre de archivo.

### Intermedia · transfiere

Corrige instrucción con ruta de base y prueba en dos ubicaciones ficticias. **Aceptación:** Comprueba la instrucción en las dos ubicaciones de práctica e identifica en qué condición funciona la ruta.

### Difícil · decide

Observación pide cambio fuera de alcance. Decide respuesta. **Aceptación:** Responde a la observación distinguiendo lo que cabe en la propuesta y una mejora posterior; no declares aprobación ajena.

**Diagnóstico:** Si línea desaparece tras cambio, revisa diff actual y nuevo resultado.

[Pistas graduales](../practicas/23-pistas-3-0.md) · [Rectifica tu solución](../practicas/23-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: explica qué decisión tomaste; registra ninguna ayuda, una pista, varias o solución consultada.
- 24 horas: repite el reto fácil con un dato o nombre distinto.
- 7 días: combina el caso intermedio con diff y comentario.
- 30 días: resuelve otro caso difícil con datos ficticios y explica los límites del método.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.
