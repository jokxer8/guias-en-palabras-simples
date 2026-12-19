# 09 · GitHub Actions: encuentra el primer error

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](08-github-actions.md) · [Siguiente →](10-respuestas-en-discussions.md)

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
