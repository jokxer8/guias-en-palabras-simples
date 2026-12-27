# Lista de verificación 3.2 antes de publicar

[Estándar](ESTANDAR-EDITORIAL.md) · [Auditoría](AUDITORIA-PEDAGOGICA.md)

Marca cada casilla con evidencia, no por presencia de un encabezado.

- [ ] Objetivo observable, lector desde cero y requisitos cubiertos; se diseñó la evidencia antes de la explicación.
- [ ] Recuperación pertinente; en capítulo 01, exploración cotidiana sin presuponer otra lección.
- [ ] Matriz de dependencias actualizada: concepto, primer ejemplo, primera práctica y evaluación, requisitos, nivel y evidencia; clasificación A/B/C/D.
- [ ] Conceptos, símbolos, entorno e instrucciones nuevas explicados antes de usarlos (o enlace específico); carga cognitiva controlada, protagonista y herramientas auxiliares diferenciados.
- [ ] Enunciado resoluble con los datos, recursos y conocimientos que proporciona; no hay requisitos futuros ni resultados adelantados.
- [ ] Ejemplo original correcto y progresivo, predicción anterior al resultado; resultados no visibles de antemano.
- [ ] Explicación de decisiones, cambio de condición y limitaciones.
- [ ] Errores frecuentes, comprobación y reparación; fallo conocido distinto de evaluación desconocida.
- [ ] Tres prácticas diferenciadas y criterios de aceptación explícitos; no exigen contenido no enseñado.
- [ ] Cuatro pistas ocultas, específicas y progresivas para cada reto; ninguna frase genérica sustituye la orientación necesaria.
- [ ] Rectificación con resultado, desarrollo, causa, detección, reparación, comprobación, alternativas y repetición pertinente; no se limita a copiar la aceptación.
- [ ] Registro de autonomía 0–4, separado de la disponibilidad de entorno y de la puntuación.
- [ ] Repaso individual 24 h / 7 d / 30 d con datos definidos, conocimientos ya estudiados y decisión diferente para transferencia; recuperación de módulo empieza tras su cierre.
- [ ] En cierre de módulo, enlace directo a evaluación; desde cada evaluación, rectificación específica, rúbrica, refuerzo, retorno y próxima ruta.
- [ ] Cada competencia tiene defecto plausible y dato discriminante (interior/límites, empates y orden, cero/ausencia, tipo, repetición si aplica); se prueba versión correcta, variante incorrecta y restauración cuando hay entorno.
- [ ] Evidencia técnica que revelaría respuestas se separa del intento; cuarta pista incompleta y decisión defendida.
- [ ] Si hay carga elevada, etapas pequeñas y enlaces exactos a requisitos; recorrido conceptual separado de laboratorio.
- [ ] Fuentes fiables y vigentes; datos originales/ficticios, no secretos ni instrucciones inseguras.
- [ ] Estados de publicación, documental, técnico y pedagógico indicados sin mezclar.
- [ ] Navegación, índice, Plan Maestro, catálogo, imágenes y etiquetas accesibles cotejados.
- [ ] Sin redundancias, promesas profesionales sin evidencia, enlaces rotos ni respuestas reveladas por accidente.
- [ ] Dificultad y rúbrica coherentes con nivel objetivo y requisitos esenciales.
- [ ] Revisión del cambio, pruebas pertinentes y verificación posterior de main.

Para señales de revisión pedagógica: `python3 herramientas/verificar_pedagogia.py --hallazgos archivo.csv`. No sustituye resolver los ejercicios individualmente. Para comprobaciones estructurales: desde la raíz, `python3 herramientas/verificar_catalogo.py`. Puede usar `--inventario` y `--hallazgos` con archivos locales de salida. Los avisos son candidatos a revisar; incluso cero errores técnicos no prueba aprendizaje.
