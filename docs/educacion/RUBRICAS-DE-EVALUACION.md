# Evaluación formativa y acumulativa · 3.2

[Metodología](METODOLOGIA-EDUCATIVA.md) · [Niveles](NIVELES-DE-COMPETENCIA.md)

## A. Evaluación formativa: autonomía

Anota al intentar cada práctica el mayor estado que **puedes demostrar**. No es una nota académica.

| Estado | Qué puedes hacer |
|---:|---|
| 0 | Todavía no puedo resolverlo. |
| 1 | Puedo resolverlo consultando la solución. |
| 2 | Puedo resolverlo utilizando pistas. |
| 3 | Puedo resolverlo sin ayuda. |
| 4 | Puedo resolverlo, explicar la decisión y adaptarla a datos distintos. |

**Entorno no disponible:** pendiente de ejecución (conserva lo razonado); no lo conviertas automáticamente en 0 ni 4. Registra primero el intento, ayuda recibida y repetición con datos distintos. No promedies autonomía con puntos de una rúbrica.

## B. Evaluación acumulativa: 100 puntos

Usa la rúbrica para una entrega independiente. Marca **un único nivel discreto por criterio**, el mayor cuyos requisitos observable estén todos presentes. No interpoles entre niveles ni asignes puntos por intuición. Si falta evidencia por indisponibilidad del entorno, anota «pendiente de observación»; no conviertas esa ausencia en una demostración de incompetencia ni emitas una calificación definitiva. Cero expresa que no se acreditó el criterio en un intento evaluable. La puntuación no mide el valor de la persona.

| Criterio (máximo) | Insuficiente · 0 | Inicial | Competente en el criterio | Sobresaliente en el criterio |
|---|---|---|---|---|
| Comprensión (15) | No identifica el encargo o contradice un requisito esencial. | **5:** identifica objetivo y algún dato, omite restricciones. | **10:** reformula objetivo, datos y restricciones esenciales; identifica qué se debe entregar. | **15:** además distingue casos válidos, límites, ambigüedades y supuestos, justificándolos. |
| Planificación (15) | No aporta un plan comprobable. | **5:** enumera algunas acciones sin secuencia razonada. | **10:** establece pasos coherentes y predice los resultados principales antes de ejecutar. | **15:** además justifica decisiones, compara una alternativa y anticipa casos de fallo. |
| Funcionamiento (25) | No muestra un entregable verificable o no cumple la función principal. | **8:** entrega parcial que ejecuta o resuelve al menos una función no trivial, sin completar la principal. | **17:** función principal satisface los requisitos esenciales y los casos normales, con una exigencia secundaria pendiente. | **25:** todos los requisitos explícitos, incluidos los secundarios, tienen evidencia correcta en los casos exigidos. |
| Errores y límites (15) | No examina un límite o falla sin reconocerlo. | **5:** prueba un caso de error o límite e identifica un síntoma. | **10:** prueba los límites pertinentes y explica la causa de un fallo y su corrección. | **15:** además demuestra que una alternativa incorrecta falla, repara, vuelve a probar y explica por qué. |
| Organización y calidad (10) | Entregable ilegible, inutilizable o sin condiciones mínimas de seguridad. | **3:** se distingue la intención, pero hay pasos o nombres ambiguos. | **7:** estructura, nombres, archivos y recursos permiten seguir el trabajo sin comprometer datos. | **10:** además justifica las decisiones de organización, simplifica sin perder claridad y preserva recursos. |
| Pruebas (10) | No hay casos ni resultados observables. | **3:** registra una entrada y resultado, sin procedimiento reproducible. | **7:** documenta entorno, procedimiento y casos exigidos de uso normal y límite con resultados. | **10:** además contrasta estados/salidas, verifica conservación de datos si aplica y detecta una variante incompleta. |
| Documentación y justificación (10) | No deja evidencia ni instrucciones utilizables. | **3:** identifica archivos o pasos básicos, sin explicar resultados. | **7:** entrega instrucciones reproducibles, evidencias, decisiones y limitaciones principales. | **10:** además compara alternativas, explica decisiones y deja una guía clara para mantenimiento o repetición. |

