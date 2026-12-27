# 07 · Distingue una salida de un error

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## Antes de empezar: recupera y anticipa

Abre PowerShell 7 en una carpeta temporal propia. No uses archivos reales, privilegios adicionales ni cambios de perfil. Si falta un módulo, deja la ejecución pendiente.

Sin consultar el capítulo anterior: Qué resultado puede devolver una función? Cuándo aparece un error? Anota una respuesta y vuelve al requisito solo si no puedes explicarlo.

**Piezas que necesitas reconocer.** try/catch trata errores terminantes; -ErrorAction Stop convierte error no terminante en terminante para poder capturarlo; Test-Path verifica existencia y Get-Content intenta leer el contenido; son comprobaciones distintas.

Antes de abrir el recorrido visual o mirar cualquier comprobación, lee la situación y el ejemplo; registra una hipótesis sin ejecutar. No se pide acertar a la primera: se pide explicar por qué cambió tu resultado.

| Entrada o condición | Mi predicción | Observado después | Explicación de la diferencia |
|---|---|---|---|
| Caso inicial |  |  |  |
| Una condición distinta |  |  |  |
| Caso límite o fallo |  |  |  |

## De qué trata este capítulo

Si una ficha no se pudo leer, el informe no debería indicar que todo salió bien. `try` intenta leer; `catch` maneja el error que detuvo la operación y `finally` corre al salir en ambos casos. `-ErrorAction Stop` hace que un fallo de esa lectura llegue a `catch`. `Out-Null` descarta el contenido leído y `Write-Verbose` permite mostrar un diagnóstico separado del estado de la función.

## ¿Por qué?

Una automatización puede parecer exitosa aunque el archivo que necesita no se pueda leer.

## ¿Para qué?

`try` intenta una operación; `catch` reacciona a un error terminante; `finally` corre al salir del bloque. `-ErrorAction Stop` hace que el fallo de `Get-Content` llegue a `catch`.

## ¿Cómo?

<details>
<summary>Abre el recorrido visual después de anotar tu predicción</summary>

![Intenta leer → Distingue éxito y fallo → Comprueba ambos casos](../assets/07-recorrido.svg)

</details>

Abre PowerShell 7. Las rutas se generan en una carpeta temporal propia, sin usar archivos de trabajo. El ejemplo construye un caso correcto y uno sin archivo. `Write-Verbose` manda detalle a otro flujo, de modo que el estado siga siendo fácil de comprobar.

**Antes de probarlo:** Separa en el ejemplo la función que decide el estado y la prueba que la llama dos veces. Predice qué estado saldrá con la ruta creada y con la que apunta al archivo ausente.

```powershell
function Get-EstadoLectura {
    [CmdletBinding()]
    param([Parameter(Mandatory)][string]$Ruta)
    try {
        Get-Content -LiteralPath $Ruta -ErrorAction Stop | Out-Null
        'legible'
    } catch {
        Write-Verbose $_.Exception.Message
        'no legible'
    } finally {
        Write-Verbose 'Fin de la comprobacion'
    }
}

$carpeta = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $carpeta -ErrorAction Stop | Out-Null
$existente = Join-Path $carpeta 'muestra.txt'
$ausente = Join-Path $carpeta 'no-existe.txt'
Set-Content -LiteralPath $existente -Value 'dato ficticio'

$bien = Get-EstadoLectura -Ruta $existente
$mal = Get-EstadoLectura -Ruta $ausente
if ($bien -ne 'legible' -or $mal -ne 'no legible') {
    throw 'La prueba no pasó'
}
'2 comprobaciones correctas'
```

<details>
<summary>Comprueba después de predecir</summary>

**Resultado esperado:** `2 comprobaciones correctas`. El archivo ficticio queda en una carpeta temporal. Escribe `$carpeta` en la misma consola para ver su ruta. Puedes borrar esa carpeta temporal desde el explorador al terminar.

</details>

## ¿Cuándo usarlo?

