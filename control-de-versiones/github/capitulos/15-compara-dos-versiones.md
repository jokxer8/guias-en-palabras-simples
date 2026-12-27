# 15 · Compara dos versiones

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](14-revertir-un-cambio.md) · [Siguiente →](16-plantilla-para-reportar-errores.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras etiqueta y enlace permanente.

Comparar base y compare muestra diferencias entre dos revisiones; invertirlas invierte sentido; revisión identifica punto.

**Predice antes de comprobar:** Predice cuál archivo aparece añadido al comparar v1→v2.

**Antes de empezar:** Conserva `v0.1.0`. Si no tienes la primera etiqueta, vuelve al 06 antes de preparar la segunda. Consulta: [06](06-tu-primera-release.md), [13](13-enlace-permanente.md).

**Meta:** Usar la etiqueta `v0.1.0` del capítulo 06 y un cambio de documentación en tu repositorio privado. **Tiempo estimado:** 12 minutos.

En esta comparación, **base** es el punto de partida y **compare** el punto al que llegaste. Las etiquetas del capítulo 06 permiten fijar ambos puntos aunque después se siga trabajando en `main`. Un `+` en el resultado indica que algo está en la versión posterior y no en la base.

## 1. Prepara dos puntos de referencia

**¿Por qué?** Una rama avanza. La etiqueta identifica el commit de una entrega concreta y te permite volver a esa foto del proyecto.

**¿Para qué?** Para separar lo que ya se entregó de lo que vino después.

**¿Cómo?** En [tu primera Release](06-tu-primera-release.md) usaste `v0.1.0`. Abre esa etiqueta y confirma que el archivo `notas-version.md` todavía no existe en esa revisión. En la rama principal de `mi-primer-proyecto`, agrega ese archivo con una línea de práctica: «Esta versión incluye notas de uso». Guarda el cambio. Desde **Releases**, crea una versión de práctica con `v0.1.1` apuntando a la rama que contiene el archivo; no uses una etiqueta existente ni muevas `v0.1.0`. Antes de seguir, abre `v0.1.1` y confirma que sí contiene el archivo. Si ya usaste `v0.1.1`, elige una etiqueta nueva y reemplázala en la comparación.

**¿Cuándo usarlo?** Cuando quieres revisar dos entregas sin mezclar cambios que llegaron después.

![Maqueta: v0.1.0; Sin notas-version.md; Etiqueta de la primera entrega; v0.1.1; Con notas-version.md; Etiqueta posterior al cambio.](../../../assets/interfaz/15-1-compara-dos-versiones.svg)

## 2. Lee la comparación en el sentido correcto

**¿Por qué?** Si inviertes las etiquetas, un archivo nuevo puede parecer eliminado.

**¿Para qué?** Para escribir notas de versión basadas en los archivos y no solo en el título de los commits.

**¿Cómo?** Abre la página principal de tu repositorio de práctica. Añade `/compare/v0.1.0...v0.1.1` al final de su URL, sin texto después del nombre del repositorio antes de `/compare/`. Comprueba en la página que **base** sea la etiqueta anterior y **compare**, la posterior. En los archivos cambiados, busca `notas-version.md`: debe salir como añadido. Entre dos etiquetas pueden aparecer otros cambios ya incorporados; no los borres. Distingue cuál es el archivo de esta práctica. Aquí las etiquetas están en la misma secuencia de la rama principal; no uses este ejemplo para sacar conclusiones sobre ramas divergentes.

**¿Cuándo usarlo?** Antes de explicar qué se entregó, revisar una regresión o enviar a alguien un resumen de cambios.

![Maqueta: Base · v0.1.0; Punto de partida; La versión anterior; Compare · v0.1.1; + notas-version.md; La versión posterior.](../../../assets/interfaz/15-2-compara-dos-versiones.svg)

**Ponlo a prueba:** Antes de abrir la comparación, decide qué signo esperas para `notas-version.md`. Explica cómo cambiaría tu lectura si intercambiaras las etiquetas por error.

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** Escribe una nota de una línea basada en lo que ves: «Se añadió notas-version.md entre v0.1.0 y v0.1.1». Guarda la URL y comprueba que asignaste cada etiqueta al lado correcto.

</details>

[GitHub Docs: comparar commits y etiquetas](https://docs.github.com/en/pull-requests/how-tos/commit-changes/comparing-commits)

## Tres retos independientes

v1 contiene A; v2 contiene A y B sin modificar A. Otras revisiones: A contiene nota.md «hora 8», B cambia a «hora 9» y agrega mapa.md. Notas de v2 anuncian manual, pero no aparece en su diff.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Compara maqueta v1 con A y v2 con A,B. **Aceptación:** Identifica los términos base y compare, y clasifica los archivos por añadido, modificado o retirado.

### Intermedia · transfiere

Compara dos entregas con nota corregida y nuevo fichero. **Aceptación:** Enumera las dos diferencias por tipo y las relaciona con versiones bien identificadas.

### Difícil · decide

Las notas dicen «nuevo manual» pero diff no tiene archivo; decide. **Aceptación:** Localiza la discrepancia entre notas y archivos e indica la referencia que debes comprobar antes de afirmar la entrega.

**Diagnóstico:** Si lista de archivos parece inversa, verifica orden base/compare.

[Pistas graduales](../practicas/15-pistas-3-0.md) · [Rectifica tu solución](../practicas/15-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Maqueta v1 {A,C}, v2 {A,B}: clasifica agregado retirado conservado.
- 7 días: A README «Inicio»; B README «Guía» y nuevo mapa.md: documenta cambios.
- 30 días: Notas v2 anuncian manual.pdf pero diff no contiene ese archivo. Comprueba revisión y no afirmes entrega.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 11–16](../EVALUACION-ACUMULATIVA.md#tramo-11-16). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 16](16-plantilla-para-reportar-errores.md).
