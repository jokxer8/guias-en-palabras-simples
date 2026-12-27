# Validación técnica y pedagógica

[Metodología](METODOLOGIA-EDUCATIVA.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md)

| Estado independiente | Qué requiere | Qué NO demuestra |
|---|---|---|
| Publicación / cierre editorial | Archivo en main, texto, navegación, plan y revisión. | Dominio de un lector. |
| Revisión documental | Contraste con fuente oficial y versiones pertinentes. | Que el código corra. |
| Comprobación sintáctica | Analizador o intérprete en modo de revisión; versión y diagnóstico. | Compilación, funcionamiento y aprendizaje. |
| Compilación | Herramienta, versión y código exacto compilado sin errores. | Comportamiento bajo entradas distintas. |
| Ejecución y comprobación de resultado | Proceso real, casos normales/límite, salida y resultado cotejados; si es simulación, identificarla por separado. | Aprendizaje; tampoco certifica casos no ensayados. |
| Comprobación de solución incorrecta | Variante deliberadamente errónea y caso que detecta la omisión. | Cobertura total de todos los defectos posibles. |
| Validación pedagógica | Actividad con participantes reales, consentimiento y observaciones documentadas. | Competencia general sin eval. independiente. |
| Competencia individual | Entregable, criterios esenciales cumplidos, rúbrica y nivel de ayuda. | Certificación profesional universal. |

Para cada objetivo de una evaluación registra la regla, un defecto plausible y los datos que lo distinguen; conserva resultado de la versión correcta, mutante y corrección final. Incluye valor interior cuando un intervalo acepta más que sus extremos, dos órdenes de llegada cuando importan empates y prueba de límite con tipos distintos si hay importación. No conviertas una coincidencia de salidas en validación del razonamiento.

Para ejecución registra fecha, versión, sistema, entorno (simulado/físico/virtual), comando o procedimiento, casos, resultados y limitaciones. Si se verificó JavaScript equivalente, **no** equivale a compilación de TypeScript, ni a sus diagnósticos estáticos. Del mismo modo, SQLite no valida otros motores.

## Piloto de observación (material preparado, participantes pendientes)

Usa el [instrumento de observación](PILOTO-OBSERVACION.md) sin nombres ni contactos. Se completa únicamente con participantes voluntarios después de autorización. No crea cuentas, no envía invitaciones y no es una evaluación ya realizada.

1. Prepara un piloto exploratorio de tres a cinco principiantes voluntarios reales que hayan aceptado participar, sin requerir información identificable; invita solo con autorización. No uses a un estudiante para calificar toda una guía.
2. Antes de comenzar, explica el objetivo, que puede retirarse y que se recogerán notas mínimas; registra consentimiento, experiencia previa por categorías y contexto, sin nombres, contraseñas o archivos personales.
3. Pide leer un capítulo, formular una predicción, practicar y explicar el resultado. Observa tiempo aproximado, pausas, dudas, conceptos desconocidos, errores y ayuda. Distingue qué hizo realmente de lo que supuso.
4. Usa formas inicial y final comparables con los mismos criterios (contrabalancea cuando sea viable); separa la línea base conceptual de la programación. Después ejecuta recuperación individual en intervalos reales y transferencia a un problema que exige una decisión diferente. Registra autonomía y criterios observables; usa la [rúbrica](RUBRICAS-DE-EVALUACION.md) para una evaluación independiente. No des soluciones hasta finalizar cada intento.
5. Registra hallazgos anonimizados, severidad, cambio realizado y nueva prueba. Si no hay participantes, el estado sigue **pendiente**. No publiques datos personales ni resultados individuales sin permiso.

| ID anónimo | Guía/versión | Actividad | Duda o error observado | Ayuda | Evidencia | Revisión | Estado |
|---|---|---|---|---|---|---|---|

A 27 de diciembre de 2026 no existe observación pedagógica formal de voluntarios documentada en el repositorio. El autor ha revisado capítulos y formulado correcciones; eso es retroalimentación editorial valiosa, no un estudio de eficacia. No asignar porcentajes de aprendizaje ni niveles profesionales sin evidencias.