Cuando necesites transformar un fallo esperado en un estado que otro paso pueda manejar. En un script real, diferencia «archivo ausente» de otros errores si requieren acciones distintas.

## Tres retos independientes

Empieza cada caso de cero en un archivo, sesión o conjunto de prueba nuevo. No leas las soluciones hasta haber documentado tu predicción. Para cada actividad conserva instrucciones propias, datos de entrada, resultado observado y una breve explicación. Evalúa tanto el caso normal como la condición indicada; no uses datos reales.

| Reto | Situación, datos y restricciones | Entregable y aceptación |
|---|---|---|
| Fácil | Lee nota ficticia creada y otra inexistente; anota estado. | Registra estado separado para una ruta existente y otra ausente. |
| Intermedio | Compara contenido vacío con archivo ausente y guarda ambos estados; no trates vacío como ausencia. | No confunde contenido vacío con archivo inexistente; conserva evidencia de los estados. |
| Difícil | En una carpeta temporal construye 3 casos (texto, vacío, ausente) y explica por separado estado y mensaje diagnóstico; conserva todos los ficheros. | Los tres casos tienen diagnóstico propio, sin borrar ni alterar archivos de prueba. |

[Pistas progresivas](../practicas/07-pistas.md) · [Rectifica tus resultados](../practicas/07-rectifica-tu-solucion.md)

**Investiga, modifica y crea.** Señala en el ejemplo qué pieza recibe los datos, qué regla los transforma o selecciona, y qué parte muestra el resultado. Conserva primero el ejemplo; modifica una sola entrada en una copia y explica las diferencias. Construye después el caso difícil sin mirar el código anterior.

**Si no coincide:** identifica el primer paso donde cambió lo esperado. Anota el mensaje exacto sin datos privados; comprueba el nombre, tipo o condición pertinente antes de tocar otros datos. try/catch trata errores terminantes. Vuelve a ejecutar solo el caso seguro; no conviertas una salida ausente en éxito.

## Practica y comprueba

Repite la lectura ausente con mensajes detallados, sin cambiar el estado capturado.

Antes de repetir con diagnóstico, escribe qué texto será útil para entender la falla y qué estado debe permanecer igual. Esto separa el detalle del resultado que usaría otro paso.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en PowerShell 7 pendiente.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_try_catch_finally) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 22, 47, 56 y 66.

[← Anterior](06-reutiliza-un-calculo-con-un-modulo.md)


## Cierre y seguimiento

- Explica con tus palabras el motivo de la decisión que tomaste.
- Comprueba que puedes reproducir el resultado sin consultar la solución; guarda evidencia solo de pruebas realmente ejecutadas.
- Registra tu autonomía: ninguna ayuda, una pista, varias pistas o solución consultada. Si necesitaste solución, vuelve a resolver con otros datos.

**Autonomía formativa (no es una nota):** 0 sin resolver; 1 con solución; 2 con pistas; 3 sin ayuda; 4 explica y adapta. Registra por separado si no dispusiste de entorno.

- **24 h:** En a.txt vacío y b.txt inexistente, anota existencia, contenido y estado de error.
- **7 días:** resuelve la recuperación de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2), indicando qué parte aplica a Test-Path, Get-Content y Stop/catch.
- **30 días:** completa la transferencia de [módulo 2](../evaluaciones/EVALUACIONES.md#recuperacion-2); compara con tu intento inicial y explica cómo se aplica el concepto del capítulo.
- Continúa según el [Plan Maestro](../PLAN-MAESTRO.md) solo cuando puedas explicar la diferencia entre caso normal y límite.

La revisión 3.0 de esta edición es documental; no implica nueva ejecución ni resultados de estudiantes. Conserva la evidencia técnica previa y las verificaciones pendientes indicadas en la guía.

**Siguiente:** [Siguiente · capítulo 08](08-lee-respuestas-json-de-prueba.md) cuando hayas terminado las prácticas.
