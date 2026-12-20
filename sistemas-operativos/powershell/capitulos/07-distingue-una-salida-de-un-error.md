# 07 · Distingue una salida de un error

[Portada](../README.md) · [Capítulos](README.md) · [Plan Maestro](../PLAN-MAESTRO.md)

## De qué trata este capítulo

Si una ficha no se pudo leer, el informe no debería indicar que todo salió bien. `try` intenta leer; `catch` maneja el error que detuvo la operación y `finally` corre al salir en ambos casos. `-ErrorAction Stop` hace que un fallo de esa lectura llegue a `catch`. `Out-Null` descarta el contenido leído y `Write-Verbose` permite mostrar un diagnóstico separado del estado de la función.

## ¿Por qué?

Una automatización puede parecer exitosa aunque el archivo que necesita no se pueda leer.

## ¿Para qué?

`try` intenta una operación; `catch` reacciona a un error terminante; `finally` corre al salir del bloque. `-ErrorAction Stop` hace que el fallo de `Get-Content` llegue a `catch`.

## ¿Cómo?

![Intenta leer → Distingue éxito y fallo → Comprueba ambos casos](../assets/07-recorrido.svg)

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

**Resultado esperado:** `2 comprobaciones correctas`. El archivo ficticio queda en una carpeta temporal. Escribe `$carpeta` en la misma consola para ver su ruta. Puedes borrar esa carpeta temporal desde el explorador al terminar.

## ¿Cuándo usarlo?

Cuando necesites transformar un fallo esperado en un estado que otro paso pueda manejar. En un script real, diferencia «archivo ausente» de otros errores si requieren acciones distintas.

## Practica y comprueba

Repite la lectura ausente con mensajes detallados, sin cambiar el estado capturado.

Antes de repetir con diagnóstico, escribe qué texto será útil para entender la falla y qué estado debe permanecer igual. Esto separa el detalle del resultado que usaría otro paso.

[Pistas](../practicas/07-pistas.md) · [Rectifica tu solución](../practicas/07-rectifica-tu-solucion.md)

**Validación:** Revisado con la referencia técnica. Ejecución de este ejemplo en PowerShell 7 pendiente.

[Referencia técnica](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_try_catch_finally) · [Índice GoalKicker](https://goalkicker.com/PowerShellBook/), capítulos 22, 47, 56 y 66.

[← Anterior](06-reutiliza-un-calculo-con-un-modulo.md) · [Siguiente →](08-lee-respuestas-json-de-prueba.md)
