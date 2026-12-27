# 19 · Prepara instrucciones para colaborar

[← Capítulo 18](18-comprueba-antes-de-fusionar.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [Siguiente: capítulo 20](20-integra-y-demuestra-tu-entrega.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras plantillas y evidencia.

CONTRIBUTING explica contribuciones; requisitos, pasos y pruebas orientan; no concede permisos ni garantiza aceptación.

**Predice antes de comprobar:** Predice si «envía cambios» basta para una persona nueva.

«El enlace no funciona» no le dice a otra persona dónde mirar ni qué debería ocurrir.

**Meta:** Escribe instrucciones para que cualquiera pueda reproducir un reporte.  
**Antes de empezar:** Trabaja en el repositorio privado de los capítulos 16 y 18. No invites a terceros y usa solo datos inventados.

El README ayuda a usar el proyecto. El archivo de contribución explica cómo ayudar a mantenerlo: qué aceptar, qué evidencia pedir y cómo revisar sin compartir datos sensibles. El reporte reproducible del 11 y la plantilla del 16 son el punto de partida.

## 1. Explica qué recibir y cómo comprobarlo

- **¿Por qué?** Sin contexto, dos personas pueden estar probando enlaces distintos.
- **¿Para qué?** Recibir reportes que se puedan repetir y propuestas fáciles de revisar.
- **¿Cómo?** Indica qué cambios acepta el proyecto, cómo reportarlos y qué resultado confirma una corrección.
- **¿Cuándo usarlo?** Antes de pedir retroalimentación o abrir un proyecto a contribuciones.

```mermaid
flowchart LR
    A["Lee las reglas"] --> B["Redacta un reporte que se pueda repetir"] --> C["Comprueba la propuesta"]
```

**El recorrido en texto:** Lee las reglas → Redacta un reporte que se pueda repetir → Comprueba la propuesta.

## Práctica

Si necesitas el formato de reporte, vuelve al [capítulo 16](16-plantilla-para-reportar-errores.md).

Crea una rama de práctica en GitHub. Agrega `CONTRIBUTING.md` en la raíz. Si ya existe, edita su copia en esa rama sin reemplazar el contenido vigente. Escribe tres bloques cortos.

1. **Qué aceptamos:** mejoras de documentación y enlaces de ejemplo.
2. **Qué debes incluir:** página, elemento, pasos, resultado esperado y observado. Menciona por su nombre la plantilla del capítulo 16; enlázala solo si el archivo existe en tu repositorio.
3. **Cómo comprobarlo:** abre la página, sigue el enlace corregido y anota si llegaste al destino acordado.

Abre una propuesta de cambio (pull request) hacia la rama predeterminada. En **Files changed**, verifica que solo cambiaste el alcance previsto. Usa el reporte ficticio «Desde el README, hago clic en Ejemplo; esperaba ver la guía y vi un enlace roto». Deja la propuesta sin fusionar.

**Ponlo a prueba:** Ponte en el lugar de alguien que nunca entró a tu proyecto. Usa tus instrucciones para describir un enlace roto ficticio y anota el primer punto en que hayas tenido que adivinar algo.

## Un paso más

Las instrucciones explican las reglas del proyecto; la plantilla recoge datos para un caso. No copies toda la política dentro del formulario.

**Fuente de consulta:** [Documentación de GitHub](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/setting-guidelines-for-repository-contributors).

## Tres retos independientes

Ejemplo reporte: revisión A y README con enlace a archivo ausente. Propuesta PR4 corrige docs/guia.md. En difícil, solo revisaste el documento en Linux; la aplicación de ejemplo requiere Windows y no fue ejecutada.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta guía breve para reportar error. **Aceptación:** Escribe pasos de reporte, un caso reproducible y criterio verificable sin pedir datos privados.

### Intermedia · transfiere

Incluye ruta de prueba y forma de explicar evidencia para propuesta. **Aceptación:** Incluye instrucciones de prueba, qué resultado registrar y dónde localizarlo en una propuesta.

### Difícil · decide

Contribuidor no puede ejecutar por plataforma: define política honesta. **Aceptación:** Distingue revisión documental de ejecución e indica la limitación de plataforma y el estado aún pendiente.

**Diagnóstico:** Si no puede probar, documenta alternativa y estado pendiente.

[Pistas graduales](../practicas/19-pistas-3-0.md) · [Rectifica tu solución](../practicas/19-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Redacta guía para informar un enlace roto de un repositorio ficticio.
- 7 días: Incluye cómo probar README→docs/manual.md en revisión propia y registrar salida.
- 30 días: Una contribución para Windows se leyó en Linux sin ejecutar; pide evidencia sin fingir soporte.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 19–20](../EVALUACION-ACUMULATIVA.md#tramo-19-20). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 20](20-integra-y-demuestra-tu-entrega.md).
