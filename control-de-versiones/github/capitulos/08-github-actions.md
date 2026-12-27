# 08 · GitHub Actions: ejecuta y lee tu primer flujo

[Catálogo](../../../README.md) · [Índice de la serie](../README.md) · [Plan Maestro](../PLAN-MAESTRO.md) · [← Anterior](07-github-packages.md) · [Siguiente →](09-leer-un-error-en-actions.md)

## Antes de entrar en el ejemplo

**Recupera:** explica con tus palabras propuesta y comprobación.

Workflow es flujo definido en YAML; evento activa; job agrupa steps; runner ejecuta; indentación agrupa claves; logs muestran salida.

En YAML `:` separa clave y valor, y `-` introduce un elemento de una lista. `permissions: {}` usa un mapa vacío para no conceder permisos de token. `runs-on` selecciona el ejecutor; `run` contiene lo que interpreta su terminal. `printf '%s\n'` escribe texto seguido de salto; `>>` lo añade y `$GITHUB_STEP_SUMMARY` indica el archivo de resumen. Las comillas mantienen ese nombre como un solo argumento. Si no sabes shell, esta es preparación auxiliar, no una lección de Bash.

**Predice antes de comprobar:** Predice diferencia entre flujo no iniciado y paso correcto.

**Antes de empezar:** Usa el repositorio privado. Si no tienes cuota o permiso, lee las maquetas sin ejecutar. Consulta: [04](04-ramas-y-pull-requests.md).

**Meta:** pedirle a GitHub que ejecute una tarea corta y encontrar su resultado. **Tiempo estimado:** 10 minutos. Usa un repositorio privado de práctica con permiso de escritura. No necesitas instalar nada, añadir secretos ni desplegar una web. Los ejecutores de GitHub pueden consumir minutos de tu cuota: revisa tu disponibilidad antes de correr el ejemplo. Si no puedes ejecutarlo, haz solo la lectura de las maquetas.

![Mapa conceptual: Run workflow inicia una ejecución; el trabajo escribe un mensaje y Summary lo muestra.](../../../assets/ruta-actions.svg)

Un archivo YAML organiza instrucciones en niveles por medio de espacios. En este ejemplo, `workflow_dispatch` significa «espera un inicio manual»; `jobs` agrupa el trabajo y `steps` enumera sus pasos. Una ejecución es una ocasión concreta en la que GitHub aplica esa receta.

## 1. Define una tarea que solo arranque cuando tú la pidas

- **¿Por qué?** Una tarea manual te deja comprobar cómo funciona Actions sin dispararla con cada commit.
- **¿Para qué?** Para separar la receta (**workflow**) de cada vez que se ejecuta (**run**).
- **¿Cómo?** Desde **Code → Add file → Create new file**, crea `.github/workflows/primera-prueba.yml` y pega el ejemplo. Si trabajas en una rama aparte, lleva el archivo a la rama predeterminada mediante un pull request, como en la [guía 04](04-ramas-y-pull-requests.md). Hasta que el archivo llegue allí no podrás lanzar este flujo manual.
- **¿Cuándo usarlo?** Para probar una tarea bajo demanda antes de decidir si conviene automatizarla.

![Maqueta del editor: el archivo va en .github/workflows/primera-prueba.yml y define un disparo manual; debe llegar a la rama predeterminada.](../../../assets/interfaz/08-1-crear-flujo.svg)

~~~yaml
name: Primera prueba
on: workflow_dispatch
permissions: {}
jobs:
  practica:
    runs-on: ubuntu-latest
    steps:
      - name: Mostrar el resultado
        run: printf '%s\n' 'Práctica completada' >> "$GITHUB_STEP_SUMMARY"
~~~

`workflow_dispatch` habilita el arranque manual. El trabajo `practica` escribe una línea en el resumen de la ejecución. No lee tus archivos, no usa acciones externas ni modifica el repositorio. `permissions: {}` desactiva los permisos del token del flujo.

## 2. Ejecuta el flujo y abre el resultado

- **¿Por qué?** Guardar la receta no produce una ejecución. La pantalla de la ejecución te dice qué pasó.
- **¿Para qué?** Para distinguir un flujo que está en cola, uno que terminó y uno que falló.
- **¿Cómo?** Abre **Actions → Primera prueba → Run workflow**, selecciona la rama predeterminada y confirma con el botón **Run workflow** del menú. Abre la nueva ejecución cuando se liste y busca **«Práctica completada»** en **Summary**. Si falla, abre el trabajo `practica` y lee el primer paso con error en sus registros.
- **¿Cuándo usarlo?** Cuando quieras comprobar el resultado de una tarea antes de darla por terminada. Un resultado verde aquí solo confirma que se escribió el mensaje; no se probaron archivos ni se desplegó nada.