**Total máximo: 100.** El umbral orientativo sigue siendo 80/100 **y** todos los requisitos esenciales de seguridad, funcionamiento y protección de datos. Antes del intento identifica por escrito cuáles requisitos son esenciales y cómo demostrar cada uno. Un fallo esencial bloquea la acreditación aunque el total sea 80 o más. La rúbrica se adapta a ejercicios conceptuales con evidencia observable equivalente (traza, razonamiento, informe o demostración); si cambian pesos, deben publicarse antes del intento y sumar 100.

### Calibración con entregas ficticias

Ejemplo de encargo: registrar existencias y rechazar retiros superiores al saldo, sin alterar el inventario al rechazar; demostrar saldo inicial 5, retiro de 5 y 6, y conservación del archivo. Los requisitos esenciales son calcular saldo, impedir negativos y conservar el archivo cuando se rechaza. Las siguientes entregas **son escenarios de calibración, no evaluaciones de estudiantes reales**.

| Evidencia observada | Compr. | Plan | Func. | Errores | Org. | Pruebas | Doc. | Total y decisión |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Contiene la meta y el cálculo de un saldo, sin rechazo, plan ni comprobación reproducible; un archivo desordenado. | 5 | 0 | 8 | 0 | 3 | 0 | 0 | **16; insuficiente**, función esencial ausente. |
| Identifica requisitos, enumera acciones, calcula un retiro válido, observa saldo negativo con 6 sin reparar; archivo ordenado e instrucciones básicas, una entrada registrada. | 10 | 5 | 8 | 5 | 7 | 3 | 3 | **41; parcial**, falla rechazo esencial. |
| Reformula objetivo, límites y conservación; plan coherente, todos los requisitos demostrados, explica error de límite y corrige, estructura adecuada; registra entorno, pruebas, decisiones y limitaciones, sin comparar alternativas. | 15 | 10 | 25 | 10 | 7 | 7 | 7 | **81; competente** en ese encargo, requisitos esenciales cumplidos. |
| Cumple lo anterior, justifica alternativas, verifica que el mutante que permite saldos negativos falla, restaura y revalida, conserva datos, organiza y documenta mantenimiento. | 15 | 15 | 25 | 15 | 10 | 10 | 10 | **100; sobresaliente** en ese encargo, no certificación profesional general. |

Si dos evaluadores discrepan, señalan el requisito observable que falta y acuerdan el nivel más alto completamente sustentado; no promedian a ciegas. Si no pueden observar preservación de datos, la acreditación permanece pendiente aunque la puntuación aparente alcance el umbral.

## Correspondencia con otros instrumentos

Una tabla local de 0–8 o 0–10 puede orientar el diagnóstico por criterio. Si necesitas visualizar la proporción, multiplica el resultado por 100 y divide por su máximo (6/8 = 75 %, 8/10 = 80 %). Esa proporción **no equivale** a haber obtenido una calificación de la rúbrica de siete criterios ni a competencia. Usa los criterios de 100 puntos arriba, conserva el detalle y los requisitos esenciales. Los estados cualitativos de autonomía se registran en A; no se convierten a puntos automáticamente. Para una actividad que mida otra capacidad, especifica los pesos y justifica su correspondencia antes de comenzar.

Para cada competencia importante, anota qué resultado observarías, qué error impide aprobar, dónde reforzar el concepto y una segunda oportunidad equivalente con datos diferentes. Por ejemplo, un resultado que ordena bien por prioridad puede no comprobar el segundo criterio de ordenación si todos los datos tienen prioridades distintas.

## Registro individual (local, no publicar datos personales)

| Actividad | Autonomía 0–4 | Entorno | Resultado / 100 (solo evaluación) | Condiciones esenciales | Ayuda utilizada | Qué repasar | Próximo ensayo |
|---|---:|---|---:|---|---|---|---|
| | | | | | | | |

Distingue intento sin ayuda, pista conceptual, varias pistas, consulta de solución y repetición. Si el alumno solo está leyendo, no hay nota. Para acreditar nivel 2 o superior, realiza otro problema equivalente sin instrucciones completas y registra su autonomía. Las notas, el código y los archivos personales quedan bajo control del estudiante.
