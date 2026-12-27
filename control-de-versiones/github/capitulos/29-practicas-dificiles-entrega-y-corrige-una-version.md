# 29 · Prácticas difíciles: entrega y corrige una versión

[Anterior](28-practicas-intermedias-prepara-una-contribucion-revisable.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras mantenimiento, Actions y borrador.

Código de salida, ejecución y commit son diferentes; resultado verde no certifica otra revisión; borrador no publicado.

**Predice antes de comprobar:** Predice si un cambio de README arregla paso de validación que falla por archivo vacío.

Una propuesta cambia la ruta de la guía del taller. La página sigue existiendo, pero la comprobación busca el nombre anterior. Antes de preparar la entrega tienes que explicar ese fallo y demostrar la corrección.

El capítulo 24 distinguía la regla escrita de una ejecución real. Aquí esa diferencia importa: `guia/` y `guias/` son rutas distintas. La ruta equivocada puede hacer fallar el control aunque la página exista en la carpeta correcta.

## ¿Por qué?

Una comprobación que falla no dice por sí sola si falta el contenido o si la prueba apunta mal.

## ¿Para qué?

Para relacionar la causa, la corrección, la ejecución exitosa y la revisión que se entrega.

## ¿Cómo?

Usa un repositorio privado de práctica bajo tu control, con `guias/inicio.md` y una comprobación de GitHub Actions en una propuesta de cambio. Prepara una ejecución que busque `guia/inicio.md`, guarda el enlace al paso rojo, corrige solo la ruta y revisa que la ejecución verde corresponda a la nueva revisión. Prepara las notas y una entrega como borrador; no publiques nada real. Sin Actions puedes ensayar la condición en local y preparar las notas, pero no lo cuentes como validación de GitHub.

![Recorrido: Detecta el fallo, Comprueba el arreglo, Entrega la revisión](../assets/29-esquema.svg)

## ¿Cuándo usarlo?

Antes de entregar una corrección que alguien más debe poder comprobar sin pedirte una explicación por chat.

**Antes de rectificar:** Antes de arreglar el control, explica por qué modificar el contenido de la guía no resolvería el problema. Al final comprueba que el paso verde y el borrador corresponden al commit corregido.

## Comprueba tu resultado

Registra ruta incorrecta y correcta, paso que falló, identificador de la revisión corregida y enlace a la comprobación verde. Si no pudiste ejecutar Actions o crear el borrador, identifica esa parte como pendiente.

Intenta resolverlo primero. Si te atoras, abre [Pistas](29-practicas-dificiles-entrega-y-corrige-una-version-pistas.md). Al terminar, abre [Rectifica tu solución](29-practicas-dificiles-entrega-y-corrige-una-version-rectifica-tu-solucion.md) y compara tus evidencias.

## Un paso más

En ejecuciones repetidas de una propuesta, compara el identificador de la revisión: un resultado verde anterior no verifica un cambio nuevo.

**Fuentes:** [Registros de GitHub Actions](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs) · [Gestión de entregas](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) · [Acción checkout](https://github.com/actions/checkout).

## Tres retos independientes

Maqueta A contiene notas.md 0 bytes, checkout Success, test -s Failure código 1. B recupera «Hora 9»; etiqueta v1 todavía apunta A. No simules ninguna publicación.

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Clasifica log ficticio que falló por archivo vacío. **Aceptación:** Distingue ejecución, paso y causa mediante el registro ficticio, sin atribuir a otros pasos una prueba que no hicieron.

### Intermedia · transfiere

Propón restaurar contenido ficticio y volver a verificar la misma revisión. **Aceptación:** Propón una modificación mínima y detalla cómo vincular la siguiente comprobación al identificador de la revisión corregida.

### Difícil · decide

Redacta informe de entrega con fallo, arreglo, prueba y etiqueta sin simular publicación. **Aceptación:** Entrega una secuencia de reporte, corrección, verificación y versión propuesta, indicando qué estados siguen sin ejecución o publicación.

**Diagnóstico:** Si ejecución verde pertenece a otro commit, no usarla como evidencia.

[Pistas graduales](../practicas/29-pistas-3-0.md) · [Rectifica tu solución](../practicas/29-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Registro checkout correcto, test -s notas.md falla por archivo 0 bytes; identifica paso y causa.
- 7 días: Restituye contenido ficticio «Horario: 9» y propone nueva prueba con revisión distinta identificada.
- 30 días: Informe: fallo revisión A, corrección B, prueba B verde, etiqueta todavía A. Redacta estado sin afirmar publicación.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluaciones por tramos](../EVALUACION-ACUMULATIVA.md). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Volver a la guía](../README.md).
