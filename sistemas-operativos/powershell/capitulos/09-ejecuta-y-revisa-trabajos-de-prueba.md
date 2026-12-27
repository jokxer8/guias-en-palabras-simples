# 09 · Ejecuta y revisa un trabajo de prueba

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

Quieres contar tres fichas sin detener tu sesión. Un trabajo en segundo plano te permite iniciar una labor y consultar su resultado por separado. No vas a crear una tarea automática.

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué diferencia existe entre resultado y estado? Cómo compruebas una cantidad? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** Start-Job crea trabajo aparte; ScriptBlock son instrucciones entre llaves. Wait-Job espera, Receive-Job recoge, Remove-Job retira solo el trabajo propio; Name/State son propiedades.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## Las piezas antes de escribir

- `Start-Job` inicia un trabajo separado en segundo plano. `-ScriptBlock` dice qué debe hacer: las llaves delimitan sus instrucciones. Como en el 03, `@(...)` agrupa varios elementos; las comas separan las tres fichas y las comillas simples delimitan su texto.
- `(...).Count` toma el conjunto y lee cuántos elementos contiene. El punto lee una propiedad, como en el capítulo 08. `+` suma si ambos datos son números, pero aquí combina dos textos. `[string]` convierte el número a texto para unirlo a la etiqueta.
- `$trabajo = ...` conserva el objeto de seguimiento, no el conteo. `$trabajo.State` consulta su estado; `Receive-Job -Job $trabajo -Wait` toma la salida de ese trabajo y espera si aún no terminó. `Remove-Job -Job $trabajo` retira solo ese registro de la sesión cuando acabes.
- Una tarea programada tiene disparador (momento o condición) y acción (lo que se ejecuta). En Windows el Programador de tareas administra ese mecanismo; en Linux depende de la distribución y su configuración. En ambos casos, `Start-Job` es distinto: empieza ahora y no configura una ejecución futura.

## ¿Por qué?

El objeto que te confirma que una labor empezó no es el informe que quieres usar. Ver ambos por separado evita declarar completado algo que apenas arrancó.

## ¿Para qué?

Iniciar una operación pequeña, recoger su resultado y distinguirla de una tarea programada.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Inicia un trabajo → Espera su resultado → Distingue programación](../assets/09-recorrido.svg)

</details>

Predice qué expresará el estado y qué expresará la línea del informe. Escribe las cuatro instrucciones en PowerShell 7. No requiere permisos de administrador; la operación solo cuenta datos inventados.

```powershell
$trabajo = Start-Job -ScriptBlock { 'Fichas: ' + [string](@('A', 'B', 'C').Count) }
$trabajo.State
Receive-Job -Job $trabajo -Wait
Remove-Job -Job $trabajo
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** El primer valor puede ser `Running`, `Completed` u otro estado según cuánto haya avanzado; el informe esperado es `Fichas: 3`. Un trabajo terminado no demuestra que el dato sea correcto: compara con la cuenta manual. Si el trabajo no se creó, revisa el mensaje de PowerShell antes de seguir.

</details>

## ¿Cuándo usarlo?

Para consultar aparte una labor puntual. Si necesitas algo diario aun después de cerrar sesión, planifica la hora, la cuenta que lo ejecutará y el registro de salida antes de usar un programador.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Crea trabajo que cuenta dos tarjetas ficticias y espera. | Después de esperar al trabajo propio, presenta su recuento y estado. |
| Intermedio | Cuenta cinco salas, registra estado antes/después y resultado por separado. | Conserva momento del estado y salida como evidencias distintas y comprueba el recuento. |
| Difícil | Crea dos trabajos de prueba que cuentan tres y cero elementos; conserva sus identificadores, recibe resultados y retira solo los dos propios. | Cada trabajo se identifica, entrega resultado independiente y se retiran exclusivamente los trabajos propios. |

[Pistas progresivas](../practicas/09-pistas.md) · [Rectifica tus resultados](../practicas/09-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. Start-Job crea trabajo aparte. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Crea un trabajo que cuente cuatro salas ficticias y redacta en una nota la hora y la acción que necesitaría un informe diario. No programes nada ni cambies el sistema.

[Pistas](../practicas/09-pistas.md) · [Rectifica tu solución](../practicas/09-rectifica-tu-solucion.md)

**Validación:** Revisión documental. Ejecución pendiente: el entorno de revisión no tiene PowerShell 7.

[Referencia técnica](https://learn.microsoft.com/es-es/powershell/module/microsoft.powershell.core/about/about_jobs) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 24,26,45,48,55,57,59,61–65.

[← Anterior](08-lee-respuestas-json-de-prueba.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** Trabajo ficticio cuenta cuatro tarjetas; predice salida y explica por qué estado inicial no es resultado.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a Start-Job, Wait-Job, Receive-Job.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 10](10-previsualiza-cambios-y-cuida-credenciales.md) cuando hayas terminado las prácticas.
