# 29 · Prácticas difíciles: entrega y corrige una versión

[Anterior](28-practicas-intermedias-prepara-una-contribucion-revisable.md) · [Índice](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Una propuesta cambia la ruta de la guía del taller. La página sigue existiendo, pero la comprobación busca el nombre anterior. Antes de preparar la entrega tienes que explicar ese fallo y demostrar la corrección.

## ¿Por qué?

Una comprobación que falla no dice por sí sola si falta el contenido o si la prueba apunta mal.

## ¿Para qué?

Para relacionar la causa, la corrección, la ejecución exitosa y la revisión que se entrega.

## ¿Cómo?

Usa un repositorio privado de práctica bajo tu control, con `guias/inicio.md` y una comprobación de GitHub Actions en una propuesta de cambio. Prepara una ejecución que busque `guia/inicio.md`, guarda el enlace al paso rojo, corrige solo la ruta y revisa que la ejecución verde corresponda a la nueva revisión. Prepara las notas y una entrega como borrador; no publiques nada real. Sin Actions puedes ensayar la condición en local y preparar las notas, pero no lo cuentes como validación de GitHub.

![Recorrido: Detecta el fallo, Comprueba el arreglo, Entrega la revisión](../assets/29-esquema.svg)

## ¿Cuándo usarlo?

Antes de entregar una corrección que alguien más debe poder comprobar sin pedirte una explicación por chat.

## Comprueba tu resultado

Registra ruta incorrecta y correcta, paso que falló, identificador de la revisión corregida y enlace a la comprobación verde. Si no pudiste ejecutar Actions o crear el borrador, identifica esa parte como pendiente.

Intenta resolverlo primero. Si te atoras, abre [Pistas](29-practicas-dificiles-entrega-y-corrige-una-version-pistas.md). Al terminar, abre [Rectifica tu solución](29-practicas-dificiles-entrega-y-corrige-una-version-rectifica-tu-solucion.md) y compara tus evidencias.

## Un paso más

En ejecuciones repetidas de una propuesta, compara el identificador de la revisión: un resultado verde anterior no verifica un cambio nuevo.

**Fuentes:** [Registros de GitHub Actions](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs) · [Gestión de entregas](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) · [Acción checkout](https://github.com/actions/checkout).
