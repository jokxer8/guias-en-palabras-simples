# 14 · Deshaz un cambio sin borrar el historial

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](13-enlace-permanente.md) · [Siguiente →](15-compara-dos-versiones.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras historial y PR.

Revertir crea cambio inverso; revert PR suele abrir nueva propuesta; no equivale a eliminar commit.

**Predice antes de comprobar:** Predice qué ocurre con historial y texto tras revertir.

**Antes de empezar:** Prepara el cambio descartable que indica el capítulo; no reviertas el arreglo real del 12. Consulta: [04](04-ramas-y-pull-requests.md), [12](12-revisar-un-cambio-pequeno.md).

**Meta:** Revertir un pull request de práctica y comprobar qué se deshizo. Usa solo tu repositorio privado `mi-primer-proyecto`. **Tiempo estimado:** 15 minutos.

Cerrar una propuesta sin fusionarla impide que llegue a la rama de destino. Revertir hace otra cosa: prepara una segunda propuesta para deshacer los efectos de una que ya llegó. El historial conserva tanto el cambio original como su inverso.

## 1. Crea un cambio descartable y deja evidencia

**¿Por qué?** Si practicas con un arreglo real, puedes romper algo útil. Una prueba separada hace inequívoco qué se debe deshacer.

**¿Para qué?** Para tener dos estados comparables sin tocar el arreglo del capítulo 12.

**¿Cómo?** En la rama predeterminada, crea el archivo aparte `aviso-practica.md`, con una línea: `Aviso: en revisión.`. Crea una rama de práctica desde ahí. Cambia solo esa línea por `Aviso: listo.` y abre un pull request hacia la rama predeterminada. Comprueba **Files changed**; debe mostrar ese único archivo. Si las reglas de tu repositorio lo permiten, fusiónalo en GitHub y verifica que la rama predeterminada muestre `Aviso: listo.`. No modifiques el README de la práctica anterior.

**¿Cuándo usarlo?** Cuando quieres aprender a revertir sin tocar trabajo real ni modificar una rama protegida.

![Maqueta: Antes del PR; Aviso: en revisión.; aviso-practica.md; Después del PR; Aviso: listo.; Un archivo, una línea.](../../../assets/interfaz/14-1-revertir-un-cambio.svg)

## 2. Revisa la reversión antes de fusionarla

**¿Por qué?** Revertir añade un cambio inverso; no borra lo ocurrido. Puede entrar en conflicto si después se modificó lo mismo.

**¿Para qué?** Para recuperar el estado deseado sin reescribir el historial.

**¿Cómo?** Abre el PR fusionado y pulsa **Revert** si GitHub lo muestra. Completa la propuesta de reversión apuntando a la rama predeterminada. Antes de fusionar, abre **Files changed**: la línea añadida debe ser `Aviso: en revisión.` y la eliminada, `Aviso: listo.`. Si falta el botón, hay conflicto o aparece un archivo inesperado, detente y anota qué pasó. Si el diff coincide y tienes permiso, fusiona y revisa el archivo y su historial.

**¿Cuándo usarlo?** Cuando un cambio ya se incorporó y necesitas deshacer sus efectos dejando registro. En un equipo, coordina antes de revertir.

![Maqueta: Pull request original; Aviso: listo.; Merged; Pull request de reversión; Aviso: en revisión.; Revisa Files changed.](../../../assets/interfaz/14-2-revertir-un-cambio.svg)

**Ponlo a prueba:** Antes de abrir la segunda propuesta, anota qué línea debería salir y cuál volver. Si ves otro archivo además de `aviso-practica.md`, explica por qué no seguirías aunque la propuesta diga «Revert».

<details>
<summary>Compara con el resultado guiado</summary>

**Comprueba:** La rama predeterminada vuelve a mostrar `Aviso: en revisión.`. El historial conserva la introducción del cambio y su reversión; los archivos de los capítulos 11 y 12 quedan intactos.

</details>

[GitHub Docs: revertir un pull request](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request)

## Tres retos independientes

A contiene fecha correcta, B añade «Fecha errónea». En la intermedia, revisión agrega «Sala D» válida y «Hora 99» inválida, requisito hora 13. En la difícil hora 8→9 errónea→10 acordada.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Describe revertir agregado «Fecha errónea». **Aceptación:** Identifica el cambio incorrecto, la corrección propuesta y qué elementos debe conservar el historial.

### Intermedia · transfiere

Revisión incluye dos cambios, solo uno incorrecto; propone modificación puntual. **Aceptación:** Delimita la modificación puntual y ofrece una comprobación que asegure que el otro cambio permanece.

### Difícil · decide

Una reversión genera conflicto con corrección posterior. Decide. **Aceptación:** Explica qué corrección posterior está en riesgo y qué evidencia necesitas contrastar antes de completar la reversión.

**Diagnóstico:** Si cambio afecta líneas modificadas después, puede haber conflicto; detente.

[Pistas graduales](../practicas/14-pistas-3-0.md) · [Rectifica tu solución](../practicas/14-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: En maqueta A nota correcta, B fecha errónea, C revierte B; identifica contenido e historia.
- 7 días: Un commit agrega horario correcto y sala incorrecta; propone corrección que conserva horario.
- 30 días: Error Sala 1→2 y cambio posterior 2→3 acordado; decide si revertir automáticamente o revisar.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 11–16](../EVALUACION-ACUMULATIVA.md#tramo-11-16). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 15](15-compara-dos-versiones.md).
