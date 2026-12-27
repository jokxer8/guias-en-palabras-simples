# 12 · Explora la notación musical como extensión

LaTeX sirve para informes, pero algunas publicaciones necesitan símbolos especiales. Una partitura no es una tabla de letras: requiere alturas, duraciones y una distribución horizontal. Hoy conocerás MusiXTeX como extensión opcional de TeX; no hace falta instalarla para continuar la guía.

## Recupera y prepara

Recuerda TeX fuente y salida PDF. Identifica qué hace una extensión frente a una clase. Responde antes de consultar el ejemplo.

Este capítulo es opcional. Solo lectura si faltan herramientas. No uses partituras protegidas ni instales paquetes; la actividad examina símbolos aislados y flujo de verificación.

## Antes de empezar

La partitura usa un pentagrama (cinco líneas) y una negra (nota de un pulso). MusiXTeX añade instrucciones musicales al motor TeX. Esta muestra usa TeX plano: a diferencia de los documentos LaTeX anteriores, no lleva `\documentclass`. La barra invertida inicia una instrucción; `\input musixtex` carga sus macros; `\startmuflex` y `\endmuflex` delimitan el cálculo de espaciado. `\startpiece` inicia la pieza, `\Notes` abre un grupo de notas, `\qu` escribe una negra de plica hacia arriba y la letra minúscula siguiente representa su altura; `\en` termina ese grupo, `\Endpiece` finaliza la pieza y `\bye` termina el documento. Respeta las mayúsculas. En la terminal, `kpsewhich musixtex.tex` localiza el archivo del paquete sin instalarlo; los espacios separan el comando y el nombre. `musixtex ensayo.tex` pide al programa coordinador ejecutar las pasadas de TeX y el cálculo del espaciado.

![Describe las notas → Compila en varias pasadas → Revisa el pentagrama](../assets/12-recorrido.svg)

## ¿Por qué?

Para que no tengas que dibujar a mano cada símbolo de una partitura.

## ¿Para qué?

Reconocer una extensión para documentos musicales y separar su fuente de la salida impresa.

## ¿Cómo?

En una carpeta de práctica, abre el editor y guarda `ensayo.tex`. Elige cuatro negras ascendentes de ejemplo (c, d, e, f); antes de compilar, predice cuántas figuras se verán y si subirán de altura.

```tex
\input musixtex
\startmuflex
\startpiece
\Notes\qu c\en
\Notes\qu d\en
\Notes\qu e\en
\Notes\qu f\en
\Endpiece
\endmuflex
\bye
```

Ejecuta en la terminal, desde esa carpeta:

```bash
kpsewhich musixtex.tex
musixtex ensayo.tex
```

La primera orden debe devolver una ruta. Si no devuelve nada o el coordinador no está disponible, detente: el capítulo es opcional, no instala paquetes. El coordinador realiza varias pasadas para ajustar el espacio y puede producir un PDF según las herramientas disponibles. Abre el resultado y busca cuatro negras ascendentes. Si solo tienes una salida intermedia o aparece un error de fuente, no marques una compilación válida. La salida aquí es un objetivo de comprobación, no una captura de ejecución.

## ¿Cuándo usarlo?

Cuando escribas notas musicales en un documento especializado; para una ficha de texto común, sigue usando LaTeX normal.

## Ensayo guiado: modifica y comprueba

Diseña una muestra de cuatro negras que desciendan de f a c. Predice la dirección y el número de figuras; identifica qué macro y qué datos cambian. Solo compila si ya tienes el paquete y el coordinador.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Símbolo aislado

En papel, identifica una negra y su duración. Describe la relación entre fuente y pentagrama; no necesitas reproducir música existente.

### Intermedia · Verificación del entorno

Con MusiXTeX ya disponible o lectura, registra el resultado de kpsewhich musixtex.tex sin instalar. Explica qué no prueba una ruta hallada.

### Difícil · Diagnóstico de salida

Un fichero de prueba produjo solo archivos intermedios. Diseña una comprobación de salida final, sin editar instalaciones ni utilizar ninguna pieza existente.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Dibuja símbolo de una negra aislada y explica qué prueba encontrar ruta del paquete; no reproduzcas música existente. Explica la diferencia entre un símbolo de duración y su sonido.
- **7 días:** En una ficha de práctica dibuja dos símbolos aislados de duración como los vistos (negra y blanca), etiqueta sus duraciones en pulsos y distingue dibujo de reproducción sonora.
- **30 días:** Un ejemplo de notación no compila porque falta un paquete. Explica cómo registrar el requisito y cuándo declarar solo lectura conceptual, sin instalar ni reproducir una obra musical.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-12).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../EVALUACIONES-ACUMULATIVAS.md#recuperacion-3) desde esa fecha. No empiezan al leer una lección previa.

[Pistas](../practicas/12-pistas.md) · [Rectifica tu solución](../practicas/12-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisión documental. Compilación pendiente: no se ejecutó el ejemplo en una distribución TeX.

[Referencia técnica](https://ctan.org/pkg/musixtex) · [Documentación de LaTeX](https://www.latex-project.org/help/documentation/) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/).

[← Anterior](11-compila-y-documenta-una-herramienta.md)

## Antes de continuar: evaluación del módulo 3

Acabas de practicar Extensión MusiXTeX y verificación de salida. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../EVALUACIONES-ACUMULATIVAS.md#modulo-3) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](12-explora-la-notacion-musical.md) y repite la [recuperación del módulo](../EVALUACIONES-ACUMULATIVAS.md#recuperacion-3).

**Siguiente:** [Siguiente · capítulo 13](13-practica-facil-prepara-una-ficha.md) cuando hayas terminado las prácticas.
