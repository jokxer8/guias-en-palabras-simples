# 20 · Integra lo aprendido en una entrega verificable

[← Capítulo 19](19-prepara-instrucciones-para-colaborar.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras issue, PR y permalink.

Trazabilidad enlaza problema, cambio y revisión exacta; cierre es distinto de entrega; evidencia de prueba incluye resultado observado.

**Predice antes de comprobar:** Predice qué enlace sigue válido al cambiar main.

Alguien ve que corregiste un enlace, pero el archivo actual no le dice cuál fue el cambio ni cómo se verificó.

**Meta:** Relaciona el reporte, la propuesta y la revisión que entregaste.  
**Antes de empezar:** Usa `mi-primer-proyecto`, privado y propio, con la plantilla del 16 y las comprobaciones del 18. No uses la propuesta documental que quedó abierta en el 19 como si fuera una corrección.

El issue dice qué falló, la propuesta muestra cómo se corrigió y el enlace a un commit identifica lo que se entregó. Recuperas el reporte del 11, la revisión del 12 y el enlace fijo del 13 para que otra persona pueda seguirlos en ese orden.

## 1. Une el problema a la evidencia

- **¿Por qué?** La etiqueta de una versión y el estado de un reporte responden preguntas distintas.
- **¿Para qué?** Mostrar qué se arregló, cómo se revisó y qué revisión se entregó.
- **¿Cómo?** Vincula un reporte, un pull request y un enlace a una revisión exacta. Usa las técnicas de 11, 12 y 13.
- **¿Cuándo usarlo?** Al cerrar una mejora que quieres explicar después.

```mermaid
flowchart LR
    A["Describe el problema"] --> B["Revisa y comprueba el arreglo"] --> C["Conserva evidencia de la entrega"]
```

**El recorrido en texto:** Describe el problema → Revisa y comprueba el arreglo → Conserva evidencia de la entrega.

## Práctica

Consulta [reportar](11-reportar-un-enlace-roto.md), [revisar](12-revisar-un-cambio-pequeno.md), [crear un enlace permanente](13-enlace-permanente.md), [comprobar antes de fusionar](18-comprueba-antes-de-fusionar.md) y, para la extensión, [publicar una versión](06-tu-primera-release.md).

Crea en tu proyecto de práctica un issue sobre un enlace ficticio que realmente no lleva al destino correcto. En una rama nueva corrige solo ese enlace y abre un pull request citando el issue. Si quieres que GitHub lo cierre al fusionar a la rama predeterminada, escribe `Closes #N` en la descripción, cambiando `N` por el número real de tu issue.

Revisa las ramas, el cambio y las comprobaciones como en el 18. Si la prueba manual funciona y los requisitos están cumplidos, fusiona en tu repositorio privado. Comprueba el enlace en la rama predeterminada y anota un enlace permanente a la revisión que miraste. Si no puedes fusionar, registra «pendiente» y no publiques una versión como validada.

Compara el antes y el después. Tu ficha de entrega debe contener el número de issue, el enlace del pull request, la revisión exacta y la prueba manual con su resultado. Como extensión, usa el capítulo 06 para una versión de práctica nueva, sin reutilizar una etiqueta existente.

**Ponlo a prueba:** Imagina que alguien abre tu evidencia cuando `main` ya cambió. Indica qué enlace le muestra la revisión original y qué otra evidencia necesita para confirmar que resolvía el problema.

## Un paso más

Una versión referencia una revisión; no prueba por sí sola que el enlace funcione. Separa siempre prueba manual y automática.

**Fuente de consulta:** [Documentación de GitHub](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository).

## Tres retos independientes

Issue 1 describe enlace; PR2 propone; commit A lo registra. Para el informe revisión B, ruta docs/agenda.md, contenido esperado «Lunes 9»; la maqueta muestra ese mismo texto. Release v1 apunta A, PR fusionado en B.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Relaciona issue ficticio 1, PR2 y commit A. **Aceptación:** Identifica problema, propuesta y revisión mediante tres referencias y explica la función de cada una.

### Intermedia · transfiere

Redacta informe con prueba de ruta y revisión exacta. **Aceptación:** Incluye un resultado de comprobación reproducible, revisión concreta y diferencia entre observado y esperado.

### Difícil · decide

PR fusionado pero Release anterior; decide estado. **Aceptación:** Clasifica por separado estado de integración y estado de entrega; indica qué referencia falta comprobar.

**Diagnóstico:** Si informe refiere etiqueta antigua, verifica commit de entrega.

[Pistas graduales](../practicas/20-pistas-3-0.md) · [Rectifica tu solución](../practicas/20-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Relaciona issue 4, PR5 y commit C en una ficha de corrección de mapa.
- 7 días: Informe de prueba: revisión abc y enlace docs/mapa.md abre contenido «Ruta». Escribe observado/esperado.
- 30 días: PR fusionado en B, Release v1 apunta A. Determina qué versión está entregada.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 19–20](../EVALUACION-ACUMULATIVA.md#tramo-19-20). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar trazabilidad issue, pr, commit, prueba y release y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](19-prepara-instrucciones-para-colaborar.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 21](21-agrupa-trabajo-para-una-entrega-con-hitos.md).
