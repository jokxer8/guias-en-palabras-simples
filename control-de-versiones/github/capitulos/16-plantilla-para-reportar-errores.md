# 16 · Crea una plantilla para reportar errores

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](15-compara-dos-versiones.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras issue reproducible.

Plantilla Markdown define preguntas y estructura; .github/ISSUE_TEMPLATE aloja plantillas; `---` delimita metadatos YAML si se usan.

`name:` y `about:` son claves seguidas de su valor; `---` abre y cierra metadatos. En Markdown `##` es encabezado de segundo nivel y `1.` inicia lista numerada. No son instrucciones para la terminal.

**Predice antes de comprobar:** Predice campos que faltan en un reporte; modifica una pregunta.

**Antes de empezar:** Parte del reporte reproducible del 11; usa una rama y el repositorio privado. Consulta: [04](04-ramas-y-pull-requests.md), [11](11-reportar-un-enlace-roto.md), [12](12-revisar-un-cambio-pequeno.md).

**Meta:** Convertir el ejemplo del capítulo 11 en una plantilla reutilizable en tu repositorio privado `mi-primer-proyecto`. **Tiempo estimado:** 12 minutos.

Una plantilla no informa de un error por sí sola: ofrece preguntas que guían a quien lo reporta. Sus datos iniciales, como `name` y `about`, anuncian la plantilla; el cuerpo pide evidencia. La carpeta `.github/ISSUE_TEMPLATE/` indica a GitHub dónde encontrarla.

## 1. Convierte un buen reporte en preguntas

**¿Por qué?** Un título como «No funciona» no permite repetir el problema.

**¿Para qué?** Para pedir solo lo necesario: cómo reproducirlo, qué pasó y qué debería pasar.

**¿Cómo?** Abre [el ejercicio del enlace roto](11-reportar-un-enlace-roto.md). En el repositorio de práctica, confirma que **Issues** esté habilitado. Crea el siguiente archivo en una rama y comprueba su ruta en la propuesta antes de incorporarla a la rama predeterminada. No agregues nombres reales, correos, secretos ni datos de clientes. `name` y `about` son los textos que verá la persona al elegir la plantilla.

Ruta: `.github/ISSUE_TEMPLATE/reporte-de-error.md`.

```markdown
---
name: Reporte de error
about: Explica cómo reproducir un fallo y qué debería pasar.
---

## Pasos para reproducir
1.
2.

## Resultado observado
¿Qué pasó?

## Resultado esperado
¿Qué debía pasar?
```

**¿Cuándo usarlo?** Cuando empiezas a recibir reportes repetidos. Si apenas necesitas apuntar una tarea personal, un issue normal basta.

![Maqueta: Capítulo 11; Reporte de enlace roto; Pasos + observado + esperado; Plantilla reutilizable; Reporte de error; Pide la misma información útil.](../../../assets/interfaz/16-1-plantilla-para-reportar-errores.svg)

## 2. Abre el formulario como si fueras otra persona

**¿Por qué?** Guardar el archivo no demuestra que GitHub lo reconozca ni que las preguntas se entiendan.

**¿Para qué?** Para detectar una ruta equivocada o una plantilla que pide demasiada información.

**¿Cómo?** Después de incorporar el archivo a la rama predeterminada, abre **Issues → New issue**. Selecciona «Reporte de error» y comprueba que el cuerpo contenga las tres preguntas. Rellena una vista de prueba con el caso ficticio del capítulo 11, sin enviarla. Si no aparece el selector, verifica la ruta exacta, que el archivo termine en `.md` y que el encabezado inicial esté entre dos líneas `---`. Si la política del repositorio no permite editar la rama predeterminada, no la cambies para completar el ejercicio.

**¿Cuándo usarlo?** Después de crear o cambiar una plantilla, antes de decirle al equipo que la use.

![Maqueta: Issues → New issue; Elige Reporte de error; Todavía no se publica; Editor del issue; Tres secciones visibles; Completa la prueba y cancela.](../../../assets/interfaz/16-2-plantilla-para-reportar-errores.svg)

**Ponlo a prueba:** Imagina un botón «Imprimir» que abre la pantalla equivocada. Sin publicar nada, decide qué escribirías en cada campo y qué eliminarías si el formulario pidiera información innecesaria.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** Otra persona podría escribir un reporte concreto con la plantilla. La práctica se verifica en el editor sin publicar un issue de relleno.

</details>

[GitHub Docs: configurar plantillas de issues](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)

## Tres retos independientes

Maqueta README#agenda ausente en versión v1.0 revisión abc. El formulario incluye un campo contraseña; no introduzcas credenciales reales.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Redacta tres preguntas para enlace roto. **Aceptación:** Redacta tres campos que permitan reconstruir una incidencia e identificar su resultado observado y esperado.

### Intermedia · transfiere

Diseña plantilla que pida revisión y versión, sin datos personales. **Aceptación:** Formula, además, cómo obtener versión y revisión sin pedir información innecesaria o privada.

### Difícil · decide

Plantilla pide contraseña para diagnosticar; corrige. **Aceptación:** Elimina cualquier campo de credencial y reemplázalo por datos de diagnóstico no sensibles, suficientes para reproducir.

**Diagnóstico:** Si plantilla no aparece, comprueba ubicación/ramas y formato.

[Pistas graduales](../practicas/16-pistas-3-0.md) · [Rectifica tu solución](../practicas/16-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Diseña tres campos para reportar enlace de calendario roto con versión y esperado.
- 7 días: Plantilla pide revisión y versión del manual sin datos personales; rellena ejemplo A, v1.
- 30 días: Formulario pide contraseña, URL privada y captura con token. Sustituye por datos sanitizados útiles.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 11–16](../EVALUACION-ACUMULATIVA.md#tramo-11-16). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). Antes de continuar, demuestra que puedes aplicar plantilla de issue, campos no sensibles y criterio y recuperar lo aprendido en este tramo sin abrir primero la respuesta. Si necesitas refuerzo, vuelve al [inicio del tramo](11-reportar-un-enlace-roto.md) y repite el caso de recuperación; registra la ayuda. [Continuar al capítulo 17](17-resuelve-un-conflicto.md).
