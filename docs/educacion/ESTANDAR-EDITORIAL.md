# Estándar editorial 3.1

[Metodología](METODOLOGIA-EDUCATIVA.md) · [Lista de verificación](LISTA-DE-VERIFICACION-EDITORIAL.md)

## Antes de publicar un capítulo

1. Declara una capacidad observable y los requisitos; distingue preparación conceptual, laboratorio opcional y requisitos obligatorios; si hace falta preparación de terminal, editor, extensión, carpeta, cuenta o instalación, explica de forma segura o enlaza la lección específica. Prepara un capítulo 00 cuando una preparación breve no sea suficiente, sin renumerar capítulos existentes.
2. Introduce una situación realista y recupera conocimientos pertinentes. En capítulo 01 parte de una experiencia cotidiana; no remitas a una lección inexistente. Explica los conceptos y signos nuevos antes del ejemplo: variable, operador, comillas, coma, paréntesis, corchetes, llaves, punto y coma, sangría, ruta, comando, parámetros, etc. Señala qué parte es preparación auxiliar y dónde se escribe cada bloque.
3. Pide predicción antes de mostrar resultados; presenta un ejemplo progresivo, explica estados y decisiones relevantes, compara resultados y cambia una condición. Responde qué es, por qué, para qué, cómo, cuándo utilizar y cuándo evitar sin convertirlo en una lista rígida de encabezados ni repetir el objetivo.
4. Explica los errores comunes con diagnóstico seguro: síntoma, hipótesis, lectura del mensaje, documentación, comprobación, corrección y verificación. Separa guía de solución conocida y evaluación con causa desconocida.
5. Deja tres prácticas independientes ajustadas a los conocimientos disponibles: fácil (comprende), intermedia (transfiere y combina) y difícil (decide ante un caso nuevo). En preparación o seguridad son comprobaciones breves. No exijas herramientas ni conceptos que aún no enseñamos.

Cada práctica debe precisar **situación, objetivo, datos, restricciones, entregable, criterios de aceptación, casos de prueba y conocimientos evaluados** según corresponda. Un archivo único puede agrupar las tres. No muestres la salida esperada ni el procedimiento completo antes de que el estudiante registre su predicción. En un ejercicio guiado sí puedes ofrecer resultados después de la predicción mediante una sección cerrada o archivo separado.

## Dependencias y pruebas de diseño

Mantén una matriz por guía con concepto, explicación sencilla, introducción y explicación (capítulo y lugar), primer ejemplo, primera práctica, primera evaluación, requisitos, nivel objetivo y evidencia. Clasifica explícitamente cada pieza:

- **A:** indispensable y enseñada, con un ejemplo mínimo o enlace a la explicación anterior.
- **B:** herramienta auxiliar preparada y explicada en lo necesario para utilizarla, no requisito encubierto.
- **C:** profundización opcional; prescindible en el reto obligatorio.
- **D:** contenido posterior; no debe aparecer como requisito obligatorio ni como única solución antes de enseñarlo.

Antes de publicar, resuelve cada evaluación tal como está escrita, sin inventar datos. Si falta información, completa el enunciado o declara la decisión que el estudiante puede tomar. Para cada competencia, identifica el error que debería impedir superar la actividad y diseña un caso discriminante. Por ejemplo, para comprobar un desempate de ordenación hacen falta dos registros con igual prioridad introducidos en el orden contrario al esperado. Si es viable, ejecuta la solución correcta y una variante deliberadamente incorrecta; documenta qué casos detectan qué omisión. Una lectura con razonamiento no es una prueba ejecutada. Si un ejercicio exige crear datos con sintaxis futura, proporciona las filas y un bloque auxiliar completo sin revelar la consulta que debe resolver. Si hay archivos de prueba, especifica su contenido y condiciones (codificación, saltos, inexistencia o tamaño) y proporciona una preparación reproducible. Prueba el texto exacto publicado, no solo una versión corregida internamente; las comillas, barras y saltos de línea también son parte de esa comprobación.

Controla la carga: señala el concepto protagonista de la lección; no acumules sintaxis auxiliar en un solo párrafo. Una definición breve no sustituye un ejemplo antes de usar el concepto. Una persona debe poder comprender el motivo de cada decisión sin copiar mecánicamente el código.

## Ayuda que respeta la autonomía

Pista 1: recuerda la regla concreta; pista 2: plantea una pregunta sobre los datos del reto; pista 3: orienta una comprobación o el razonamiento; pista 4: ofrece una tabla parcial, pseudocódigo, fragmento o procedimiento incompleto específico. Cada ayuda debe aportar algo nuevo sin resolver todo. Oculta cada pista individualmente. Evita repetir frases genéricas aunque cambies su redacción.

La rectificación se consulta después del intento. Presenta un resultado o respuesta modelo, pasos razonados y datos intermedios si aportan valor. Explica el error frecuente, su causa, cómo detectarlo, corregirlo y comprobar que quedó resuelto; acepta alternativas válidas con su criterio y propone un nuevo caso breve con datos suficientes. Cuando sea apropiado, incluye código completo ejecutable y explicado; una actividad conceptual debe tener una respuesta razonada, y un diagnóstico debe descartar causas con evidencia. No copies el enunciado como solución. El estudiante registra si necesitó ayuda, repite y compara. No confundas consultar una solución con demostrar autonomía.

## Cierre

Añade autoevaluación formativa 0–4 (autonomía), distinta de la calificación acumulativa 100 puntos. Los repasos a 24 h, 7 y 30 días contienen datos y una meta concreta: recuperación inmediata, combinación con conocimientos anteriores y transferencia. Puedes agrupar por módulo, enlazando desde cada capítulo la actividad que recupera su competencia; una variante libre solo complementa casos definidos.

Cada cierre de módulo debe dirigir a su evaluación específica mediante un ancla estable, mencionar capacidades a demostrar, ayuda permitida, rúbrica, ruta de refuerzo y continuación. Cada evaluación debe retornar al cierre y enlazar el próximo módulo si existe. El acceso a capítulos no está bloqueado; para quien estudia, la secuencia recomendada termina la práctica antes de avanzar. Actualiza portada, índice, plan y matriz al publicar. Usa los [criterios de competencia](NIVELES-DE-COMPETENCIA.md), [rúbrica](RUBRICAS-DE-EVALUACION.md) y [estados de validación](VALIDACION-PEDAGOGICA.md). No inventes pruebas, alumnos ni dominio profesional. Verifica enlaces, índices, referencias, accesibilidad (texto alternativo, título y descripción SVG cuando corresponde) y coherencia de estados. No copies libros ni gráficos de referencia. Protege datos y no debilites seguridad o utilices producción como práctica.

El [Plan Maestro](../../PLAN-MAESTRO.md) rige el orden. Se permiten hasta dos capítulos diarios por guía, únicamente si superan la lista. Una corrección, nueva prueba, revisión, evaluación o mejora de una ruta aporta valor sin necesidad de aumentar el número de capítulos. No dividas artificialmente cambios.
