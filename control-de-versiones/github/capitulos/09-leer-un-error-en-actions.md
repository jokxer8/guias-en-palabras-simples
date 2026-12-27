# 09 · GitHub Actions: encuentra el primer error

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-github-actions.md) · [Siguiente →](10-respuestas-en-discussions.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras workflow, job y step.

Primer error causal no siempre es última línea; código de salida distinto de cero suele indicar fallo; estado omitido no se ejecutó.

`inputs.resultado` representa lo que elegiste en el formulario; `${{ ... }}` hace que Actions lea esa opción. `env` la pone en la variable `RESULTADO` del ejecutor. `run: |` conserva varias líneas; el shell `if [ "$RESULTADO" = "falla" ]; then` comprueba igualdad de texto, `fi` cierra la condición, `>&2` envía mensaje a salida de errores, `exit 1` termina con fallo. `printf` escribe el mensaje y `>>` lo añade a Summary; no hace falta dominar Bash para interpretar el log.

**Predice antes de comprobar:** Predice qué línea explica fallo Intenta abrir ruta y compara mensaje.

**Antes de empezar:** Entiende qué es un flujo manual. Si no ejecutaste el anterior, completa este con las maquetas. Consulta: [08](08-github-actions.md).

Un círculo rojo te avisa que algo falló. El registro del paso te dice dónde empezar. **Meta:** encontrar el nombre del paso y la línea que explica un fallo. **Tiempo estimado:** 12 minutos. Usa el repositorio privado de la [guía 08](08-github-actions.md).

![Ruta para localizar un fallo: abre la ejecución, luego el trabajo y finalmente el registro del paso.](../../../assets/ruta-error-actions.svg)

Una ejecución tiene **trabajos**, cada trabajo tiene **pasos** y cada paso puede escribir mensajes. El código `0` suele comunicar éxito; `exit 1` termina este ejemplo como fallo a propósito. El mensaje de la práctica explica por qué se eligió esa salida.

## 1. Compara dos ejecuciones de la misma tarea

- **¿Por qué?** Si solo cambias una opción, puedes relacionar el resultado con lo que cambiaste.
- **¿Para qué?** Para tener un caso que funciona y otro que falla a propósito, sin tocar el proyecto real.
- **¿Cómo?** Crea `.github/workflows/practica-registros.yml` con el ejemplo de abajo en la rama predeterminada. En **Actions → Práctica de registros → Run workflow**, elige esa rama y ejecuta primero con `correcto`. Espera a que termine. Repite con `falla` en la misma rama y sin editar el archivo.
- **¿Cuándo usarlo?** Cuando quieras aprender a leer un fallo o repetir una prueba cambiando solo una cosa.

![Maqueta de Run workflow con la rama main y dos opciones en resultado: correcto y falla.](../../../assets/interfaz/09-1-opciones.svg)

~~~yaml
name: Práctica de registros
on:
  workflow_dispatch:
    inputs:
      resultado:
        description: Resultado de la práctica
        type: choice
        required: true
        default: correcto
        options:
          - correcto
          - falla
permissions: {}
jobs:
  practica:
    runs-on: ubuntu-latest
    steps:
      - name: Comprobar la opción
        env:
          RESULTADO: ${{ inputs.resultado }}
        run: |
          if [ "$RESULTADO" = "falla" ]; then
            printf '%s\n' 'Práctica: seleccionaste falla.' >&2
            exit 1
          fi
          printf '%s\n' 'Práctica completada' >> "$GITHUB_STEP_SUMMARY"
~~~

El flujo se inicia a mano. No usa secretos, acciones externas ni despliegues. Antes de arrancar, revisa los minutos disponibles de tu cuenta; también puedes practicar leyendo solo las maquetas.

## 2. Lee el mensaje que explica el fallo

- **¿Por qué?** El aviso del código de salida confirma el fallo, pero un número solo no te dice su causa.
- **¿Para qué?** Para dejar una nota que otra persona pueda comprobar: ejecución, paso y mensaje útil.
- **¿Cómo?** Abre la ejecución fallida, selecciona el trabajo `practica` y abre **Comprobar la opción**. Busca «Práctica: seleccionaste falla.» en el registro del paso. Compáralo con **Summary** de la ejecución correcta, donde se espera «Práctica completada».
- **¿Cuándo usarlo?** Al investigar una tarea fallida. Si el trabajo ni siquiera empezó, comienza por el aviso que aparezca en el resumen.

![Maqueta de un registro: Comprobar la opción falló; el mensaje de la práctica precede al aviso sobre el código de salida.](../../../assets/interfaz/09-2-registro.svg)

**Ponlo a prueba:** Antes de correr el ejemplo, predice qué paso mirarías con cada opción. Si una ejecución aparece roja pero su primer trabajo jamás arrancó, explica por qué no puedes atribuirlo al `exit 1` escrito en él.

## Comprueba que lo entendiste

- [ ] Puedo distinguir el **flujo** (la receta), el **trabajo** (`practica`) y el **paso** que registró el fallo.
- [ ] Mi nota distingue la causa del aviso: «Seleccioné `falla`; el paso Comprobar la opción registró esa selección y terminó con código 1».
- [ ] Si uso la maqueta, la describo como lectura; si lo ejecuté, puedo volver a abrir ambas ejecuciones.

Si no ves **Run workflow**, comprueba que el archivo llegó a la rama predeterminada y que tienes permiso de escritura. No publiques registros de proyectos reales sin revisar si contienen datos sensibles.

[GitHub: ejecutar a mano](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) · [GitHub: consultar los registros](https://docs.github.com/en/actions/how-tos/monitor-workflows/use-workflow-run-logs) · [GitHub: facturación de Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

## Tres retos independientes

Registro fácil: localizar guía.md → Failure «archivo no existe»; resumen posterior Skipped. Intermedia: preparación Failure «permiso denegado» y prueba Skipped. Difícil: run A checkout Failure, test Skipped; run B checkout Success, test Failure «dato vacío».

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Registro ficticio «archivo no existe», paso posterior omitido; identifica causa. **Aceptación:** Cita el primer mensaje relevante y el estado de los pasos posteriores, distinguiendo causa y consecuencia.

### Intermedia · transfiere

Registro «permiso denegado» en preparación y prueba no iniciada; explica qué comprobar. **Aceptación:** Indica en qué fase ocurrió el problema de acceso y qué prueba no llegó a producir evidencia.

### Difícil · decide

Dos ejecuciones: una falla antes de validar; otra falla por dato vacío. Redacta informe preciso. **Aceptación:** Separa las dos ejecuciones por su causa y su paso, indicando para cada una qué se llegó a comprobar.

**Diagnóstico:** Si aparece código 1 genérico, busca primer mensaje útil del paso.

[Pistas graduales](../practicas/09-pistas-3-0.md) · [Rectifica tu solución](../practicas/09-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Interpreta log «docs/mapa.md no existe», paso final omitido.
- 7 días: Registro checkout OK, preparación «permission denied», prueba Skipped; localiza el primer fallo.
- 30 días: Dos ejecuciones: A checkout falla sin prueba, B checkout OK test -s falla archivo vacío. Escribe informes separados.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 10](10-respuestas-en-discussions.md).