![Maqueta de resultado: la ejecución de Primera prueba acaba en Success y Summary muestra Práctica completada.](../../../assets/interfaz/08-2-ejecutar-y-leer.svg)

**Ponlo a prueba:** Antes de ejecutar nada, localiza cuál parte espera la acción manual y cuál describe lo que hará el ejecutor. Si solo lees la maqueta, explica qué evidencia distinguiría una receta guardada de una ejecución terminada.

## Comprueba que funcionó

- [ ] El archivo está en `.github/workflows/` en la rama predeterminada.
- [ ] La nueva ejecución aparece en **Actions** con el nombre **Primera prueba**.
- [ ] La ejecución termina con éxito y su resumen muestra **Práctica completada**.

**¿No aparece «Run workflow»?** Confirma que elegiste el flujo en el menú lateral, que el archivo está en la rama predeterminada y que conserva `workflow_dispatch`. Si Actions está restringido, no cambies la configuración de un repositorio ajeno: usa tu repositorio de práctica o quédate con la lectura guiada.

[GitHub: ejecución manual](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/manually-run-a-workflow) · [GitHub: resúmenes de trabajos](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-commands#adding-a-job-summary) · [GitHub: uso y facturación de Actions](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

## Tres retos independientes

Usa papel o maqueta; si ya tienes acceso y permiso, un repositorio privado propio. No uses servicios de pago, proyectos ajenos ni datos privados. Entrega ficha, maqueta o evidencia de práctica. Registra tu predicción y contrástala con el resultado; justifica la decisión.

### Fácil · reconoce

Identifica evento, job y paso en maqueta. **Aceptación:** Identifica en el flujo presentado el evento, el trabajo y un paso concreto, y explica su relación.

### Intermedia · transfiere

Interpreta esta maqueta ficticia, sin ejecutar nada:

| Paso | Estado observado | Registro ficticio |
|---|---|---|
| Preparar entorno | Success | Exit 0, carpeta de práctica disponible |
| Ejecutar comprobación | Success | Exit 0, nota presente |
| Publicar informe | Skipped | Condición de publicación falsa; no hay salida del paso |

**Aceptación:** Clasifica los tres pasos, explica qué salida respalda los que se ejecutaron y qué no puedes afirmar sobre el informe.

### Difícil · decide

Aviso ficticio de cuota agotada antes del arranque: no se genera identificador de ejecución, ni aparecen logs de trabajos o pasos. Registra qué puede afirmarse y cómo comprobar localmente. **Aceptación:** Describe la evidencia del impedimento, el estado real de la ejecución y una alternativa local sin cargo; no la equipares a Actions.

**Diagnóstico:** Una receta guardada sin ejecución no ofrece resultado; un aviso de cuota previo al arranque es un impedimento, no una comprobación fallida. Un paso Skipped no intentó ejecutarse; Failure sí se ejecutó y produjo una salida de error (por ejemplo código distinto de cero). Success confirma únicamente el criterio de ese paso. No atribuyas a un paso omitido la evidencia de otro.

[Pistas graduales](../practicas/08-pistas-3-0.md) · [Rectifica tu solución](../practicas/08-rectificacion-3-0.md)

### Autoevaluación y repaso

- Hoy: registra autonomía 0 (todavía no), 1 (con solución), 2 (con pistas), 3 (sin ayuda) o 4 (resuelve, explica y adapta). Si faltó herramienta, anota por separado la práctica no ejecutada.
- 24 horas: Maqueta flujo manual con job revisar y paso contar: identifica relaciones.
- 7 días: Registro: preparar Success, comprobar Failure código 1, informe Skipped; explica alcance de cada estado.
- 30 días: Aviso cuota agotada antes de iniciar y ningún run observado; diferencia impedimento de resultado de comprobación y propone registro local.

**Validación 3.0 de los nuevos retos:** revisión editorial; ejecución y validación pedagógica pendientes. Las evidencias históricas del ejemplo se mantienen por separado.


**Recorrido de comprobación:** [Evaluación 07–10](../EVALUACION-ACUMULATIVA.md#tramo-07-10). [Rúbrica de evaluación](../../../docs/educacion/RUBRICAS-DE-EVALUACION.md). [Continuar al capítulo 09](09-leer-un-error-en-actions.md).
