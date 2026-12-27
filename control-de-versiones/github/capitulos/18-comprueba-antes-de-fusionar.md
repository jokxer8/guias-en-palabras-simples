# 18 · Qué comprobar antes de fusionar un pull request

[← Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras Actions, conflicto y revisión.

Comprobación verde confirma solo su prueba; revisión evalúa diff; protección de rama impone reglas; no desactivarlas.

**Predice antes de comprobar:** Predice qué no puede certificar un enlace correcto.

**Antes de empezar:** [08: GitHub Actions](08-github-actions.md), [09: leer un fallo](09-leer-un-error-en-actions.md) y [17: resolver un conflicto](17-resuelve-un-conflicto.md).

**Meta:** Distinguir conflicto, revisión de archivos y resultado automático. **Tiempo estimado:** 10 minutos.

Son tres preguntas distintas: qué rama recibirá el cambio, si el cambio en el archivo corresponde a lo pedido y qué logró comprobar una ejecución. La pestaña **Files changed** contesta solo la segunda; un estado automático no reemplaza esa lectura.

## 1. Revisa el destino y el cambio

- **¿Por qué?** «Se puede fusionar» describe la compatibilidad entre ramas, no si el cambio es correcto.
- **¿Para qué?** Para evitar entregar el cambio equivocado aunque el botón esté disponible.
- **¿Cómo?** En el pull request del capítulo 17, comprueba primero las ramas y luego abre **Files changed**.
- **¿Cuándo usarlo?** Antes de fusionar y después de cualquier commit que modifique la propuesta.

1. Comprueba **base: `practica17-base`** y **compare: `practica17-propuesta`**. El aviso de conflicto debería haber desaparecido.
2. Abre **Files changed**. Solo debe cambiar `color-practica.md`: `Color: azul` sale y `Color: verde` entra. Comprueba que no queden marcas ni cambios ajenos.
3. Anota el identificador del último commit que estás revisando. Si alguien añade otro commit, vuelve a verificar el diff y los resultados que correspondan a esa revisión.

![Maqueta: tres preguntas antes de fusionar. Base correcta → Sin conflicto → Diff esperado → Checks con alcance.](../../../assets/interfaz/18-1-comprueba-antes-de-fusionar.svg)

## 2. Lee las comprobaciones automáticas sin darles más alcance

- **¿Por qué?** Un check verde indica que pasó una comprobación concreta, no que se probó todo.
- **¿Para qué?** Para separar «pasó», «falló», «está pendiente» y «no se ejecutó».
- **¿Cómo?** Si el pull request muestra checks, abre su detalle, mira qué revisión se comprobó y lee el paso. Si no hay checks, registra «no ejecutado/no mostrado» según lo que puedas verificar.
- **¿Cuándo usarlo?** Cuando la propuesta cambia, cuando falla una prueba o cuando el repositorio exige checks para fusionar.

| Lo que ves | Qué hacer |
|---|---|
| Aprobado para esta revisión | Lee qué comprobó: por ejemplo, escribir un resumen no prueba el contenido del archivo. |
| Fallido o pendiente | Lee el fallo o espera el resultado. No saltes requisitos de protección. |
| No hay checks en la propuesta | No lo marques como aprobado. El flujo manual del capítulo 08 no se dispara al abrir este PR y un resultado de otra revisión no lo valida. |
| Check requerido que no aparece | Deja la propuesta abierta y comprueba si el flujo correcto se ejecutó. No cambies las reglas para desbloquearlo. |

![Maqueta: lee lo que un check demuestra. Revisión actual → Estado del check → Detalle del paso → Decisión anotada.](../../../assets/interfaz/18-2-comprueba-antes-de-fusionar.svg)

**Práctica:** registra cuatro resultados: destino, conflicto, diff y check. Ejemplo de un repositorio sin comprobaciones en este PR: «Base de práctica correcta; sin conflicto; una línea esperada; check no mostrado». No ejecutes un flujo de pago ni un flujo adicional para completar el ejercicio. Si quieres comparar pantallas, relee la ejecución que ya usaste en el [08](08-github-actions.md).

**Ponlo a prueba:** Si el enlace abre bien pero el cambio también borró un párrafo ajeno, indica qué evidencia habría pasado, cuál habría fallado y qué decisión tomarías antes de fusionar.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** puedes explicar por qué «sin conflicto», «diff esperado» y «check aprobado» no significan lo mismo. No hace falta fusionar el PR de práctica.

</details>

[GitHub Docs: comprobaciones de estado](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/collaborating-on-repositories-with-code-quality-features/about-status-checks)

[← Capítulo 17](17-resuelve-un-conflicto.md) · [Volver al índice](../README.md)

## Tres retos independientes

Prueba de enlace: Success; comprobación móvil no realizada. En intermedia, check de formato Markdown correcto y enlace docs/ejemplo.md ausente. Difícil: regla de revisión pendiente pese a check Success.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Clasifica prueba verde de enlace y prueba móvil ausente. **Aceptación:** Clasifica qué comprobación tiene evidencia y cuál no; delimita el alcance del resultado positivo.

### Intermedia · transfiere

Revisa PR con check correcto pero ruta de ejemplo incorrecta. **Aceptación:** Explica cómo reproducir el fallo de ruta aunque otra comprobación sea positiva, y formula una observación accionable.

### Difícil · decide

Merge está bloqueado por regla de revisión. Decide sin desactivar seguridad. **Aceptación:** Identifica el bloqueo de revisión y la forma de conservar las reglas mientras se solicita o espera evidencia válida.

**Diagnóstico:** Si check no aparece, diferencia no ejecutado, omitido y fallo.

[Pistas graduales](../practicas/18-pistas-3-0.md) · [Rectifica tu solución](../practicas/18-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Maqueta: prueba de enlace verde, formato móvil no probado. Separa resultados.
- 7 días: Check README OK, enlace docs/ejemplo.md apunta a archivo ausente; redacta comentario.
- 30 días: Revisión obligatoria no existe aunque check verde; decide estado sin tocar protecciones.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 17–18](../EVALUACION-ACUMULATIVA.md#tramo-17-18). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar check, revisión, regla de protección y evidencia faltante y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](17-resuelve-un-conflicto.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 19](19-prepara-instrucciones-para-colaborar.md).
