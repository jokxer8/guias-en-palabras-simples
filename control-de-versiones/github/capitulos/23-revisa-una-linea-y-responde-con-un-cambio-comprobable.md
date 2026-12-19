# 23 · Revisa una línea y responde con un cambio comprobable

[Anterior](22-crea-una-plantilla-para-propuestas-de-cambio.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente](24-comprueba-documentacion-al-abrir-una-propuesta.md)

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
