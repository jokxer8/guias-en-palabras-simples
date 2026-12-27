# 07 · Cita y comprueba tus referencias

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Recupera y prepara

Recuerda la referencia interna a una tabla. Distingue clave de título en una referencia. Responde antes de consultar el ejemplo.

Las claves distinguen letras; el contenido entre llaves en cite y bibitem debe coincidir. Una recompilación no corrige una clave mal escrita.

## De qué trata este capítulo

Imagina que alguien te pide encontrar la ficha que citaste. El número junto a tu frase le indica qué entrada buscar al final del documento. `\cite{registro}` pide una cita usando una clave interna; `\bibitem{registro}` asocia esa clave con la descripción escrita dentro de `thebibliography`. El 9 de `{9}` indica un ancho de referencia para la etiqueta, no cuántas obras debes incluir.

## ¿Por qué?

Si alguien lee tu informe necesita saber de dónde salió una idea y cómo encontrar la obra.

## ¿Para qué?

`\cite` usa una clave para enlazar con un elemento de `thebibliography`. La clave es una etiqueta interna, no el título que verá el lector.

## ¿Cómo?

![Llave en el texto → Entrada bibliográfica → Dos compilaciones](../assets/07-recorrido.svg)

Guarda `citas.tex` y compílalo dos veces con el entorno del capítulo 01. Las obras siguientes son ficticias para aprender el mecanismo; no las cites como fuentes en un trabajo real.

**Antes de probarlo:** Localiza las dos apariciones de registro antes de compilar. La primera pasada guarda información que la próxima usa para relacionar cita y fuente.

```latex
\documentclass{article}
\begin{document}
La ficha de ensayo se describe en \cite{registro}.
\begin{thebibliography}{9}
\bibitem{registro} Equipo de practica.
\emph{Registro de observaciones}. Material ficticio, 2026.
\end{thebibliography}
\end{document}
```

<details><summary>Resultado del ejemplo guiado (abre después de predecir)</summary>

Una llamada [1] en el cuerpo y una entrada numerada [1] al final. Si ves `[?]`, confirma que coincidan las claves y vuelve a compilar.

</details>

## ¿Cuándo usarlo?

Este método sirve para documentos cortos con pocas fuentes. En uno grande, conviene un archivo `.bib` y un flujo bibliográfico coherente en lugar de mantener las entradas manualmente.

## Ensayo guiado: modifica y comprueba

Añade una segunda obra ficticia con clave `guia` y cítala en otra oración.

Decide la clave de la segunda obra antes de escribirla y señala los dos lugares donde debe aparecer. Explica por qué puedes corregir el título de la obra sin cambiar su clave.

## Tres prácticas independientes

Trabaja solo en carpetas de práctica con datos inventados. Antes de escribir, dibuja o describe la salida esperada; luego registra fuente, resultado observado y decisión. Si no tienes la distribución o el paquete, entrega fuente/boceto y deja la ejecución pendiente; no inventes PDF ni cambies instalaciones.

### Fácil · Cita de ensayo

Crea una fuente ficticia con clave taller y una frase que la cita. Entrega fuente e identifica dónde aparece el número.

### Intermedia · Dos referencias

Dos manuales ficticios: preparación y medición. Usa claves separadas, cita ambas en frases distintas y cambia título de la segunda sin tocar la clave.

### Difícil · Referencia sin resolver

Una cita apunta a registro y la entrada se llama registros. Otra tiene clave correcta pero se compiló una única vez. Aísla causas.

### Autoevaluación y recuperación

Anota si trabajaste sin ayuda, con una pista, varias, consulta de solución o repetición. Explica qué decidiste, qué comprobaste y dónde falló. Si hay error, inspecciona la primera línea del registro y cambia una sola causa.


**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Fuente ficticia clave manual1 y cita manual2. Señala causa de ?? y qué cambio mantiene referencia. Explica por qué las claves identifican referencias distintas.
- **7 días:** Documento cita fichaA y fichaB; define dos referencias internas ficticias y usa cada clave. Bosqueja cómo confirmar que no queda ?? tras compilar según la lección.
- **30 días:** Un informe muestra ?? solo en fichaB: el texto cita fichab y la referencia usa fichaB. Identifica la diferencia exacta y planifica comprobación de compilaciones sin tocar fichaA.
- [Rectifica después de intentar los tres repasos](../practicas/RECTIFICA-REPASOS-INDIVIDUALES.md#capitulo-07).
- **Recuperación acumulativa:** Cuando completes el módulo y su evaluación, inicia los intervalos del [repaso de módulo](../EVALUACIONES-ACUMULATIVAS.md#recuperacion-2) desde esa fecha. No empiezan al leer una lección previa.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Revisión 3.0:** se añadieron actividades, pistas graduadas y criterios de rectificación. Comprobación por lectura y cotejo estructural; compilación y observación con estudiantes pendientes.

**Validación anterior:** Revisado con la referencia técnica. Ejecución de este ejemplo en LaTeX pendiente.

[Referencia técnica](https://www.latex-project.org/help/documentation/) · [Índice GoalKicker](https://goalkicker.com/LaTeXBook/), capítulos 7–8.

[← Anterior](06-escribe-formulas-que-se-puedan-leer.md)

## Antes de continuar: evaluación del módulo 2

Acabas de practicar cite, bibitem y pasadas. Comprueba que puedes explicar y aplicar esa idea y resolver las demás capacidades del módulo sin copiar. [Realiza la evaluación](../EVALUACIONES-ACUMULATIVAS.md#modulo-2) y aplica la [rúbrica](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Las pistas pueden consultarse después del primer intento, registrando el grado de ayuda; la solución se reserva para rectificar. Si no puedes justificar una respuesta, revisa [este capítulo de refuerzo](07-cita-y-comprueba-referencias.md) y repite la [recuperación del módulo](../EVALUACIONES-ACUMULATIVAS.md#recuperacion-2).

**Siguiente:** [Siguiente · capítulo 08](08-reutiliza-formato-y-numera-fichas.md) cuando hayas terminado las prácticas.
